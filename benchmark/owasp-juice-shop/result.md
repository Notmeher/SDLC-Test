# OWASP Juice Shop: engine and engine + agent results

Benchmark: `juice-shop-master` (Node.js, Express and Angular, 787 source files). Juice Shop is a deliberately vulnerable training app with 118 hacking challenges. It has **no official SAST score and no vulnerable-versus-safe pairs**, so a true-positive rate, false-positive rate or precision cannot be computed. The only code-level ground truth in the repository is the 27 coding challenges, whose vulnerable lines are marked in the source with `vuln-code-snippet` comments.

Engine only (no agent), default settings: vulnerability checks, medium precision and above, `remote` threat model. 195 JavaScript checks, 239 Python checks and 36 workflow checks, over 787 files. About 20 minutes in total, no step skipped or stopped. 454 alerts in the report, 634 findings from the JavaScript checks.

## Result

| Measure | Found | Of | Share |
|---|---:|---:|---:|
| **Vulnerable line found** (an alert about the marked flaw within 3 lines of a marked vulnerable line) | **19** | 27 | **70%** |
| **Vulnerable snippet found** (an alert about the marked flaw anywhere in the marked snippet) | **21** | 27 | **78%** |

How it is counted: a challenge is found when the engine raised an alert about the marked flaw, at the marked line (within 3 lines) or anywhere in the marked code snippet. I decided "about the marked flaw" by reading each alert, so an alert for a different flaw that happens to sit in the same block does not count. An automatic scorer that matches alerts by CWE family (my own mapping of each challenge category to CWEs) gives 18 and 21; the one-hit difference is `chatbotPromptInjection`, whose alert is CWE-20 and falls outside my mapping.

## Per category

| Juice Shop category | Challenges | Line | Snippet |
|---|---:|---:|---:|
| Injection (SQL, NoSQL, chatbot) | 8 | 7 | 8 |
| XSS | 3 | 3 | 3 |
| Broken Access Control | 5 | 2 | 2 |
| Observability Failures (logs, metrics) | 2 | 2 | 2 |
| Broken Authentication | 2 | 2 | 2 |
| Unvalidated Redirects | 2 | 1 | 1 |
| Sensitive Data Exposure | 1 | 1 | 1 |
| Broken Anti Automation | 1 | 1 | 1 |
| Improper Input Validation | 1 | 0 | 1 |
| Security through Obscurity | 1 | 0 | 0 |
| Miscellaneous | 1 | 0 | 0 |
| **Total** | **27** | **19** | **21** |

## Per challenge

| Challenge | Category | Line | Snippet | Checks that fired |
|---|---|:-:|:-:|---|
| accessLogDisclosureChallenge | Observability Failures | yes | yes | PSA-JS-270 |
| adminSectionChallenge | Broken Access Control | no | no | |
| changeProductChallenge | Broken Access Control | no | no | |
| chatbotGreedyInjectionChallenge | Injection | no | yes | PSA-JS-274 |
| chatbotPromptInjectionChallenge | Injection | yes | yes | PSA-JS-274 |
| dbSchemaChallenge | Injection | yes | yes | PSA-JS-035, 052 |
| directoryListingChallenge | Sensitive Data Exposure | yes | yes | PSA-JS-270 |
| exposedMetricsChallenge | Observability Failures | yes | yes | PSA-JS-208 |
| forgedReviewChallenge | Broken Access Control | yes | yes | PSA-JS-195 |
| localXssChallenge | XSS | yes | yes | PSA-JS-033, 051 |
| loginAdminChallenge | Injection | yes | yes | PSA-JS-035, 052 |
| loginBenderChallenge | Injection | yes | yes | PSA-JS-035, 052 |
| loginJimChallenge | Injection | yes | yes | PSA-JS-035, 052 |
| noSqlReviewsChallenge | Injection | yes | yes | PSA-JS-035, 052, 186 |
| passkeyCredentialOverwriteChallenge | Broken Access Control | yes | yes | PSA-JS-275 |
| passkeySignatureChallenge | Broken Authentication | yes | yes | PSA-JS-273 |
| redirectChallenge | Unvalidated Redirects | yes | yes | PSA-JS-214 |
| redirectCryptoCurrencyChallenge | Unvalidated Redirects | no | no | |
| registerAdminChallenge | Improper Input Validation | no | yes | PSA-JS-277 |
| resetPasswordMortyChallenge | Broken Anti Automation | yes | yes | PSA-JS-271 |
| restfulXssChallenge | XSS | yes | yes | PSA-JS-272 |
| scoreBoardChallenge | Miscellaneous | no | no | |
| tokenSaleChallenge | Security through Obscurity | no | no | |
| unionSqlInjectionChallenge | Injection | yes | yes | PSA-JS-035, 052 |
| weakPasswordChallenge | Broken Authentication | yes | yes | PSA-JS-212, 213 |
| web3SandboxChallenge | Broken Access Control | no | no | |
| xssBonusChallenge | XSS | yes | yes | PSA-JS-033, 051 |

Where the alert is, for the less obvious ones:
- `accessLogDisclosure` and `directoryListing`: `server.ts:304` and `server.ts:292`, the directory-listing middleware.
- `resetPasswordMorty`: `server.ts:376`, the rate limiter keyed on the client-sent `X-Forwarded-For` header.
- `restfulXss`: `search-result.component.ts:113`, `bypassSecurityTrustHtml` on API data.
- `passkeySignature`: `routes/passkey.ts:222`, the session issued although the verification result is not checked.
- `passkeyCredentialOverwrite`: `routes/passkey.ts:142`, a stored passkey overwritten with no ownership check.
- `chatbotPromptInjection`: `routes/chat.ts:185`, a model-chosen argument passed to the coupon function unvalidated. For `chatbotGreedyInjection` this alert is in the snippet, 5 lines from the marked line.
- `registerAdmin`: `server.ts:538`, the generated user resource whose `role` is not excluded. The marked hook line is 10 lines further down, so this counts at snippet level only.

## Not found (6 of 27)

| Challenge | Why |
|---|---|
| adminSection, scoreBoard, web3Sandbox | Angular routes protected only by a browser-side guard, or by none. The check for privileged client routes without a guard stays silent: `administration` has a guard, and `score-board` and `web3-sandbox` are not on its privileged-name list. |
| tokenSale | An obfuscated route matcher (security through obscurity). Not a pattern a rule can describe. |
| changeProduct | The flaw is a commented-out line: the PUT route of a REST resource generated by a library (finale-rest) has no auth middleware, so there is no code to point at. The check for unguarded generated routes stays silent because two auth-sounding middleware calls make it treat every write route as guarded. |
| redirectCryptoCurrency | The flaw is data: attacker-friendly external URLs in a redirect allowlist. The weak `includes` check in the same block is found, but that is the other redirect challenge. |

## Engine + agent run

The same scan with the Claude triage agent on (`--triage`): the engine runs first, then the agent reviews every vulnerability alert. 454 alerts went to the agent (355 more, in test files and similar, were not sent). It used Sonnet for 412 alerts and Opus for 42 (4 were escalated from Sonnet to Opus). The whole run took about 52 minutes (about 20 for the engine, about 32 for the agent) and cost **$9.21**, about $0.02 per alert.

| Measure | Engine only | Engine + agent |
|---|---:|---:|
| Vulnerable line found | 19 of 27 (70%) | 19 of 27 (70%) |
| Vulnerable snippet found | 21 of 27 (78%) | 21 of 27 (78%) |
| Alerts in the SARIF | 454 | 416 |

- **Verdicts:** 180 alerts were confirmed as true positives, 272 were called false positives and 2 were left as needs review.
- **Dismissed:** 38 alerts were removed from the SARIF. The agent dismisses a medium or low severity alert only when both Sonnet and Opus call it a confident false positive; high severity alerts are always kept.
- **Marked flaws:** every alert on a marked flaw was kept, and every one was confirmed as a true positive by the agent. None of the 19 found challenges was dismissed.
- **What it cannot show:** because Juice Shop has no safe code, this run cannot say whether the agent improves precision. The 272 false-positive verdicts were not checked by hand.

## Reading this result

- **No false-positive measure.** Juice Shop has no safe look-alike code, so this says how many of the marked weaknesses were found, not how many other alerts are wrong. The scan raised 454 alerts in all, of which only the 27 marked locations are labelled.
- **Coverage of the benchmark:** only 27 of the 118 challenges have marked code. The rest (business logic, file uploads, JWT and runtime behaviour) are not labelled in the source, so they are not scored here.
- **Not an independent estimate.** The engine's JavaScript checks were developed using this repository's misses as a guide. They are generic (library APIs and code shapes, nothing specific to Juice Shop), but this figure is higher than it would be on code the checks were never tuned on.
- **My scoring.** The CWE families per category are my own mapping, and a "line" hit allows 3 lines either side. I read the first ten or so alerts of the checks that fired on marked lines and found them genuine; I did not review all 454.

## Files

- `engine\juiceshop-engine.sarif`: the engine's findings
- `engine\juice-shop-master_*.json` and `.md`: the engine's full report
- `engine\console.txt`: the run log
- `engine_score.json`: the per-challenge scoring data
- `engine_agent\juiceshop-engine-agent.sarif`: the findings after the agent's review (dismissed alerts removed)
- `engine_agent\juice-shop-master_*.json` and `.md`: the full report with every verdict and the agent's reasoning
- `engine_agent\console.txt` and `console.err.txt`: the run log (agent verdicts and progress)
- `engine_agent_score.json`: the per-challenge scoring data for the agent run (the automatic scorer, strict CWE families: 18 of 27 at the line and 21 of 27 at the snippet, the same as for the engine-only run)
