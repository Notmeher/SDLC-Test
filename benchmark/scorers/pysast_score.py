"""Score a SARIF on PySASTBench SyntheticDataset. usage: python pysast_score.py <sarif> <out.json>
A *_vul case is detected when a finding lies inside the named vulnerable function (CWE-matched = strict, any = loose);
a *_fix file that gets a finding is a false positive. Findings in a vul file outside the function are extras."""
import ast, csv, json, re, sys
from pathlib import Path

DS = Path(r"C:\Program Files\Project\PR-Security-Agent\sandbox\PySASTBench")
FAM = {"22": {22, 23, 36, 73, 59, 434, 180, 98}, "502": {502, 829, 494}, "77": {77, 78, 88, 74},
       "79": {79, 80, 116, 74}, "89": {89, 943, 90, 564, 643, 74}, "94": {94, 95, 1336, 470, 74}}


def func_range(path: Path, qual: str):
    tree = ast.parse(path.read_text(encoding="utf-8", errors="ignore"))
    parts = qual.split(".")
    nodes = tree.body
    found = None
    for p in parts:
        found = next((n for n in nodes if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and n.name == p), None)
        if found is None:
            return None
        nodes = found.body
    return found.lineno, found.end_lineno


def load(sarif):
    s = json.load(open(sarif, encoding="utf-8"))
    out = []
    for run in s["runs"]:
        rules = {r["id"]: r for r in run["tool"]["driver"].get("rules", [])}
        for res in run["results"]:
            tags = rules.get(res["ruleId"], {}).get("properties", {}).get("tags", [])
            cwes = {int(re.search(r"(\d+)", t).group(1)) for t in tags if "cwe" in t.lower()}
            for loc in res.get("locations", [])[:1]:
                pl = loc["physicalLocation"]
                r = pl.get("region", {})
                out.append({"file": pl["artifactLocation"]["uri"].replace("\\", "/").split("/")[-1], "a": r.get("startLine", 1),
                            "b": r.get("endLine", r.get("startLine", 1)), "cwes": cwes, "rule": res["ruleId"]})
    return out


def score(sarif):
    rows = list(csv.DictReader(open(DS / "SyntheticDataset.csv", encoding="utf-8-sig")))
    fs = load(sarif)
    by = {}
    for f in fs:
        by.setdefault(f["file"], []).append(f)
    res = {"cases": 0, "tp_any": 0, "tp_cwe": 0, "fix_flagged_any": 0, "fix_flagged_cwe": 0, "extra_in_vul": 0, "by_cwe": {}, "missed": [], "fp_fix": []}
    for r in rows:
        cid, cwe, pos = r["TestCase"], r["CWE Type"], r["Vul Position"]
        d = DS / "SyntheticDataset" / cwe
        vul, fix = d / f"{cid}_vul.py", d / f"{cid}_fix.py"
        if not vul.exists():
            continue
        rng = func_range(vul, pos)
        fam = FAM[cwe]
        b = res["by_cwe"].setdefault(cwe, {"cases": 0, "tp_any": 0, "tp_cwe": 0, "fix_any": 0, "fix_cwe": 0})
        b["cases"] += 1; res["cases"] += 1
        vf = by.get(vul.name, [])
        inside = [f for f in vf if rng and f["a"] <= rng[1] and f["b"] >= rng[0]]
        res["extra_in_vul"] += len(vf) - len(inside)
        if inside:
            res["tp_any"] += 1; b["tp_any"] += 1
        if any(f["cwes"] & fam for f in inside):
            res["tp_cwe"] += 1; b["tp_cwe"] += 1
        else:
            res["missed"].append(cid)
        ff = by.get(fix.name, [])
        if ff:
            res["fix_flagged_any"] += 1; b["fix_any"] += 1; res["fp_fix"].append(cid)
        if any(f["cwes"] & fam for f in ff):
            res["fix_flagged_cwe"] += 1; b["fix_cwe"] += 1
    n = res["cases"]
    for k, tp, fp in (("any", res["tp_any"], res["fix_flagged_any"]), ("cwe", res["tp_cwe"], res["fix_flagged_cwe"])):
        p = tp / (tp + fp) if tp + fp else 0
        rc = tp / n
        res[f"precision_{k}"], res[f"recall_{k}"] = p, rc
        res[f"f1_{k}"] = 2 * p * rc / (p + rc) if p + rc else 0
    res["findings"] = len(fs)
    return res


if __name__ == "__main__":
    r = score(sys.argv[1])
    json.dump(r, open(sys.argv[2], "w"), indent=1)
    print({k: v for k, v in r.items() if k not in ("missed", "fp_fix", "by_cwe")})
    for c, b in sorted(r["by_cwe"].items()):
        print(c, b)
