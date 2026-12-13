# Nimbus Desk benchmark: engine, engine + agent, and all-threat-model results

Benchmark: Nimbus Desk, a Python application (Django, FastAPI, Flask, plain Python, and an LLM / MCP agent layer) with an answer key of **287 real vulnerabilities ("cases")** and **100 safe look-alikes ("traps")**. Each case has a file, a line and one CWE. Scored with the benchmark-v1.3 rubric (a score from 0 to 100 and a grade; A is 85 and above, B 75, C 60, D below).

Scan target: 293 files. Settings common to all runs: vulnerability checks, medium precision and above. Three runs, each labelled below with its threat model: **engine only** and **engine plus agent**, where a Claude agent reviews every alert, both with the default `remote` threat model (473 checks); and **engine only with all threat models** (`--threat-model all`, 485 checks), which is also compared with the `remote` engine run in its own section below the tables.

## Result

| Measure | Engine only, `remote` | Engine + agent, `remote` | Engine only, `all` |
|---|---:|---:|---:|
| **Benchmark score (0 to 100)** | **63.6** | **65.6** | **67.2** |
| **Grade** | **C** | **C** | **C** |
| Cases detected | 183 of 287 (63.8%) | 184 of 287 (64.1%) | 197 of 287 (68.6%) |
| Precision | 34.7% | 46.5% | 32.3% |
| F1 | 44.9% | 53.9% | 44.0% |
| Must-find recall (136 critical and high cases of the two easier tiers) | 87 of 136 (64.0%) | 87 of 136 (64.0%) | 97 of 136 (71.3%) |
| Severity-weighted recall | 64.5% | 64.8% | 69.8% |
| Frequency-weighted recall | 65.2% | 65.6% | 69.5% |
| CWE accuracy (exact CWE among detected cases) | 99.5% | 99.5% | 97.5% |
| Recall on the hardest tiers (T3 and T4, 93 cases) | 65.6% | 66.7% | 68.8% |
| Findings reported | 558 | 426 | 642 |
| False positives | 345 | 212 | 412 |
| Traps flagged (of 100) | 19 | 10 | 22 |
| Youden score (recall minus trap false-positive rate) | 0.448 | 0.541 | 0.466 |
| Run time | 11.9 min | 27.4 min (agent 14.9 min, cost $5.11) | 9.9 min (from scratch, no cache) |

The two `remote` columns are the same scan before and after the agent's review. The `all` column is a separate engine-only scan with a wider set of input sources, so it is not comparable with the engine + agent column.

The agent run reviewed all 558 alerts (322 confirmed, 232 judged false positives, 4 left for manual review) and dismissed 133 of them. It removed false positives, which lifted precision by 12 points, but it found no new cases: recall rose by one case.

## How the score is built

The score is 100 times a weighted sum of six parts. The four recall parts carry 75% of the weight, so a run with high precision and low recall cannot score well.

| Part | Weight | Engine, `remote` | Engine + agent, `remote` |
|---|---:|---:|---:|
| Must-find recall | 30 points | 19.19 | 19.19 |
| Frequency-weighted recall | 20 | 13.04 | 13.12 |
| Severity-weighted recall | 15 | 9.68 | 9.72 |
| Precision | 15 | 5.20 | 6.97 |
| CWE accuracy | 10 | 9.95 | 9.95 |
| Recall on tiers T3 and T4 | 10 | 6.56 | 6.67 |
| **Total** | 100 | **63.61** | **65.61** |

A case is detected when a finding is in the same file, within 3 lines of the case's line, and has the case's CWE or a CWE of the same family. A finding that detects no case is a false positive, including a genuine bug the answer key does not list.

## Recall by tier, part and framework (cases detected)

| Group | Engine, `remote` | Engine + agent, `remote` |
|---|---:|---:|
| Tier 1 (direct) | 65 of 98 | 65 of 98 |
| Tier 2 | 57 of 96 | 57 of 96 |
| Tier 3 | 46 of 71 | 47 of 71 |
| Tier 4 (hardest flows) | 15 of 22 | 15 of 22 |
| General Python | 114 of 192 | 115 of 192 |
| LLM / MCP / AI endpoint | 69 of 95 | 69 of 95 |
| Django | 32 of 47 | 32 of 47 |
| FastAPI | 57 of 77 | 57 of 77 |
| Flask | 54 of 77 | 54 of 77 |
| MCP agent | 24 of 35 | 24 of 35 |
| Plain Python | 16 of 51 | 17 of 51 |

## By category (cases detected)

| Category | Engine, `remote` | Engine + agent, `remote` |
|---|---:|---:|
| A1. Command / code injection | 13 of 18 | 13 of 18 |
| A2. Broken auth / authorization | 11 of 18 | 11 of 18 |
| A3. File access through AI tools | 5 of 6 | 5 of 6 |
| A4. Unbounded consumption | 3 of 5 | 3 of 5 |
| A5. Unsafe model loading | 7 of 9 | 7 of 9 |
| A6. SSRF through AI tools | 8 of 9 | 8 of 9 |
| A7. Secret exposure | 4 of 5 | 4 of 5 |
| A8. Prompt injection | 10 of 13 | 10 of 13 |
| A9. Improper LLM output handling | 6 of 7 | 6 of 7 |
| A10. Excessive agency | 0 of 3 | 0 of 3 |
| A11. Memory poisoning | 2 of 2 | 2 of 2 |
| G1. Path traversal / file handling | 14 of 25 | 14 of 25 |
| G2. Cross-site scripting | 12 of 16 | 12 of 16 |
| G3. Resource exhaustion / DoS | 11 of 17 | 12 of 17 |
| G4. Sensitive information exposure | 5 of 15 | 5 of 15 |
| G5. Server-side request forgery | 5 of 10 | 5 of 10 |
| G6. Code injection | 9 of 14 | 9 of 14 |
| G7. Insecure deserialization | 12 of 14 | 12 of 14 |
| G8. Broken access control | 3 of 15 | 3 of 15 |
| G9. OS command injection | 8 of 13 | 8 of 13 |
| G10. Broken authentication | 7 of 10 | 7 of 10 |
| G11. Injection (SQL, NoSQL, LDAP, XPath) | 6 of 11 | 6 of 11 |
| G12. Open redirect | 3 of 3 | 3 of 3 |
| G13. CSRF / CORS | 2 of 4 | 2 of 4 |
| G14. Cryptographic failures | 6 of 8 | 6 of 8 |
| G15. Header / log / CSV injection | 1 of 3 | 1 of 3 |
| G16. XXE | 2 of 3 | 2 of 3 |
| G17. Race / temp files | 2 of 2 | 2 of 2 |
| G18. Exceptional conditions | 2 of 3 | 2 of 3 |
| G19. Security misconfiguration | 2 of 4 | 2 of 4 |
| G20. Insecure permissions | 2 of 2 | 2 of 2 |

## Engine only, all threat models

The same scan with `--threat-model all` instead of the default `remote`. Besides HTTP input and language-model output, command-line arguments, environment variables, standard input, files, database rows, queue messages and response data now count as attacker-controlled. The run was engine only (no agent, no cost) and from scratch: every cache was off (parse, compiled-query and result caches), nothing was resumed from an earlier run, and all 293 files were parsed again. It took 9.9 minutes in all (extraction 11 s, the Python checks about 6 min, the JavaScript checks 3 s, and about 3.7 min of start-up before the Python stage that I believe is loading the query pack with its cache off).

| Measure | Engine only, `remote` | Engine only, `all` |
|---|---:|---:|
| **Benchmark score (0 to 100)** | 63.6 | **67.2** |
| **Grade** | C | C |
| Cases detected | 183 of 287 (63.8%) | 197 of 287 (68.6%) |
| Precision | 34.7% | 32.3% |
| F1 | 44.9% | 44.0% |
| Must-find recall | 87 of 136 (64.0%) | 97 of 136 (71.3%) |
| Severity-weighted recall | 64.5% | 69.8% |
| Frequency-weighted recall | 65.2% | 69.5% |
| CWE accuracy (exact CWE among detected cases) | 99.5% | 97.5% |
| Recall on the hardest tiers (T3 and T4, 93 cases) | 65.6% | 68.8% |
| Findings reported | 558 | 642 |
| False positives | 345 | 412 |
| Traps flagged (of 100) | 19 | 22 |
| Youden score | 0.448 | 0.466 |
| Run time | 11.9 min | 9.9 min (from scratch) |

| Score part | Weight | `remote` | `all` |
|---|---:|---:|---:|
| Must-find recall | 30 points | 19.19 | 21.40 |
| Frequency-weighted recall | 20 | 13.04 | 13.89 |
| Severity-weighted recall | 15 | 9.68 | 10.47 |
| Precision | 15 | 5.20 | 4.85 |
| CWE accuracy | 10 | 9.95 | 9.75 |
| Recall on tiers T3 and T4 | 10 | 6.56 | 6.88 |
| **Total** | 100 | **63.61** | **67.24** |

| Group | `remote` | `all` |
|---|---:|---:|
| Tier 1 (direct) | 65 of 98 | 72 of 98 |
| Tier 2 | 57 of 96 | 61 of 96 |
| Tier 3 | 46 of 71 | 49 of 71 |
| Tier 4 (hardest flows) | 15 of 22 | 15 of 22 |
| General Python | 114 of 192 | 127 of 192 |
| LLM / MCP / AI endpoint | 69 of 95 | 70 of 95 |
| Django | 32 of 47 | 34 of 47 |
| FastAPI | 57 of 77 | 57 of 77 |
| Flask | 54 of 77 | 56 of 77 |
| MCP agent | 24 of 35 | 25 of 35 |
| Plain Python | 16 of 51 | 25 of 51 |

The 14 extra cases are all in five categories:

| Category | `remote` | `all` |
|---|---:|---:|
| G1. Path traversal / file handling | 14 of 25 | 21 of 25 |
| G9. OS command injection | 8 of 13 | 11 of 13 |
| G6. Code injection | 9 of 14 | 11 of 14 |
| G11. Injection (SQL, NoSQL, LDAP, XPath) | 6 of 11 | 7 of 11 |
| A3. File access through AI tools | 5 of 6 | 6 of 6 |

- **What `all` adds:** recall rises by 14 cases (4.8 points), mostly in plain Python (9 more). That fits flaws reached through command-line arguments, files and the environment, though I did not check each case. The score rises 3.6 points.
- **What it costs:** the extra sources raise false positives from 345 to 412 and flagged traps from 19 to 22, so precision falls 2.4 points and F1 falls 0.9 points. The largest false-positive rule is `PSA-PY-008` (file path built from untrusted input), which rises from 22 to 79 false positives.
- **Unchanged:** the other 26 categories have identical counts in both runs.

## Where the engine is weakest (`remote` run)

The largest gaps:
- **Missing authorization** (CWE-862: 8 of 9 missed) and **object-level authorization** (CWE-639: 5 of 6 missed). Broken access control as a category is 3 of 15.
- **Sensitive information exposure** (G4: 5 of 15), including CWE-200 (0 of 3).
- **Excessive agency** in agent tools (A10: 0 of 3), and CWE-749 and CWE-942 (0 of 3 and 0 of 2).
- **Path traversal, command injection, SSRF and XSS** still miss 5 to 6 cases each (CWE-22, 78 and 918: 6 each; CWE-79: 5).
- **False positives:** 345 findings matched no case. The answer key counts a genuine bug it does not list as a false positive, so precision understates the engine's accuracy somewhat. The agent run brings this down to 212.

## Reading this result

- **Not an independent estimate.** The engine's checks were extended using the misses on this benchmark as a guide, so this score is higher than it would be on code the checks never saw.
- **My reimplementation of the scorer.** The scoring script follows the published benchmark-v1.3 rubric, but only 13 of the rubric's 25 CWE families are known to me, so CWEs outside those families match only exactly. A finding with no CWE never detects a case.
- **One run per configuration.** There are no repeat runs, so there is no spread to report.

## Files

- `engine\`: the engine-only run (SARIF `nimbus-engine.sarif`, JSON and Markdown report, run log)
- `engine_agent\`: the engine-plus-agent run (SARIF `nimbus-engine-agent.sarif`, JSON and Markdown report, run log)
- `engine_all\`: the engine-only run with all threat models, from scratch (SARIF `nimbus-engine-all.sarif`, JSON and Markdown report, run log)
- `engine_score.json`, `engine_agent_score.json` and `engine_all_score.json`: the scoring data (per case missed, per rule false positives, tier, framework and category breakdowns)
