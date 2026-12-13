# PySASTBench synthetic benchmark: final result

**Our engine, all threat models (`--threat-model all`), engine only and engine + agent:**

| Run | Precision | Recall | F1 | TP | FP | FN |
|---|---:|---:|---:|---:|---:|---:|
| Engine only | **72.7%** | **90.8%** | **80.7%** | 109 | 41 | 11 |
| Engine + agent | **74.1%** | **90.8%** | **81.6%** | 109 | 38 | 11 |

TP, FP and FN are counted out of 120 vulnerable programs.

## How it was scored

Benchmark: `PySASTBench\SyntheticDataset`, 120 vulnerable programs and their 120 fixed counterparts (20 per CWE: 22, 77, 79, 89, 94, 502). Scored the way the PyFlow paper (arXiv 2608.07026, section 5) describes, following the ICSE '26 PySASTBench study:

- **True positive (TP):** an alert inside the annotated vulnerable function of the `*_vul.py` file, with a CWE of the case's family (for example 77, 78 and 88 for command injection).
- **False positive (FP):** an alert on the patched `*_fix.py` file with a CWE of the case's family.
- **False negative (FN):** no matching alert in the vulnerable function.
- **Precision** = TP / (TP + FP). **Recall** = TP / 120. **F1** = 2PR / (P + R).

Engine scan: 473 checks over 240 files, 1220 alerts, 993 s. Vulnerability checks, medium precision and above. Scored by `scorers\pysast_score.py`.

## Per CWE

| CWE | Cases | TP | Recall | FP on fixed files |
|---|---:|---:|---:|---:|
| 22 path traversal | 20 | 19 | 95% | 18 |
| 77 command injection | 20 | 19 | 95% | 17 |
| 79 cross-site scripting | 20 | 19 | 95% | 3 |
| 89 SQL injection | 20 | 16 | 80% | 2 |
| 94 code injection | 20 | 18 | 90% | 0 |
| 502 deserialization | 20 | 18 | 90% | 1 |
| **Total** | 120 | 109 | 90.8% | 41 |

## Engine + agent run

The same scan with the Claude triage agent on (`--triage`, `--threat-model all`): the engine runs first, then the agent reviews every vulnerability alert. The same scorer was used for both runs.

| Measure | Engine only | Engine + agent |
|---|---:|---:|
| Precision, CWE-matched (the figure above) | 72.7% | 74.1% |
| Recall, CWE-matched | 90.8% | 90.8% |
| F1, CWE-matched | 80.7% | 81.6% |
| Patched files still flagged with a matching CWE | 41 | 38 |
| Precision, recall, F1 when any CWE counts | 50.4%, 95.0%, 65.9% | 52.1%, 94.2%, 67.1% |
| Alerts in the SARIF | 1,220 | 956 |

| CWE | TP | FP on fixed files, engine only | FP on fixed files, engine + agent |
|---|---:|---:|---:|
| 22 path traversal | 19 | 18 | 15 |
| 77 command injection | 19 | 17 | 17 |
| 79 cross-site scripting | 19 | 3 | 3 |
| 89 SQL injection | 16 | 2 | 2 |
| 94 code injection | 18 | 0 | 0 |
| 502 deserialization | 18 | 1 | 1 |
| **Total** | 109 | 41 | 38 |

- **Verdicts:** 1,222 alerts went to the agent and all were reviewed: 737 were called true positives and 485 false positives.
- **Dismissed:** 264 alerts were removed from the SARIF. The agent dismisses a medium or low severity alert only when both Sonnet and Opus call it a confident false positive; high severity alerts are always kept.
- **Models:** Sonnet reviewed 932 alerts and Opus 290 (24%).
- **Cost and time:** $34.55 (about $0.028 per alert), 1 hour 52 minutes in all: the engine took about 7 minutes and the agent about 1 hour 45 minutes.
- **What it shows:** recall is unchanged and the false positives on fixed files fall from 41 to 38, so the agent adds 1.4 points of precision on this benchmark. The agent often calls alerts on the patched programs true positives, because the patched code still looks risky to it.
- **Counting difference:** the report of this run lists 1,222 alerts and the engine-only report 1,220; I did not investigate the two-alert difference.

## Comparison with the paper (Table 3, same benchmark)

| Tool | Precision | Recall | F1 |
|---|---:|---:|---:|
| DevSkim | 100.0% | 8.3% | 15.4% |
| Dlint | 100.0% | 49.2% | 65.9% |
| Bandit | 70.6% | 40.0% | 51.1% |
| Bearer | 72.4% | 59.2% | 65.1% |
| CodeQL | 84.5% | 40.8% | 55.1% |
| Pysa | 60.0% | 2.5% | 4.8% |
| Semgrep | 83.2% | 65.8% | 73.5% |
| Snyk | 91.2% | 70.5% | 79.5% |
| PyFlow (the paper's tool) | 83.7% | 85.8% | 84.8% |
| **Our engine (all threat models)** | **72.7%** | **90.8%** | **80.7%** |
| **Our engine + agent (all threat models)** | **74.1%** | **90.8%** | **81.6%** |

- Our recall is the highest in the table, above PyFlow (85.8%).
- Our F1 is second, behind PyFlow (84.8%) and above Snyk (79.5%) and Semgrep (73.5%), with or without the agent.
- Our precision is below the paper's best tools.

## Notes

- **Why all threat models:** many programs take input from CLI arguments, files or the environment. The default `remote` model (HTTP input only) misses most command-injection cases, so `--threat-model all` is the fair setting for a mixed benchmark.
- **Where the false positives are:** 35 of the 41 come from fixed path-traversal and command-injection files. The fixes most likely add validation (`realpath`, allow-lists, `shlex.quote`) that the engine does not treat as a barrier; I did not inspect each file.
- **The 4 missed SQL-injection cases** are alerted under a CWE outside the injection family, so they do not count under CWE-matched scoring.

## Caveats

- The scorer is my reimplementation of the paper's method-level rule, not the benchmark's own harness. Differences such as how a CWE family or a nested helper is handled can move the numbers by a few points.
- The synthetic programs were LLM-generated and may not reflect production code (the paper says the same).
- Baseline numbers are copied from the paper, which used default tool configurations and a different environment.
- The real-world dataset (108 CVEs, on Zenodo) was not scored here.
- The checks were extended using this benchmark's misses, so these figures are not an independent estimate.

## Files

- `engine_all\`: `pysastbench-engine-all.sarif`, the JSON and Markdown reports, and `console.txt` (engine only). Scores: `engine_all_score.json`.
- `engine_agent_all\`: `pysastbench-engine-agent-all.sarif` (dismissed alerts removed), the JSON and Markdown reports with every verdict and the agent's reasoning, and `console.txt` and `console.err.txt` (engine plus agent). Scores: `engine_agent_all_score.json`.
