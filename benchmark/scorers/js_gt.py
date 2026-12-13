"""Ground truth from Juice Shop coding-challenge markers: vuln-code-snippet start/end/vuln-line/neutral-line <keys>."""
import json, re, sys
from pathlib import Path

J = Path(r"C:\Program Files\Project\PR-Security-Agent\sandbox\juice-shop-master")
SKIP = ("node_modules", "\\test\\", "codefixes", "\\rsn\\")
mk = re.compile(r"vuln-code-snippet (start|end|vuln-line|neutral-line)\s+([A-Za-z0-9_ ]+?)\s*(?:\*/|$)")
snips = {}
for f in J.rglob("*.ts"):
    s = str(f)
    if any(x in s for x in SKIP):
        continue
    rel = f.relative_to(J).as_posix()
    for n, line in enumerate(f.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
        m = mk.search(line)
        if not m:
            continue
        kind, keys = m.group(1), m.group(2).split()
        for k in keys:
            if not k.endswith("Challenge"):
                continue
            d = snips.setdefault(k, {"file": rel, "start": None, "end": None, "vuln": [], "neutral": []})
            if kind == "start":
                d["start"] = n
            elif kind == "end":
                d["end"] = n
            elif kind == "vuln-line":
                d["vuln"].append(n)
            else:
                d["neutral"].append(n)
cat = {}
cur = {}
for line in (J / "data/static/challenges.yml").read_text(encoding="utf-8").splitlines():
    m = re.match(r"\s*-?\s*(name|category|difficulty|key):\s*'?(.*?)'?\s*$", line)
    if m:
        if m.group(1) == "name" and cur:
            cat[cur["key"]] = cur
            cur = {}
        cur[m.group(1)] = m.group(2)
if cur:
    cat[cur["key"]] = cur
for k, d in snips.items():
    d.update({kk: cat.get(k, {}).get(kk) for kk in ("name", "category", "difficulty")})
json.dump({"snippets": snips, "challenges": cat}, open(sys.argv[1], "w"), indent=1)
print(len(snips), "coding challenges with markers;", len(cat), "challenges total")
for k, d in sorted(snips.items(), key=lambda x: x[1]["file"]):
    print(f"{k:38} {d['category']!s:26} {d['file']:55} vuln={d['vuln']} range={d['start']}-{d['end']}")
