"""Score a SARIF against the benchmark-v1.3 rubric (SCORING_RUBRIC.md). usage: python bench_score.py <sarif> <source_root> [--json out.json]"""
import csv
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

GT = r"C:\Users\Mehedi.Nipu\Downloads\ground_truth.csv"

# The 13 families the rubric lists; its other 12 are not published, so those CWEs only match exactly.
FAMILIES = [
    {78, 77, 88}, {94, 95, 1336, 470}, {22, 23, 36, 73, 59, 434, 180}, {862, 863, 285, 639, 284, 269, 915},
    {306, 287, 347, 613, 346, 1385, 384, 208}, {502, 829, 494}, {400, 770, 1333, 674, 834, 409, 835, 407},
    {200, 209, 532, 798, 259}, {89, 943, 90, 643, 564}, {79, 80, 116}, {295, 338, 327, 328, 916, 330, 326},
    {489, 16}, {942, 352},
]


def num(cwe: str) -> int | None:
    m = re.search(r"(\d+)", cwe or "")
    return int(m.group(1)) if m else None


def same_family(a: int, b: int) -> bool:
    return a == b or any(a in f and b in f for f in FAMILIES)


def load_gt():
    rows = list(csv.DictReader(open(GT, encoding="utf-8-sig")))
    cases = [r for r in rows if r["expected"].strip().lower() == "vulnerable"]
    traps = [r for r in rows if r["expected"].strip().lower() != "vulnerable"]
    return cases, traps


def rel(uri: str) -> str:
    uri = uri.replace("\\", "/")
    i = uri.rfind("app/")
    if i < 0:
        return uri
    return uri[i:] if (i == 0 or uri[i - 1] == "/") else uri[i:]


def load_findings(path: str):
    s = json.load(open(path, encoding="utf-8"))
    out, seen = [], set()
    for run in s["runs"]:
        rules = {r["id"]: r for r in run["tool"]["driver"].get("rules", [])}
        for res in run["results"]:
            rid = res["ruleId"]
            rule = rules.get(rid, {})
            tags = rule.get("properties", {}).get("tags", []) + res.get("properties", {}).get("tags", [])
            cwes = sorted({num(t) for t in tags if "cwe" in t.lower() and num(t)})
            for loc in res.get("locations", [])[:1]:
                pl = loc["physicalLocation"]
                region = pl.get("region", {})
                a = region.get("startLine", 1)
                b = region.get("endLine", a)
                f = rel(pl["artifactLocation"]["uri"])
                key = (f, a, b, tuple(cwes), rid)
                if key in seen:
                    continue
                seen.add(key)
                out.append({"file": f, "a": a, "b": b, "cwes": cwes, "rule": rid, "msg": res["message"]["text"]})
    return out


def match(f, line: int, cwe: int) -> str:
    if f["a"] > line + 3 or f["b"] < line - 3:
        return "none"
    if not f["cwes"]:
        return "location"
    if cwe in f["cwes"]:
        return "exact"
    if any(same_family(cwe, c) for c in f["cwes"]):
        return "family"
    return "none"


def score(sarif: str, root: str):
    cases, traps = load_gt()
    findings = load_findings(sarif)
    by_file = defaultdict(list)
    for i, f in enumerate(findings):
        by_file[f["file"]].append(i)
    credited_for = defaultdict(list)  # finding index -> case ids
    qualifies = defaultdict(set)  # finding index -> cases it exact/family matches
    results = {}
    for c in cases:
        line, cwe = int(c["line"]), num(c["cwe"])
        best = None
        loc_only = False
        for i in by_file.get(c["file"], []):
            m = match(findings[i], line, cwe)
            if m in ("exact", "family"):
                qualifies[i].add(c["case_id"])
                d = min(abs(findings[i]["a"] - line), abs(findings[i]["b"] - line)) if not (findings[i]["a"] <= line <= findings[i]["b"]) else 0
                k = (0 if m == "exact" else 1, d, findings[i]["rule"])
                if best is None or k < best[0]:
                    best = (k, i, m)
            elif m == "location":
                loc_only = True
        if best:
            credited_for[best[1]].append(c["case_id"])
            results[c["case_id"]] = (best[2], best[1])
        else:
            results[c["case_id"]] = ("location" if loc_only else "none", None)
    # any finding in the window with a different-family CWE (for location recall)
    loc_recall_cases = set()
    for c in cases:
        line = int(c["line"])
        for i in by_file.get(c["file"], []):
            f = findings[i]
            if f["a"] <= line + 3 and f["b"] >= line - 3:
                loc_recall_cases.add(c["case_id"])
    detected = [c for c in cases if results[c["case_id"]][0] in ("exact", "family")]
    ndet = len(detected)
    dup = fp = imp = 0
    fp_list = []
    for i, f in enumerate(findings):
        if i in credited_for:
            continue
        if qualifies[i]:
            dup += 1
            continue
        try:
            lines = Path(root, f["file"]).read_text(encoding="utf-8", errors="ignore").splitlines()
            text = lines[f["a"] - 1].strip() if 0 < f["a"] <= len(lines) else ""
        except OSError:
            text = ""
        if re.match(r"(import |from \S+ import )", text):
            imp += 1
        else:
            fp += 1
            fp_list.append(f)
    n_credit_cases = sum(len(v) for v in credited_for.values())
    # a finding credited for two cases counts twice in detected; detected already counts cases
    flagged = []
    for t in traps:
        line, cwe = int(t["line"]), num(t["cwe"])
        if any(match(findings[i], line, cwe) in ("exact", "family") for i in by_file.get(t["file"], [])):
            flagged.append(t["case_id"])
    exact = sum(1 for c in detected if results[c["case_id"]][0] == "exact")

    def rec(sub):
        s = [c for c in sub]
        return sum(1 for c in s if results[c["case_id"]][0] in ("exact", "family")), len(s)

    must = [c for c in cases if c["must_find"] == "Yes"]
    t34 = [c for c in cases if c["tier"] in ("T3", "T4")]
    sev_all = sum(float(c["severity_weight"]) for c in cases)
    freq_all = sum(float(c["frequency_weight"]) for c in cases)
    sev_det = sum(float(c["severity_weight"]) for c in detected)
    freq_det = sum(float(c["frequency_weight"]) for c in detected)
    recall = ndet / len(cases)
    precision = ndet / (ndet + fp) if ndet + fp else 0
    cwe_acc = exact / ndet if ndet else 0
    must_r = rec(must)[0] / len(must)
    t34_r = rec(t34)[0] / len(t34)
    sev_r, freq_r = sev_det / sev_all, freq_det / freq_all
    total = 100 * (0.30 * must_r + 0.20 * freq_r + 0.15 * sev_r + 0.15 * precision + 0.10 * cwe_acc + 0.10 * t34_r)
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0
    grade = "A" if total >= 85 else "B" if total >= 75 else "C" if total >= 60 else "D"
    tiers = {t: rec([c for c in cases if c["tier"] == t]) for t in ("T1", "T2", "T3", "T4")}
    parts = Counter(c["part"] for c in cases)
    part_rec = {p: rec([c for c in cases if c["part"] == p]) for p in parts}
    fw = {p: rec([c for c in cases if c["framework"] == p]) for p in sorted({c["framework"] for c in cases})}
    cat = {k: rec([c for c in cases if c["category"] == k]) for k in sorted({c["category"] for c in cases})}
    trap_rate = len(flagged) / len(traps) if traps else 0
    unlisted = Counter(c["cwe"] for c in cases if not any(num(c["cwe"]) in f for f in FAMILIES))
    return {
        "cases": len(cases), "traps": len(traps), "findings": len(findings), "detected": ndet, "exact": exact,
        "family": ndet - exact, "duplicates": dup, "false_positives": fp, "import_lines": imp,
        "traps_flagged": len(flagged), "trap_fp_rate": trap_rate,
        "recall": recall, "precision": precision, "f1": f1, "must_find": (rec(must), must_r),
        "sev_recall": sev_r, "freq_recall": freq_r, "cwe_accuracy": cwe_acc, "t34_recall": t34_r,
        "location_recall": len(loc_recall_cases) / len(cases), "youden": recall - trap_rate,
        "score": total, "grade": grade, "tiers": tiers, "parts": part_rec, "frameworks": fw, "categories": cat,
        "unlisted_family_cwes": dict(unlisted),
        "missed": [c["case_id"] for c in cases if results[c["case_id"]][0] not in ("exact", "family")],
        "components": {"must": 30 * must_r, "freq": 20 * freq_r, "sev": 15 * sev_r, "prec": 15 * precision,
                       "cwe": 10 * cwe_acc, "t34": 10 * t34_r},
        "fp_by_rule": Counter(f["rule"] for f in fp_list).most_common(80),
    }


if __name__ == "__main__":
    r = score(sys.argv[1], sys.argv[2])
    if "--json" in sys.argv:
        json.dump(r, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1, default=str)
    for k, v in r.items():
        if k not in ("missed", "categories", "frameworks", "parts"):
            print(k, v)
