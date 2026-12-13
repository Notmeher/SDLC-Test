"""Score a SARIF on OWASP BenchmarkPython (expectedresults-0.1.csv). usage: python owasp_score.py <sarif> <out.json>
Per test file: real vulnerability -> TP if any alert of the category's CWE family, else FN;
safe file -> FP if any alert of that family, else TN. Per category TPR, FPR and score = TPR - FPR (OWASP Benchmark method)."""
import csv, json, re, sys
from pathlib import Path

CSV = Path(r"C:\Program Files\Project\PR-Security-Agent\sandbox\BenchmarkPython-main\expectedresults-0.1.csv")
FAM = {22: {22, 23, 36, 73, 59}, 89: {89, 943, 564}, 643: {643, 91}, 611: {611, 776, 827}, 330: {330, 338, 331, 332, 335, 336, 337},
       328: {328, 327, 326, 916, 759, 760, 329}, 614: {614, 1004, 311, 1275}, 601: {601}, 501: {501}, 94: {94, 95, 96, 1336, 470, 78 - 78 + 94},
       90: {90}, 502: {502, 94 - 94 + 502}, 79: {79, 80, 116}, 78: {78, 77, 88}}


def load(sarif):
    s = json.load(open(sarif, encoding="utf-8"))
    out = {}
    for run in s["runs"]:
        rules = {r["id"]: r for r in run["tool"]["driver"].get("rules", [])}
        for res in run["results"]:
            tags = rules.get(res["ruleId"], {}).get("properties", {}).get("tags", [])
            cwes = {int(re.search(r"(\d+)", t).group(1)) for t in tags if "cwe" in t.lower()}
            for loc in res.get("locations", [])[:1]:
                uri = loc["physicalLocation"]["artifactLocation"]["uri"].replace("\\", "/").split("/")[-1]
                out.setdefault(uri, []).append({"cwes": cwes, "rule": res["ruleId"]})
    return out


def score(sarif):
    by = load(sarif)
    rows = [l.strip().split(",") for l in open(CSV, encoding="utf-8") if l.strip() and not l.startswith("#")]
    cats = {}
    for name, cat, real, cwe in rows:
        fam = FAM.get(int(cwe), {int(cwe)})
        hits = [a for a in by.get(name + ".py", []) if a["cwes"] & fam]
        anyhit = by.get(name + ".py", [])
        c = cats.setdefault(cat, {"cwe": int(cwe), "tp": 0, "fn": 0, "fp": 0, "tn": 0, "any_tp": 0, "any_fp": 0, "missed": []})
        if real == "true":
            if hits:
                c["tp"] += 1
            else:
                c["fn"] += 1; c["missed"].append(name)
            c["any_tp"] += bool(anyhit)
        else:
            c["fp" if hits else "tn"] += 1
            c["any_fp"] += bool(anyhit)
    tot = {k: sum(c[k] for c in cats.values()) for k in ("tp", "fn", "fp", "tn", "any_tp", "any_fp")}
    for c in list(cats.values()) + [tot]:
        p, n = c["tp"] + c["fn"], c["fp"] + c["tn"]
        c["tpr"] = c["tp"] / p if p else 0
        c["fpr"] = c["fp"] / n if n else 0
        c["score"] = c["tpr"] - c["fpr"]
        c["precision"] = c["tp"] / (c["tp"] + c["fp"]) if c["tp"] + c["fp"] else 0
        c["f1"] = 2 * c["precision"] * c["tpr"] / (c["precision"] + c["tpr"]) if c["precision"] + c["tpr"] else 0
        c["loose_tpr"] = c["any_tp"] / p if p else 0
        c["loose_fpr"] = c["any_fp"] / n if n else 0
    # average of category scores (the OWASP scorecard overall)
    tot["avg_category_score"] = sum(c["score"] for c in cats.values()) / len(cats)
    return {"total": tot, "categories": cats, "findings": sum(len(v) for v in by.values())}


if __name__ == "__main__":
    r = score(sys.argv[1])
    json.dump(r, open(sys.argv[2], "w"), indent=1)
    print({k: round(v, 3) if isinstance(v, float) else v for k, v in r["total"].items()})
    for k, c in r["categories"].items():
        print(f'{k:16} CWE-{c["cwe"]:<4} tp {c["tp"]:3} fn {c["fn"]:3} fp {c["fp"]:3} tn {c["tn"]:3}  TPR {c["tpr"]:.0%} FPR {c["fpr"]:.0%} score {c["score"]:+.0%}  | loose TPR {c["loose_tpr"]:.0%} FPR {c["loose_fpr"]:.0%}')
