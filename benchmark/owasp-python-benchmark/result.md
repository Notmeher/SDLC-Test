# OWASP BenchmarkPython v0.1: engine and engine + agent results

Benchmark: `BenchmarkPython-main\testcode` plus `helpers` (1230 Flask test cases: 452 real vulnerabilities and 778 safe look-alikes, 14 categories; ground truth `expectedresults-0.1.csv`). The `helpers` folder is included because the test files call into it (for example `helpers.db_sqlite.get_connection()`), as a real repository scan would see it.

Two runs with default settings (vulnerability checks, medium precision and above, `remote` threat model, 853 alerts): **engine only**, and **engine plus agent**, where a Claude agent reviews every alert. The engine-only run used 476 checks over 1236 files and took 1986 s (33 min), with no incomplete queries.

## Result

| Metric | Engine only | Engine + agent |
|---|---:|---:|
| True positives / false negatives | 390 / 62 | 390 / 62 |
| False positives / true negatives | 110 / 668 | 99 / 679 |
| **TPR (recall)** | **86.3%** | **86.3%** |
| **FPR** | **14.1%** | **12.7%** |
| **Benchmark score (TPR − FPR)** | **+72.1%** | **+73.6%** |
| **Precision** | **78.0%** | **79.8%** |
| **F1** | **81.9%** | **82.9%** |
| Average of the 14 category scores (OWASP scorecard style) | +66.6% | +70.5% |
| Alerts in the SARIF | 853 | 836 |

How it is scored (OWASP Benchmark method): a test file counts as detected when it has an alert of the category's CWE family. TPR = vulnerable files detected / vulnerable files. FPR = safe files flagged / safe files. Score = TPR − FPR.

## Per category (engine only; the agent run differs in two categories, shown below)

| Category | CWE | Vulnerable | Safe | TP | FN | FP | TN | TPR | FPR | Score |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| sqli (SQL injection) | 89 | 5 | 11 | 5 | 0 | 0 | 11 | 100% | 0% | **+100%** |
| weakrand (weak randomness) | 330 | 99 | 227 | 99 | 0 | 0 | 227 | 100% | 0% | **+100%** |
| hash (weak hashing) | 328 | 71 | 80 | 71 | 0 | 0 | 80 | 100% | 0% | **+100%** |
| securecookie | 614 | 24 | 15 | 24 | 0 | 0 | 15 | 100% | 0% | **+100%** |
| trustbound (trust boundary) | 501 | 18 | 19 | 17 | 1 | 4 | 15 | 94% | 21% | +73% |
| cmdi (command injection) | 78 | 13 | 7 | 11 | 2 | 1 | 6 | 85% | 14% | +70% |
| ldapi (LDAP injection) | 90 | 16 | 13 | 13 | 3 | 2 | 11 | 81% | 15% | +66% |
| xss | 79 | 31 | 58 | 26 | 5 | 12 | 46 | 84% | 21% | +63% |
| deserialization | 502 | 18 | 36 | 14 | 4 | 7 | 29 | 78% | 19% | +58% |
| pathtraver (path traversal) | 22 | 65 | 103 | 56 | 9 | 37 | 66 | 86% | 36% | +50% |
| codeinj (code injection) | 94 | 20 | 33 | 16 | 4 | 10 | 23 | 80% | 30% | +50% |
| redirect (open redirect) | 601 | 13 | 21 | 10 | 3 | 7 | 14 | 77% | 33% | +44% |
| xxe | 611 | 8 | 20 | 6 | 2 | 9 | 11 | 75% | 45% | +30% |
| xpathi (XPath injection) | 643 | 51 | 135 | 22 | 29 | 21 | 114 | 43% | 16% | +28% |
| **Total** | | **452** | **778** | **390** | **62** | **110** | **668** | **86.3%** | **14.1%** | **+72.1%** |

## Engine + agent run

The same scan with the Claude triage agent on (`--triage`): the engine runs first, then the agent reviews every vulnerability alert. The same scorer was used for both runs.

| Category | Engine only: FP / TN, score | Engine + agent: FP / TN, score |
|---|---|---|
| redirect (open redirect, CWE-601) | 7 / 14, +44% | 0 / 21, +77% |
| trustbound (trust boundary, CWE-501) | 4 / 15, +73% | 0 / 19, +94% |

The other 12 categories are identical in both runs, including every true-positive and false-negative count.

- **Verdicts:** 853 alerts went to the agent and all were reviewed: 457 true positives, 395 false positives and 1 left for manual review.
- **Dismissed:** 17 alerts were removed from the SARIF (853 to 836). The agent dismisses a medium or low severity alert only when both Sonnet and Opus call it a confident false positive; high severity alerts are always kept.
- **Models:** Sonnet reviewed 831 alerts and Opus 22 (2.6%).
- **Cost and time:** $18.03 (about $0.021 per alert). The whole run took about 1 hour 50 minutes: the engine about 28 minutes and the agent about 80.
- **What it shows:** recall is unchanged and the 11 fewer false positives are all in the two categories above, so the agent adds 1.5 points to the benchmark score (+72.1% to +73.6%). It finds no new case. The large gaps (XPath injection at 43% recall, path traversal at 36% FPR) are not changed by the agent.

## Where it is weak (engine only)

- **XPath injection:** 22 of 51 found. Many cases build the query through paths the engine does not follow.
- **False positives** concentrate in path traversal (37), XSS (12), code injection (10) and XXE (9). A blacklist check such as `if '../' in bar` is deliberately not treated as safe, and a list built with `pop(0)` then read back with `lst[1]` needs element-position tracking.
- **Trust boundary:** one `markupsafe.escape` case is expected to be vulnerable by the benchmark, but the engine treats `escape` as a barrier.
- **Cross-module flows:** a few cases go through `helpers.ThingFactory` and `getattr(helpers.ThingFactory, cname)`, which cannot be followed.

## Caveats

- **My scorer.** `scorers\owasp_score.py` reimplements the OWASP Benchmark method with CWE families I chose. It is not the official BenchmarkUtils scorecard generator.
- **Generic fixes, developed on this benchmark.** The engine changes made before these runs (dotted-import resolution, `configparser` and `str.format` taint, constant folding, HTML view detection, a faster path-traversal rule and three new checks) are generic, but they were guided by these test files, so these figures are not an independent estimate.
- **Scanned folders.** `testcode` and `helpers`; the `templates` folder and `app.py` were not scanned.
- **Threat model.** The `remote` threat model fits this web benchmark.

## Files

- `result.md`: this report
- `engine\owasp-benchmark-engine.sarif`: SARIF 2.1.0 (engine only)
- `engine\owasp_scan_input_20261208-195833.json` and `.md`: the engine's JSON and Markdown reports
- `engine\console.txt`: console log
- `engine_score.json`: per-category scoring detail (engine only)
- `engine_agent\owasp-benchmark-engine-agent.sarif`: SARIF after the agent's review (dismissed alerts removed)
- `engine_agent\owasp_scan_input_20261213-185716.json` and `.md`: the full report with every verdict and the agent's reasoning
- `engine_agent\console.txt` and `console.err.txt`: the run log (agent verdicts and progress)
- `engine_agent_score.json`: per-category scoring detail (engine plus agent)
