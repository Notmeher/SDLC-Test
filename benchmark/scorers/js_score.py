"""Score a SARIF on OWASP Juice Shop coding challenges (vuln-line markers). usage: python js_score.py <sarif> <out.json>
Detected (line)    = a finding within +-3 lines of a vuln-line, CWE in the category family
Detected (snippet) = a finding anywhere in the challenge's code snippet, CWE in the family
Loose variants     = same location rule, any CWE."""
import json, re, sys
from pathlib import Path

GT = json.load(open(Path(__file__).with_name("js_gt.json"), encoding="utf-8"))
FAM = {
    "Injection": {89, 943, 564, 90, 78, 77, 94, 95, 1336, 74, 917, 1427, 643, 91},
    "XSS": {79, 80, 116, 74, 83},
    "Unvalidated Redirects": {601},
    "Broken Authentication": {287, 288, 303, 304, 306, 521, 798, 259, 255, 327, 328, 338, 330, 347, 613, 620, 1391, 916, 321},
    "Broken Access Control": {284, 285, 639, 862, 863, 22, 23, 36, 73, 269, 266, 283, 918, 425, 915, 20, 1284, 345},
    "Sensitive Data Exposure": {200, 201, 209, 312, 319, 532, 538, 552, 548, 22, 497},
    "Observability Failures": {532, 778, 209, 200, 548, 497},
    "Broken Anti Automation": {307, 799, 770, 400},
    "Improper Input Validation": {20, 1284, 915, 79, 89},
    "Security through Obscurity": {656, 284, 200, 285},
    "Miscellaneous": None,
}


def load(sarif):
    s = json.load(open(sarif, encoding="utf-8"))
    out = []
    for run in s["runs"]:
        rules = {r["id"]: r for r in run["tool"]["driver"].get("rules", [])}
        for res in run["results"]:
            tags = rules.get(res["ruleId"], {}).get("properties", {}).get("tags", [])
            cwes = {int(re.search(r"(\d+)", t).group(1)) for t in tags if "cwe" in t.lower() and re.search(r"\d+", t)}
            for loc in res.get("locations", [])[:1]:
                pl = loc["physicalLocation"]
                r = pl.get("region", {})
                out.append({"file": pl["artifactLocation"]["uri"].replace("\\", "/"), "a": r.get("startLine", 1),
                            "b": r.get("endLine", r.get("startLine", 1)), "cwes": cwes, "rule": res["ruleId"]})
    return out


def main():
    fs = load(sys.argv[1])
    rows = []
    for k, d in sorted(GT["snippets"].items()):
        fam = FAM.get(d["category"], None)
        inf = [f for f in fs if f["file"].endswith(d["file"])]
        def ok(f, fam_only):
            return (not fam_only) or fam is None or bool(f["cwes"] & fam)
        res = {}
        for name, rng in (("line", lambda f: any(f["a"] - 3 <= v <= f["b"] + 3 for v in d["vuln"])),
                          ("snippet", lambda f: f["b"] >= d["start"] and f["a"] <= d["end"])):
            for fo in (True, False):
                hit = [f for f in inf if rng(f) and ok(f, fo)]
                res[f"{name}_{'strict' if fo else 'loose'}"] = sorted({f["rule"] for f in hit})
        rows.append({"key": k, "category": d["category"], "file": d["file"], "vuln": d["vuln"], **res})
    n = len(rows)
    summ = {m: sum(1 for r in rows if r[m]) for m in ("line_strict", "line_loose", "snippet_strict", "snippet_loose")}
    json.dump({"n": n, "summary": summ, "rows": rows, "findings": len(fs)}, open(sys.argv[2], "w"), indent=1)
    print(n, "coding challenges;", summ)
    for r in rows:
        print(f"{r['key']:36} line:{'Y' if r['line_strict'] else ('l' if r['line_loose'] else '-')} snippet:{'Y' if r['snippet_strict'] else ('l' if r['snippet_loose'] else '-')} {r['line_strict'] or r['snippet_strict'] or r['line_loose'] or r['snippet_loose']}")


main()
