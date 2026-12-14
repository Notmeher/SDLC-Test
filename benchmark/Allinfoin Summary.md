# Nimbus Desk benchmark-v1.3: latest-run comparison

## 1. Summary

- PR Security Agent engine + agent (Triage) led on score (65.65) and recall (184 of 287, 64.1%). The engine alone detected one fewer case and reported 133 more false positives (343 vs. 210).
- Triage also had the best F1 (54.0%) and Youden score (54.1%). Semgrep had the highest precision (65.0%) and the fewest false positives (42) and flagged traps (9 of 100), but it detected only 78 cases.
- CodeQL found 109 cases to Semgrep's 78. Semgrep was more precise (65.0% vs. 40.2%) and produced fewer false positives (42 vs. 162).
- The baselines caught 30 cases missed by both PR Security Agent runs; 41 cases were found by all four runs and 73 were missed by all four.
- The 95% score intervals overlap for the two PR Security Agent runs and for CodeQL vs. Semgrep. These overlaps do not establish that the scores differ, nor do they prove the runs are statistically tied.
- No run met the benchmark's "trusted for Python" requirements.
- Two runs with all threat models (section 7) scored 67.2 (engine only) and 68.8 (engine + agent), against 63.6 and 65.6 with the default threat model. All threat models find more cases (197 and 198 against 183 and 184) and add false positives (412 and 281 against 345 and 212).

## 2. The benchmark

The frozen answer key defines **287 vulnerable cases** and **100 safe look-alikes**. The vulnerable cases cover General Python and LLM / MCP / AI endpoints. Section 6 gives the full category and primary-CWE counts alongside each run's recall. Categories and CWEs are separate groupings of the same 287 cases.

| Group | Cases |
| --- | --- |
| T1 | 98 |
| T2 | 96 |
| T3 | 71 |
| T4 | 22 |
| Must-find | 136 |
| SAST-addressable: taint / configuration | 222 (191 / 31) |
| Other: policy / AI semantic | 65 (47 / 18) |

Scorer commit: `7b53d68175f33dcf6b2da92ab3aca3d6a1aa709a` (unmodified). Ground-truth SHA-256, normalized to LF line endings: `e6ada4ebe53f75ba1664b314afd42bcfa1200fc03bcca0078f17b86a8fc56b2d`.

## 3. How scoring works

**Matching.** A finding must point to the same normalized file and its line range must overlap the case line plus or minus three lines. It must carry the case's CWE (exact match) or one in the same [CWE equivalence family](../../../cwe_equivalence.json). The scorer prefers exact over family matches, then the closest start line, then rule ID and message for ties. A finding without a CWE is at most a location-only match. A wrong CWE does not earn credit. Alternate labels and trace locations count only in separate diagnostic recall figures, not in the official score.

**Deduplication and false positives.** The scorer merges alerts with identical file, start line, end line, CWE tuple, and rule ID. Each detected case earns one true positive even if several alerts match it. Unique alerts that match no vulnerable case count as false positives, except unmatched alerts on recognized import lines when import-line information is provided; the scorer reports those separately. Alerts outside `app/`, including the dependency alerts on `requirements.txt` in these runs, cannot match a case. A benchmark false positive is an unmatched alert, not a ruling on whether the underlying code is safe.

**Traps.** A trap is flagged when a finding matches its file, line window and exact or equivalent CWE. Several alerts on one trap still flag one trap. Trap findings can also contribute to the alert-level false-positive count; do not add the two counts together.

All rates below are fractions before display rounding. The scorer returns zero for a ratio with an empty denominator.

| Metric | Calculation |
|---|---|
| Recall | Detected vulnerable cases / all vulnerable cases. Tier and category recall use the same formula within the group. |
| Precision | Detected vulnerable cases / (detected vulnerable cases + benchmark false positives). |
| F1 | `2 * precision * recall / (precision + recall)`. |
| Trap false-positive rate | Flagged traps / all traps. |
| Youden score | Recall minus trap false-positive rate. This is separate from the weighted score. |
| Must-find recall | Detected must-find cases / all must-find cases. |
| Severity-weighted recall | Sum of severity weights for detected cases / sum for all vulnerable cases. Critical = 4, High = 3, Medium = 2. |
| Frequency-weighted recall | Sum of frequency weights for detected cases / sum for all vulnerable cases. The key stores each case's weight, based on its category's advisory share divided by the number of cases in that category. |
| Exact CWE accuracy | Exact-CWE detections / all detections. |
| Family CWE accuracy | Exact or equivalent-CWE detections / all detections. A detection already requires one of these matches. |
| Line accuracy | Detections / cases whose selected match was exact, equivalent, or location-only (CWE-less). This is not the share of all alerts within the line window. |
| SAST-addressable recall | Detected cases classified `taint` or `config` / all cases in those two finding classes. |

**Weighted score (0 to 100).** Multiply the sum below by 100. The four recall components carry 75% of the weight.

| Component | Weight |
|---|---:|
| Must-find recall | 30.0% |
| Frequency-weighted recall | 20.0% |
| Severity-weighted recall | 15.0% |
| Precision | 15.0% |
| Exact CWE accuracy | 10.0% |
| Combined T3 + T4 recall | 10.0% |

**Grade and confidence intervals.** A starts at 85.00, B at 75.00, C at 60.00, and D is below 60.00. The scorer samples 287 cases with replacement 2,000 times (seed `20261130`), holds the observed false-positive count fixed, and recalculates the score on each sample. The sorted 2.5th and 97.5th percentile scores form the 95% interval. For proportions such as recall and precision, the scorer instead uses the 95% Wilson interval (`z = 1.959964`).

**Trusted for Python.** A run needs grade A and all 23 targets:

| Target group | Thresholds |
|---|---|
| Core detection | Recall >= 80.0%; must-find recall >= 95.0%; precision >= 85.0%; F1 >= 82.0% |
| Weighted recall | Severity and frequency each >= 85.0% |
| Label and line accuracy | Exact CWE >= 75.0%; family CWE >= 95.0%; line >= 90.0% |
| Difficulty | T1 >= 95.0%; T2 >= 85.0%; T3 >= 70.0%; T4 >= 50.0% |
| Benchmark parts | General Python >= 85.0%; LLM / MCP / AI >= 75.0% |
| Frameworks | Flask, Django, FastAPI, plain Python, and MCP/agent each >= 80.0% |
| Safe traps and prompt injection | Trap false-positive rate <= 15.0%; Youden >= 70.0%; CWE-1427 recall >= 70.0% |

## 4. Run details

| Label | Tool / version | Configuration | Date | Finding input to scorer | Results | Agent model | Run cost (USD) |
|---|---|---|---|---|---:|---|---|
| Engine | PR Security Agent | Engine only | 2026-12-08 | [Engine SARIF](nimbus/engine/nimbus-engine.sarif) | 558 | Not applicable | None (no agent) |
| Triage | PR Security Agent | Engine + LLM triage | 2026-12-08 | [Triage SARIF](nimbus/engine_agent/nimbus-engine-agent.sarif) | 426 | `claude-sonnet-5-5` | $5.11\* |
| Engine, all threat models | PR Security Agent | Engine only, `--threat-model all`, from scratch | 2026-12-13 | [Engine SARIF, all threat models](nimbus/engine_all/nimbus-engine-all.sarif) | 642 | Not applicable | None (no agent) |
| Triage, all threat models | PR Security Agent | Engine + LLM triage, `--threat-model all`, from scratch | 2026-12-14 | [Triage SARIF, all threat models](nimbus/engine_agent_all/nimbus-engine-agent-all.sarif) | 512 | `claude-sonnet-5-5`, `claude-opus-5-5` | $23.78 |
| Semgrep | Semgrep OSS 1.187.0 | Registry rules | 2026-12-01 | [Normalized findings](../../extra_baselines/benchmark-v1.3/semgrep-1.187.0/semgrep-1.187.0.findings.json), from [native JSON](../../extra_baselines/benchmark-v1.3/semgrep-1.187.0/nimbus-desk-semgrep-1.187.0.json) | 137 | Not applicable | Not available |
| CodeQL | CodeQL 2.27.6 | Extended + local threat model + experimental security queries | 2026-12-02 | `codeql-extended-local-experimental.sarif`; not available in the repo, named in the [run analysis](codeql_2.27.6_analysis.md#9-files) | 287 | Not applicable | Not available |

Both CodeQL owner runs are dated December 2. The selected configuration scored 45.68; the same-day Extended run scored 43.61 and reproduced the official Extended baseline. The other official configurations (Extended + local, Extended + experimental, security-and-quality) are from December 1. See the [CodeQL analysis](codeql_2.27.6_analysis.md). Costs for the Semgrep and CodeQL runs are not stated in the [manifest](../MANIFEST.csv) or the linked run analyses.

**PR Security Agent runs.** The Engine and Triage runs scanned the Nimbus Desk application (293 files) with default settings: vulnerability checks at medium precision and above, the `remote` threat model and 473 checks (in `nimbus`). The two runs with all threat models (485 checks) are compared in section 7.

| Run | Run time | Alerts reviewed by the agent | Alerts dismissed | Cost |
|---|---:|---|---:|---:|
| Engine | 11.9 min | Not applicable | Not applicable | None |
| Triage | 27.4 min (of which the agent 14.9 min)\* | 558: 322 confirmed, 232 judged false positives, 4 left for manual review | 133 | $5.11\* |
| Engine, all threat models | 9.9 min | Not applicable | Not applicable | None |
| Triage, all threat models | 70.5 min (engine 8.5 min, agent 62 min) | 642: 354 confirmed, 285 judged false positives, 3 left for manual review | 131 | $23.78 |

\* Most of the Triage run's verdicts came from the agent's verdict cache: 433 of its 558 verdicts were cached at no cost, and only 125 were fresh reviews. Its $5.11 and its 14.9 agent minutes cover only those 125 reviews, so they are not a from-scratch cost or time. The two runs with all threat models were run from scratch with every cache off (the Triage run with all threat models had no cached verdicts), and its cost per alert (about $0.037) is close to the fresh-review cost of the Triage run (about $0.04).

The agent removed false positives, which lifted precision, but it found almost no new cases: Triage detected one more case than the engine, and Triage with all threat models one more than the engine with all threat models.

PR Security Agent 0.1.0, Codeblocks, Inspectra and Claude Code are listed in the [all-tools comparison](all_tools_comparison.md).

## 5. Head-to-head comparison

Bold marks the best result or a tie for best. Lower is better for false positives and traps; confidence intervals have no best value. The Engine and Triage columns are the runs with the default `remote` threat model; the engine run with all threat models is in section 7.

| Metric | Engine (`remote`) | Triage (`remote`) | Semgrep | CodeQL |
| --- | --- | --- | --- | --- |
| Benchmark score / 100 | 63.63 | **65.65** | 38.56 | 45.68 |
| 95% score interval | 58.96 to 68.19 | 60.97 to 70.28 | 33.67 to 43.88 | 40.51 to 50.77 |
| Grade | **C** | **C** | D | D |
| Detected / 287 | 183 / 287 | **184 / 287** | 78 / 287 | 109 / 287 |
| Missed | 104 | **103** | 209 | 178 |
| Recall | 63.8% | **64.1%** | 27.2% | 38.0% |
| Precision | 34.8% | 46.7% | **65.0%** | 40.2% |
| F1 | 45.0% | **54.0%** | 38.3% | 39.1% |
| Youden | 44.8% | **54.1%** | 18.2% | 25.0% |
| Must-find recall | **64.0%** | **64.0%** | 27.2% | 47.8% |
| Severity-weighted recall | 64.5% | **64.8%** | 31.5% | 40.2% |
| Frequency-weighted recall | 65.2% | **65.6%** | 23.7% | 35.6% |
| T3 + T4 recall | 65.6% | **66.7%** | 32.3% | 28.0% |
| SAST-addressable recall | 67.6% | **68.0%** | 35.1% | 49.1% |
| Exact CWE accuracy | **99.5%** | **99.5%** | 79.5% | 93.6% |
| Family CWE accuracy | **100.0%** | **100.0%** | **100.0%** | **100.0%** |
| Line accuracy | **100.0%** | **100.0%** | **100.0%** | **100.0%** |
| T1 recall | **66.3%** | **66.3%** | 27.6% | 42.9% |
| T2 recall | **59.4%** | **59.4%** | 21.9% | 42.7% |
| T3 recall | 64.8% | **66.2%** | 28.2% | 29.6% |
| T4 recall | **68.2%** | **68.2%** | 45.5% | 22.7% |
| False positives | 343 | 210 | **42** | 162 |
| Traps flagged / 100 | 19 / 100 | 10 / 100 | **9 / 100** | 13 / 100 |
| Targets passed / 23 | 5 / 23 | **6 / 23** | 4 / 23 | 4 / 23 |
| Trusted for Python | No | No | No | No |

## 6. Case-level comparison

These are strict detections. For the selected CodeQL run, its [analysis](codeql_2.27.6_analysis.md#4-what-the-local-threat-model-and-the-experimental-queries-added) identifies its case set as the exact union of the committed Extended + local and Extended + experimental baseline detections. Their union yields 109 cases, adding `PYB-134`, `PYB-136` and `PYB-137` to the local baseline. This recovers detection status only, not the alert that the owner run credited. No scanner or scorer was rerun.

### Recall by category and primary CWE

Cells show detections and within-group recall. Groups below five cases are small enough that a single match can materially change the rate.

| Category | Cases | Engine | Triage | Semgrep | CodeQL |
| --- | --- | --- | --- | --- | --- |
| G1. Path traversal / file handling | 25 | 14 (56.0%) | 14 (56.0%) | 2 (8.0%) | 21 (84.0%) |
| G2. Cross-site scripting | 16 | 12 (75.0%) | 12 (75.0%) | 10 (62.5%) | 5 (31.2%) |
| G3. Resource exhaustion / DoS | 17 | 11 (64.7%) | 12 (70.6%) | 0 (0.0%) | 5 (29.4%) |
| G4. Sensitive information exposure | 15 | 5 (33.3%) | 5 (33.3%) | 0 (0.0%) | 1 (6.7%) |
| G5. Server-side request forgery | 10 | 5 (50.0%) | 5 (50.0%) | 0 (0.0%) | 7 (70.0%) |
| G6. Code injection | 14 | 9 (64.3%) | 9 (64.3%) | 7 (50.0%) | 6 (42.9%) |
| G7. Insecure deserialization | 14 | 12 (85.7%) | 12 (85.7%) | 14 (100.0%) | 10 (71.4%) |
| G8. Broken access control | 15 | 3 (20.0%) | 3 (20.0%) | 0 (0.0%) | 0 (0.0%) |
| G9. OS command injection | 13 | 8 (61.5%) | 8 (61.5%) | 5 (38.5%) | 10 (76.9%) |
| G10. Broken authentication | 10 | 7 (70.0%) | 7 (70.0%) | 2 (20.0%) | 3 (30.0%) |
| G11. Injection (SQL, NoSQL, LDAP, XPath) | 11 | 6 (54.5%) | 6 (54.5%) | 7 (63.6%) | 5 (45.5%) |
| G12. Open redirect | 3 | 3 (100.0%) | 3 (100.0%) | 0 (0.0%) | 2 (66.7%) |
| G13. CSRF / CORS | 4 | 2 (50.0%) | 2 (50.0%) | 2 (50.0%) | 0 (0.0%) |
| G14. Cryptographic failures | 8 | 6 (75.0%) | 6 (75.0%) | 3 (37.5%) | 5 (62.5%) |
| G15. Header / log / CSV injection | 3 | 1 (33.3%) | 1 (33.3%) | 0 (0.0%) | 0 (0.0%) |
| G16. XXE | 3 | 2 (66.7%) | 2 (66.7%) | 0 (0.0%) | 2 (66.7%) |
| G17. Race / temp files | 2 | 2 (100.0%) | 2 (100.0%) | 0 (0.0%) | 1 (50.0%) |
| G18. Exceptional conditions | 3 | 2 (66.7%) | 2 (66.7%) | 0 (0.0%) | 0 (0.0%) |
| G19. Security misconfiguration | 4 | 2 (50.0%) | 2 (50.0%) | 1 (25.0%) | 1 (25.0%) |
| G20. Insecure permissions | 2 | 2 (100.0%) | 2 (100.0%) | 2 (100.0%) | 2 (100.0%) |
| A1. Command / code injection | 18 | 13 (72.2%) | 13 (72.2%) | 14 (77.8%) | 9 (50.0%) |
| A2. Broken auth / authorization | 18 | 11 (61.1%) | 11 (61.1%) | 0 (0.0%) | 0 (0.0%) |
| A3. File access through AI tools | 6 | 5 (83.3%) | 5 (83.3%) | 1 (16.7%) | 6 (100.0%) |
| A4. Unbounded consumption | 5 | 3 (60.0%) | 3 (60.0%) | 0 (0.0%) | 0 (0.0%) |
| A5. Unsafe model loading | 9 | 7 (77.8%) | 7 (77.8%) | 6 (66.7%) | 1 (11.1%) |
| A6. SSRF through AI tools | 9 | 8 (88.9%) | 8 (88.9%) | 0 (0.0%) | 5 (55.6%) |
| A7. Secret exposure | 5 | 4 (80.0%) | 4 (80.0%) | 0 (0.0%) | 0 (0.0%) |
| A8. Prompt injection | 13 | 10 (76.9%) | 10 (76.9%) | 0 (0.0%) | 0 (0.0%) |
| A9. Improper LLM output handling | 7 | 6 (85.7%) | 6 (85.7%) | 2 (28.6%) | 2 (28.6%) |
| A10. Excessive agency | 3 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| A11. Memory poisoning | 2 | 2 (100.0%) | 2 (100.0%) | 0 (0.0%) | 0 (0.0%) |

| Primary CWE | Cases | Engine | Triage | Semgrep | CodeQL |
| --- | --- | --- | --- | --- | --- |
| CWE-22 | 17 | 11 (64.7%) | 11 (64.7%) | 2 (11.8%) | 16 (94.1%) |
| CWE-59 | 2 | 1 (50.0%) | 1 (50.0%) | 0 (0.0%) | 2 (100.0%) |
| CWE-73 | 7 | 6 (85.7%) | 6 (85.7%) | 1 (14.3%) | 5 (71.4%) |
| CWE-78 | 19 | 13 (68.4%) | 13 (68.4%) | 10 (52.6%) | 16 (84.2%) |
| CWE-79 | 19 | 14 (73.7%) | 14 (73.7%) | 11 (57.9%) | 5 (26.3%) |
| CWE-88 | 3 | 1 (33.3%) | 1 (33.3%) | 0 (0.0%) | 0 (0.0%) |
| CWE-89 | 11 | 8 (72.7%) | 8 (72.7%) | 8 (72.7%) | 5 (45.5%) |
| CWE-90 | 1 | 1 (100.0%) | 1 (100.0%) | 0 (0.0%) | 1 (100.0%) |
| CWE-93 | 1 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-94 | 10 | 7 (70.0%) | 7 (70.0%) | 10 (100.0%) | 3 (30.0%) |
| CWE-95 | 6 | 5 (83.3%) | 5 (83.3%) | 6 (100.0%) | 6 (100.0%) |
| CWE-117 | 1 | 1 (100.0%) | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-134 | 1 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-180 | 1 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 1 (100.0%) |
| CWE-200 | 3 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-208 | 2 | 2 (100.0%) | 2 (100.0%) | 0 (0.0%) | 1 (50.0%) |
| CWE-209 | 3 | 1 (33.3%) | 1 (33.3%) | 0 (0.0%) | 0 (0.0%) |
| CWE-269 | 4 | 2 (50.0%) | 2 (50.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-295 | 3 | 2 (66.7%) | 2 (66.7%) | 1 (33.3%) | 2 (66.7%) |
| CWE-306 | 7 | 3 (42.9%) | 3 (42.9%) | 0 (0.0%) | 0 (0.0%) |
| CWE-326 | 1 | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| CWE-327 | 1 | 1 (100.0%) | 1 (100.0%) | 0 (0.0%) | 1 (100.0%) |
| CWE-338 | 2 | 1 (50.0%) | 1 (50.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-346 | 3 | 2 (66.7%) | 2 (66.7%) | 0 (0.0%) | 0 (0.0%) |
| CWE-347 | 3 | 3 (100.0%) | 3 (100.0%) | 2 (66.7%) | 2 (66.7%) |
| CWE-352 | 2 | 2 (100.0%) | 2 (100.0%) | 2 (100.0%) | 0 (0.0%) |
| CWE-367 | 1 | 1 (100.0%) | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-377 | 1 | 1 (100.0%) | 1 (100.0%) | 0 (0.0%) | 1 (100.0%) |
| CWE-384 | 1 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-390 | 1 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-400 | 1 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-409 | 2 | 1 (50.0%) | 1 (50.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-434 | 4 | 1 (25.0%) | 1 (25.0%) | 0 (0.0%) | 3 (75.0%) |
| CWE-470 | 3 | 1 (33.3%) | 1 (33.3%) | 0 (0.0%) | 0 (0.0%) |
| CWE-489 | 2 | 2 (100.0%) | 2 (100.0%) | 1 (50.0%) | 1 (50.0%) |
| CWE-502 | 20 | 16 (80.0%) | 16 (80.0%) | 20 (100.0%) | 11 (55.0%) |
| CWE-532 | 5 | 3 (60.0%) | 3 (60.0%) | 0 (0.0%) | 1 (20.0%) |
| CWE-601 | 3 | 3 (100.0%) | 3 (100.0%) | 0 (0.0%) | 2 (66.7%) |
| CWE-611 | 3 | 2 (66.7%) | 2 (66.7%) | 0 (0.0%) | 2 (66.7%) |
| CWE-614 | 1 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-617 | 1 | 1 (100.0%) | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-636 | 1 | 1 (100.0%) | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-639 | 6 | 1 (16.7%) | 1 (16.7%) | 0 (0.0%) | 0 (0.0%) |
| CWE-640 | 1 | 1 (100.0%) | 1 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-643 | 1 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-674 | 5 | 4 (80.0%) | 4 (80.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-732 | 2 | 2 (100.0%) | 2 (100.0%) | 2 (100.0%) | 2 (100.0%) |
| CWE-749 | 3 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-770 | 7 | 4 (57.1%) | 4 (57.1%) | 0 (0.0%) | 0 (0.0%) |
| CWE-798 | 8 | 5 (62.5%) | 5 (62.5%) | 0 (0.0%) | 0 (0.0%) |
| CWE-829 | 3 | 3 (100.0%) | 3 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-835 | 2 | 0 (0.0%) | 1 (50.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-862 | 9 | 1 (11.1%) | 1 (11.1%) | 0 (0.0%) | 0 (0.0%) |
| CWE-863 | 5 | 4 (80.0%) | 4 (80.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-915 | 2 | 2 (100.0%) | 2 (100.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-916 | 1 | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) | 1 (100.0%) |
| CWE-918 | 19 | 13 (68.4%) | 13 (68.4%) | 0 (0.0%) | 12 (63.2%) |
| CWE-942 | 2 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-943 | 2 | 1 (50.0%) | 1 (50.0%) | 0 (0.0%) | 1 (50.0%) |
| CWE-1004 | 1 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-1236 | 1 | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-1333 | 5 | 5 (100.0%) | 5 (100.0%) | 0 (0.0%) | 5 (100.0%) |
| CWE-1336 | 4 | 3 (75.0%) | 3 (75.0%) | 0 (0.0%) | 0 (0.0%) |
| CWE-1427 | 15 | 12 (80.0%) | 12 (80.0%) | 0 (0.0%) | 0 (0.0%) |

### Overlap across the four runs

The family-level partition treats a case as found by PR Security Agent if either of its two runs caught it, and by the baselines if Semgrep or CodeQL caught it. The exact-pattern table supplies all case IDs, including those found by all four runs and those missed by all four.

| Family-level result | Cases |
| --- | --- |
| PR Security Agent and baseline families | 113 |
| PR Security Agent only | 71 |
| Semgrep and/or CodeQL only | 30 |
| None | 73 |
| Total | 287 |

| Runs that found the case (all others missed it) | Cases | Case IDs |
| --- | --- | --- |
| Engine, Triage, Semgrep, CodeQL | 41 | `PYB-009`, `PYB-012`, `PYB-025`, `PYB-033`, `PYB-036`, `PYB-079`, `PYB-080`, `PYB-081`, `PYB-083`, `PYB-084`, `PYB-092`, `PYB-093`, `PYB-094`, `PYB-096`, `PYB-097`, `PYB-098`, `PYB-103`, `PYB-120`, `PYB-121`, `PYB-123`, `PYB-125`, `PYB-134`, `PYB-136`, `PYB-142`, `PYB-143`, `PYB-146`, `PYB-159`, `PYB-175`, `PYB-181`, `PYB-186`, `PYB-188`, `PYB-190`, `PYB-193`, `PYB-194`, `PYB-237`, `PYB-248`, `PYB-276`, `PYB-277`, `PYB-280`, `PYB-281`, `PYB-285` |
| Engine, Triage, Semgrep | 22 | `PYB-027`, `PYB-028`, `PYB-029`, `PYB-031`, `PYB-035`, `PYB-037`, `PYB-095`, `PYB-099`, `PYB-101`, `PYB-141`, `PYB-154`, `PYB-155`, `PYB-162`, `PYB-177`, `PYB-178`, `PYB-179`, `PYB-180`, `PYB-208`, `PYB-213`, `PYB-249`, `PYB-250`, `PYB-251` |
| Engine, Triage, CodeQL | 50 | `PYB-002`, `PYB-003`, `PYB-004`, `PYB-006`, `PYB-008`, `PYB-013`, `PYB-014`, `PYB-016`, `PYB-018`, `PYB-020`, `PYB-026`, `PYB-034`, `PYB-039`, `PYB-040`, `PYB-041`, `PYB-042`, `PYB-043`, `PYB-060`, `PYB-070`, `PYB-072`, `PYB-073`, `PYB-076`, `PYB-078`, `PYB-122`, `PYB-127`, `PYB-137`, `PYB-148`, `PYB-149`, `PYB-151`, `PYB-152`, `PYB-158`, `PYB-161`, `PYB-168`, `PYB-169`, `PYB-170`, `PYB-185`, `PYB-187`, `PYB-191`, `PYB-212`, `PYB-214`, `PYB-234`, `PYB-235`, `PYB-236`, `PYB-238`, `PYB-239`, `PYB-243`, `PYB-244`, `PYB-246`, `PYB-272`, `PYB-273` |
| Engine, Triage | 70 | `PYB-015`, `PYB-030`, `PYB-044`, `PYB-045`, `PYB-047`, `PYB-049`, `PYB-050`, `PYB-052`, `PYB-055`, `PYB-058`, `PYB-062`, `PYB-064`, `PYB-085`, `PYB-086`, `PYB-087`, `PYB-090`, `PYB-107`, `PYB-117`, `PYB-118`, `PYB-130`, `PYB-133`, `PYB-135`, `PYB-138`, `PYB-153`, `PYB-160`, `PYB-165`, `PYB-171`, `PYB-172`, `PYB-173`, `PYB-176`, `PYB-195`, `PYB-196`, `PYB-198`, `PYB-199`, `PYB-200`, `PYB-201`, `PYB-202`, `PYB-203`, `PYB-204`, `PYB-207`, `PYB-210`, `PYB-211`, `PYB-215`, `PYB-216`, `PYB-220`, `PYB-223`, `PYB-224`, `PYB-226`, `PYB-227`, `PYB-229`, `PYB-230`, `PYB-231`, `PYB-232`, `PYB-240`, `PYB-242`, `PYB-245`, `PYB-247`, `PYB-252`, `PYB-253`, `PYB-254`, `PYB-257`, `PYB-260`, `PYB-261`, `PYB-262`, `PYB-263`, `PYB-264`, `PYB-265`, `PYB-270`, `PYB-271`, `PYB-283` |
| Semgrep | 12 | `PYB-023`, `PYB-102`, `PYB-140`, `PYB-144`, `PYB-145`, `PYB-182`, `PYB-183`, `PYB-184`, `PYB-189`, `PYB-255`, `PYB-256`, `PYB-284` |
| CodeQL | 15 | `PYB-001`, `PYB-005`, `PYB-007`, `PYB-010`, `PYB-017`, `PYB-019`, `PYB-022`, `PYB-071`, `PYB-077`, `PYB-119`, `PYB-124`, `PYB-233`, `PYB-241`, `PYB-274`, `PYB-286` |
| Semgrep, CodeQL | 3 | `PYB-082`, `PYB-100`, `PYB-126` |
| Triage | 1 | `PYB-054` |
| None | 73 | `PYB-011`, `PYB-021`, `PYB-024`, `PYB-032`, `PYB-038`, `PYB-046`, `PYB-048`, `PYB-051`, `PYB-053`, `PYB-056`, `PYB-057`, `PYB-059`, `PYB-061`, `PYB-063`, `PYB-065`, `PYB-066`, `PYB-067`, `PYB-068`, `PYB-069`, `PYB-074`, `PYB-075`, `PYB-088`, `PYB-089`, `PYB-091`, `PYB-104`, `PYB-105`, `PYB-106`, `PYB-108`, `PYB-109`, `PYB-110`, `PYB-111`, `PYB-112`, `PYB-113`, `PYB-114`, `PYB-115`, `PYB-116`, `PYB-128`, `PYB-129`, `PYB-131`, `PYB-132`, `PYB-139`, `PYB-147`, `PYB-150`, `PYB-156`, `PYB-157`, `PYB-163`, `PYB-164`, `PYB-166`, `PYB-167`, `PYB-174`, `PYB-192`, `PYB-197`, `PYB-205`, `PYB-206`, `PYB-209`, `PYB-217`, `PYB-218`, `PYB-219`, `PYB-221`, `PYB-222`, `PYB-225`, `PYB-228`, `PYB-258`, `PYB-259`, `PYB-266`, `PYB-267`, `PYB-268`, `PYB-269`, `PYB-275`, `PYB-278`, `PYB-279`, `PYB-282`, `PYB-287` |

### Cases missed by both PR Security Agent runs but found by a baseline

| Case | File | Line | CWE | Tier | Detected by |
| --- | --- | --- | --- | --- | --- |
| PYB-001 | `app/pipelines/file_staging.py` | 19 | CWE-22 | T1 | CodeQL |
| PYB-005 | `app/pipelines/file_staging.py` | 38 | CWE-22 | T2 | CodeQL |
| PYB-007 | `app/pipelines/file_staging.py` | 29 | CWE-22 | T1 | CodeQL |
| PYB-010 | `app/jobs/backups.py` | 15 | CWE-22 | T1 | CodeQL |
| PYB-017 | `app/legacy_portal/documents.py` | 41 | CWE-59 | T2 | CodeQL |
| PYB-019 | `app/files/uploads.py` | 21 | CWE-434 | T1 | CodeQL |
| PYB-022 | `app/files/uploads.py` | 33 | CWE-434 | T1 | CodeQL |
| PYB-023 | `app/web/views/profile.py` | 30 | CWE-79 | T3 | Semgrep |
| PYB-071 | `app/reports/pdf_render.py` | 16 | CWE-918 | T3 | CodeQL |
| PYB-077 | `app/reports/pdf_render.py` | 24 | CWE-918 | T2 | CodeQL |
| PYB-082 | `app/plugins/hooks.py` | 10 | CWE-95 | T1 | Semgrep, CodeQL |
| PYB-100 | `app/integrations/crm_sync.py` | 32 | CWE-502 | T1 | Semgrep, CodeQL |
| PYB-102 | `app/pipelines/state_restore.py` | 32 | CWE-502 | T3 | Semgrep |
| PYB-119 | `app/jobs/backups.py` | 45 | CWE-78 | T3 | CodeQL |
| PYB-124 | `app/jobs/backups.py` | 54 | CWE-78 | T1 | CodeQL |
| PYB-126 | `app/cli/maintenance.py` | 32 | CWE-78 | T3 | Semgrep, CodeQL |
| PYB-140 | `app/pipelines/ledger_import.py` | 14 | CWE-89 | T2 | Semgrep |
| PYB-144 | `app/billing/invoices.py` | 60 | CWE-89 | T2 | Semgrep |
| PYB-145 | `app/pipelines/ledger_import.py` | 37 | CWE-89 | T1 | Semgrep |
| PYB-182 | `app/agents/reflection.py` | 24 | CWE-94 | T2 | Semgrep |
| PYB-183 | `app/agents/executor.py` | 50 | CWE-94 | T3 | Semgrep |
| PYB-184 | `app/tools/shell_tool.py` | 5 | CWE-78 | T1 | Semgrep |
| PYB-189 | `app/gateway/run_api.py` | 71 | CWE-78 | T4 | Semgrep |
| PYB-233 | `app/tools/file_tool.py` | 20 | CWE-22 | T2 | CodeQL |
| PYB-241 | `app/web/assistant/fetch.py` | 15 | CWE-918 | T1 | CodeQL |
| PYB-255 | `app/rag/vector_store.py` | 158 | CWE-502 | T3 | Semgrep |
| PYB-256 | `app/web/assistant/cache.py` | 18 | CWE-502 | T1 | Semgrep |
| PYB-274 | `app/legacy_portal/documents.py` | 60 | CWE-180 | T2 | CodeQL |
| PYB-284 | `app/core/logging.py` | 26 | CWE-94 | T1 | Semgrep |
| PYB-286 | `app/integrations/git_sync.py` | 26 | CWE-295 | T2 | CodeQL |

### Flagged safe traps

| Run | Flagged / 100 | Trap case IDs |
| --- | --- | --- |
| Engine | 19 / 100 | `PYB-S001`, `PYB-S003`, `PYB-S006`, `PYB-S025`, `PYB-S026`, `PYB-S029`, `PYB-S030`, `PYB-S031`, `PYB-S066`, `PYB-S079`, `PYB-S081`, `PYB-S084`, `PYB-S088`, `PYB-S092`, `PYB-S095`, `PYB-S096`, `PYB-S097`, `PYB-S098`, `PYB-S100` |
| Triage | 10 / 100 | `PYB-S001`, `PYB-S003`, `PYB-S029`, `PYB-S030`, `PYB-S081`, `PYB-S084`, `PYB-S088`, `PYB-S092`, `PYB-S095`, `PYB-S098` |
| Semgrep | 9 / 100 | `PYB-S020`, `PYB-S027`, `PYB-S039`, `PYB-S044`, `PYB-S066`, `PYB-S068`, `PYB-S083`, `PYB-S084`, `PYB-S098` |
| CodeQL | 13 / 100 | `PYB-S001`, `PYB-S002`, `PYB-S028`, `PYB-S029`, `PYB-S030`, `PYB-S031`, `PYB-S044`, `PYB-S045`, `PYB-S066`, `PYB-S081`, `PYB-S083`, `PYB-S084`, `PYB-S092` |

### Documented false-positive patterns

This is separate from the case comparison. The case CSVs record credited matches, not rejected alerts; the summary JSONs give false-positive totals, not a rule-level list of those alerts. Where the analyses do not publish a full ranking, the table shows only documented counts. Rule names and finding categories are used as reported; exact rule/CWE pair counts are not available in these reports.

| Run | Patterns and counts | Ranking completeness |
|---|---|---|
| Engine | `PSA-PY-236` State-changing route without authentication (47), `PSA-FILE-007` Dependency with known vulnerabilities (27), `PSA-PY-183` Inference endpoint without usage controls (27), `PSA-PY-008` File path built from untrusted input (22), `PSA-PY-018` Reflected cross-site scripting (21), `PSA-PY-129` Model endpoint without authentication (21), `PSA-PY-115` Data-changing request handler without an authorization check (19), `PSA-PY-261` Untrusted input in the prompt of a model call (13), `PSA-PY-163` Shared state changed without a lock (11), `PSA-PY-275` Secret compared without a constant-time comparison (10). The analysis also counts 159 false positives marked `needs_agent_review`, which is a status across rules, not a rule/CWE pattern. | Top ten, from the Nimbus score data (`nimbus/engine_score.json`). That data counts 345 false positives where the table above has 343, a two-alert difference between scorer implementations. |
| Triage | `PSA-FILE-007` Dependency with known vulnerabilities (27), `PSA-PY-183` Inference endpoint without usage controls (24), `PSA-PY-008` File path built from untrusted input (22), `PSA-PY-018` Reflected cross-site scripting (21), `PSA-PY-115` Data-changing request handler without an authorization check (19), `PSA-PY-251` State-changing operation reachable from an entry point with no authorization check (9), `PSA-PY-112` Prompt injection (5), `PSA-PY-123` Model request size controlled by the user (5), `PSA-PY-166` MCP tool with high-impact permissions and no scope check (5), `PSA-PY-260` Untrusted input in the instructions of a model call (5). There were also 91 false positives with `psaStatus: false_positive`, a status across rules. | Top ten, from the Nimbus score data (`nimbus/engine_agent_score.json`), which counts 212 false positives where the table above has 210. |
| Semgrep | `non-literal-import` (8), `dynamic-urllib-use-detected` (5), `django-no-csrf-token` (3); `request-data-write`, `ssrf-requests`, `direct-use-of-httpresponse`, `direct-use-of-jinja2`, `raw-html-format`, and `render-template-string` (2 each). | Tenth entry not available in the [Semgrep analysis](semgrep_1.187.0_analysis.md#45-rules). The reported names are rule-ID suffixes. |
| CodeQL | `py/path-injection` (91), `py/reflective-xss` (14), `py/possible-timing-attack-against-hash` (11), `py/full-ssrf` (8), `py/prompt-injection` (5), `py/log-injection` (4), `py/csv-injection` (3), `py/template-injection` (3), `py/jinja2/autoescape-false` (3), `py/possible-timing-attack-sensitive-info` (3). | Full rule ranking reported in the [CodeQL analysis](codeql_2.27.6_analysis.md#4-what-the-local-threat-model-and-the-experimental-queries-added); all other rules had two or fewer. |

## 7. Runs with all threat models

These runs use `--threat-model all` instead of the default `remote`, so command-line arguments, environment variables, standard input, files, database rows, queue messages and response data count as attacker-controlled input as well as HTTP input and model output. They scan the same application with the same checks as the Engine and Triage runs above. Both were run from scratch (every cache off, including the agent's verdict cache, nothing resumed, all 293 files parsed again): the engine-only run on 2026-12-13 (no agent, no cost, 9.9 minutes) and the engine + agent run on 2026-12-14 (70.5 minutes, $23.78). Files are in `nimbus/engine_all` and `nimbus/engine_agent_all`.

All columns below are scored with the same scorer, the project's own reimplementation of the benchmark-v1.3 rubric (`scorers/bench_score.py`), so they can be compared with each other. The figures can differ slightly from the owner's scorer used in sections 5 and 6 (for example 345 false positives here against 343 above). The `remote` columns are the Engine and Triage runs of sections 5 and 6, scored with this scorer.

| Metric | Engine, `remote` | Triage, `remote` | Engine, `all` | Triage, `all` |
| --- | --- | --- | --- | --- |
| Benchmark score / 100 | 63.6 | 65.6 | 67.2 | **68.8** |
| Grade | **C** | **C** | **C** | **C** |
| Detected / 287 | 183 | 184 | 197 | **198** |
| Recall | 63.8% | 64.1% | 68.6% | **69.0%** |
| Precision | 34.7% | **46.5%** | 32.3% | 41.3% |
| F1 | 44.9% | **53.9%** | 44.0% | 51.7% |
| Must-find recall | 64.0% | 64.0% | **71.3%** | **71.3%** |
| Severity-weighted recall | 64.5% | 64.8% | 69.8% | **70.0%** |
| Frequency-weighted recall | 65.2% | 65.6% | 69.5% | **69.9%** |
| T3 + T4 recall | 65.6% | 66.7% | 68.8% | **69.9%** |
| Exact CWE accuracy | **99.5%** | **99.5%** | 97.5% | 97.5% |
| Youden | 44.8% | 54.1% | 46.6% | **55.0%** |
| False positives | 345 | **212** | 412 | 281 |
| Traps flagged / 100 | 19 / 100 | **10 / 100** | 22 / 100 | 14 / 100 |

The 14 extra cases of the engine with all threat models are in five categories: G1 path traversal and file handling (14 to 21 of 25), G9 OS command injection (8 to 11 of 13), G6 code injection (9 to 11 of 14), G11 injection (6 to 7 of 11) and A3 file access through AI tools (5 to 6 of 6). The other 26 categories have the same counts in both runs. Plain Python gains 9 cases (16 to 25 of 51). The largest false-positive rule is `PSA-PY-008`, file path built from untrusted input, which rises from 22 to 79 false positives.

The agent with all threat models reviewed 642 alerts (354 confirmed, 285 judged false positives, 3 left for manual review) and dismissed 131, so findings fell from 642 to 512. Its one extra case is in G3 resource exhaustion (11 to 12 of 17). It removed 131 false positives (412 to 281) and 8 flagged traps (22 to 14), but none of the 79 false positives of `PSA-PY-008`. Sonnet reviewed 501 alerts and Opus 141 (22%).
