# Benchmark results

Results of the engine on four benchmarks. Each folder holds the engine's output (SARIF, JSON and Markdown reports, run log) and the scoring data; the folders that have a `result.md` explain how the run was scored.

| Folder | Benchmark | What it is | Engine-only result |
|---|---|---|---|
| `nimbus` | Nimbus Desk (benchmark-v1.3 rubric) | A Python application with 287 vulnerability cases and 100 traps (safe look-alikes) | Rubric score, recall, precision. Engine only, `remote`: 63.6 (C), 63.8%, 34.7%. Engine + agent, `remote`: 65.6 (C), 64.1%, 46.5%. Engine only, all threat models: 67.2 (C), 68.6%, 32.3%. Engine + agent, all threat models: 68.8 (C), 69.0%, 41.3% |
| `owasp-juice-shop` | OWASP Juice Shop | A deliberately vulnerable Node.js app; 27 coding challenges with marked vulnerable code | 19 of 27 found at the marked line (70%), 21 of 27 at the snippet level (78%). No false-positive rate: the app has no safe code |
| `owasp-python-benchmark` | OWASP BenchmarkPython v0.1 | 1230 Flask test cases: 452 vulnerable and 778 safe, 14 categories | TPR 86.3%, FPR 14.1%, score +72.1%, precision 78.0%, F1 81.9%; with the agent TPR 86.3%, FPR 12.7%, score +73.6%, precision 79.8%, F1 82.9% |
| `pysastbench` | PySASTBench synthetic dataset (ICSE '26) | 120 vulnerable programs and their 120 fixed versions, 6 CWEs | Precision 72.7%, recall 90.8%, F1 80.7% (`--threat-model all`); with the agent 74.1%, 90.8%, 81.6% |

## Reading the numbers

- **Not independent estimates.** The engine's checks were extended using the misses on the Nimbus, OWASP BenchmarkPython and Juice Shop runs, so those three figures are higher than they would be on code the checks never saw. The PySASTBench figure is also from the engine after that work.
- **Different scoring rules.** Each benchmark has its own rubric (a score out of 100 for Nimbus, TPR minus FPR for OWASP BenchmarkPython, precision and recall at function level for PySASTBench, marked-line and snippet hits for Juice Shop). The numbers cannot be compared with each other.
- **Scorers are reimplementations.** The scoring scripts in `scorers\` are my reimplementation of each published method, not the authors' own tools. Only part of the Nimbus rubric's CWE families is published, so unlisted families match exactly. The scripts contain absolute paths to the sandbox and the downloaded datasets.
- **Threat model.** Web benchmarks use the default `remote` threat model, and the Nimbus row lists both the `remote` and the all-threat-model runs. PySASTBench takes input from the command line and files, so it was run with `--threat-model all`; with `remote` its command-injection cases score zero.

## Folder contents

- `nimbus\`: `result.md`, `engine\` (engine only, `remote` threat model), `engine_agent\` (engine plus agent, `remote`), `engine_all\` (engine only, all threat models, run from scratch), `engine_agent_all\` (engine plus agent, all threat models, run from scratch), and their `*_score.json`.
- `owasp-juice-shop\`: `result.md`, `engine\` and `engine_score.json` (engine only), `engine_agent\` and `engine_agent_score.json` (engine plus agent).
- `owasp-python-benchmark\`: `result.md`, `engine\` and `engine_score.json` (engine only), `engine_agent\` and `engine_agent_score.json` (engine plus agent).
- `pysastbench\`: `result.md`, `engine_all\` and `engine_all_score.json` (engine only), `engine_agent_all\` and `engine_agent_all_score.json` (engine plus agent).
- `scorers\`: `bench_score.py` (Nimbus), `owasp_score.py`, `pysast_score.py`, `js_score.py` with `js_gt.py` and `js_gt.json` (the Juice Shop ground truth).
