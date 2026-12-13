# Security report — juice-shop-master

_Generated 2026-12-10T14:19:23+06:00 by PR Security Agent 0.1.0._

## Project

| Field | Value |
|---|---|
| **Name** | juice-shop-master |
| **Path** | `C:\Program Files\Project\PR-Security-Agent\sandbox\juice-shop-master` |
| **Scanned** | 2026-12-10T08:01:46Z → 2026-12-10T08:19:23Z (query engine 1055.9 s, agent 0 s) |
| **Checks run** | 485 (precision: medium, threat model: remote) |
| **Files scanned** | 787 |

## Summary

**1. Query engine:** 809 vulnerabilities (22 critical, 548 high, 237 medium, 2 low), 0 security informational, 0 code quality.

**2. Agent cross-check:** not run — the findings below are unverified query engine results (run the scan with `--triage`).

#### By vulnerability type

| Vulnerability type | Severity | Alerts | Checks |
|---|---|---:|---|
| **SQL injection** | critical | 14 | PSA-JS-035, PSA-JS-052 |
| **Code injection** | critical | 13 | PSA-JS-036, PSA-JS-053, PSA-GHA-012 |
| **Server-side request forgery (SSRF)** | critical | 4 | PSA-JS-146, PSA-JS-147 |
| **Hard-coded credentials** | high | 366 | PSA-FILE-001, PSA-JS-084 |
| **Vulnerable dependencies** | high | 55 | PSA-FILE-007 |
| **Broken access control** | high | 35 | PSA-JS-194, PSA-JS-195, PSA-JS-275 |
| **Incomplete sanitization** | high | 18 | PSA-JS-214, PSA-JS-004, PSA-JS-008, PSA-JS-015, PSA-JS-168 |
| **Weak cryptography** | high | 16 | PSA-JS-096, PSA-JS-098, PSA-JS-212, PSA-JS-213 |
| **Weak JWT handling** | high | 14 | PSA-JS-207, PSA-JS-224, PSA-JS-226, PSA-JS-227 |
| **Container and infrastructure configuration** | high | 13 | PSA-FILE-006, PSA-FILE-003, PSA-FILE-002 |
| **Missing JWT verification** | high | 10 | PSA-JS-103, PSA-JS-104 |
| **Path traversal** | high | 8 | PSA-JS-017 |
| **Cross-site scripting (XSS)** | high | 6 | PSA-JS-033, PSA-JS-051 |
| **Prototype pollution** | high | 6 | PSA-JS-044, PSA-JS-056 |
| **NoSQL injection** | high | 5 | PSA-JS-186 |
| **Broken authentication** | high | 3 | PSA-JS-090 |
| **Mass assignment** | high | 3 | PSA-JS-277, PSA-JS-080 |
| **LLM agent security** | high | 2 | PSA-JS-274, PSA-JS-250 |
| **Authentication** | high | 1 | PSA-JS-273 |
| **Cross-site request forgery** | high | 1 | PSA-JS-102 |
| **Hard-coded secret** | high | 1 | PSA-JS-211 |
| **Improper access control** | high | 1 | PSA-GHA-020 |
| **Insecure randomness** | high | 1 | PSA-JS-099 |
| **Missing authentication** | high | 1 | PSA-JS-196 |
| **Denial of service** | medium | 155 | PSA-JS-232 |
| **Cross-site scripting** | medium | 10 | PSA-JS-272 |
| **Information exposure** | medium | 10 | PSA-JS-072 |
| **Resource exhaustion** | medium | 7 | PSA-JS-089 |
| **Unpinned action** | medium | 7 | PSA-GHA-031 |
| **Security misconfiguration** | medium | 6 | PSA-JS-077 |
| **Information disclosure** | medium | 5 | PSA-JS-270 |
| **Debug functionality enabled** | medium | 4 | PSA-JS-208 |
| **Denial of service (ReDoS)** | medium | 1 | PSA-JS-134 |
| **Denial of service (zip bomb)** | medium | 1 | PSA-JS-092 |
| **Improper authentication** | medium | 1 | PSA-JS-271 |
| **Log injection** | medium | 1 | PSA-JS-059 |
| **Open redirect** | medium | 1 | PSA-JS-159 |
| **Path handling** | medium | 1 | PSA-JS-231 |
| **Sensitive data exposure** | medium | 1 | PSA-JS-074 |
| **Unrestricted file upload** | medium | 1 | PSA-JS-191 |

#### By check

| Vulnerability type | Check | Title | Severity | Alerts |
|---|---|---|---|---:|
| SQL injection | PSA-JS-035 | Database query built from user-controlled sources | critical | 7 |
| Code injection | PSA-JS-036 | Code injection | critical | 3 |
| SQL injection | PSA-JS-052 | Database query built from user-controlled sources (heuristic) | critical | 7 |
| Code injection | PSA-JS-053 | Code injection (with heuristic sources) | critical | 3 |
| Server-side request forgery (SSRF) | PSA-JS-146 | Server-side request forgery | critical | 2 |
| Hard-coded credentials | PSA-FILE-001 | Secret committed in a file | high | 147 |
| Container and infrastructure configuration | PSA-FILE-006 | Infrastructure exposed or unencrypted | high | 10 |
| Vulnerable dependencies | PSA-FILE-007 | Dependency with known vulnerabilities | high | 55 |
| Improper access control | PSA-GHA-020 | Authorization check that can be bypassed or is missing | high | 1 |
| Path traversal | PSA-JS-017 | Uncontrolled data used in path expression | high | 8 |
| Cross-site scripting (XSS) | PSA-JS-033 | Client-side cross-site scripting | high | 3 |
| Prototype pollution | PSA-JS-044 | Prototype-polluting assignment | high | 3 |
| Cross-site scripting (XSS) | PSA-JS-051 | Client-side cross-site scripting (with heuristic sources) | high | 3 |
| Prototype pollution | PSA-JS-056 | Prototype-polluting assignment (heuristic) | high | 3 |
| Hard-coded credentials | PSA-JS-084 | Hard-coded credentials | high | 219 |
| Broken authentication | PSA-JS-090 | User-controlled bypass of security check | high | 3 |
| Weak cryptography | PSA-JS-096 | Use of a broken or weak cryptographic algorithm | high | 1 |
| Weak cryptography | PSA-JS-098 | Use of password hash with insufficient computational effort | high | 1 |
| Insecure randomness | PSA-JS-099 | Insecure randomness | high | 1 |
| Cross-site request forgery | PSA-JS-102 | Missing CSRF middleware | high | 1 |
| Missing JWT verification | PSA-JS-103 | JWT missing secret or public key verification (decoded request data) | high | 5 |
| Missing JWT verification | PSA-JS-104 | JWT missing secret or public key verification (decoded local token) | high | 5 |
| NoSQL injection | PSA-JS-186 | NoSQL injection | high | 5 |
| Broken access control | PSA-JS-194 | Admin route with no role or permission check | high | 2 |
| Broken access control | PSA-JS-195 | Insecure direct object reference (missing owner check) | high | 27 |
| Missing authentication | PSA-JS-196 | WebSocket / Socket.IO server without authentication | high | 1 |
| Weak JWT handling | PSA-JS-207 | JSON Web Token with no signature, weak secret or lax verification | high | 6 |
| Hard-coded secret | PSA-JS-211 | Secret in the source code recognised by its format | high | 1 |
| Weak cryptography | PSA-JS-212 | Password passed to a wrapper around a weak hash or cipher | high | 7 |
| Weak cryptography | PSA-JS-213 | Sensitive data passed to a wrapper around a weak algorithm | high | 7 |
| Incomplete sanitization | PSA-JS-214 | Flawed URL allowlist check | high | 7 |
| Weak JWT handling | PSA-JS-224 | JSON Web Token algorithm confusion | high | 4 |
| Weak JWT handling | PSA-JS-226 | JSON Web Token weak, short or default secret | high | 3 |
| Authentication | PSA-JS-273 | Verification result does not gate the privileged action | high | 1 |
| LLM agent security | PSA-JS-274 | Language-model tool argument reaches a business action without validation | high | 1 |
| Broken access control | PSA-JS-275 | Record found by a client-supplied key is overwritten without an ownership check | high | 6 |
| Mass assignment | PSA-JS-277 | Mass assignment through a generated REST resource | high | 1 |
| Container and infrastructure configuration | PSA-FILE-003 | Container runs as root | medium | 1 |
| Code injection | PSA-GHA-012 | Code injection | medium | 7 |
| Unpinned action | PSA-GHA-031 | Action not pinned to a commit SHA | medium | 7 |
| Incomplete sanitization | PSA-JS-004 | Incomplete URL substring sanitization | medium | 2 |
| Incomplete sanitization | PSA-JS-008 | Overly permissive regular expression range | medium | 3 |
| Incomplete sanitization | PSA-JS-015 | Incomplete string escaping or encoding | medium | 2 |
| Log injection | PSA-JS-059 | Log injection | medium | 1 |
| Information exposure | PSA-JS-072 | Information exposure through a stack trace | medium | 10 |
| Sensitive data exposure | PSA-JS-074 | Clear-text logging of sensitive information | medium | 1 |
| Security misconfiguration | PSA-JS-077 | Missing X-Frame-Options HTTP header | medium | 6 |
| Mass assignment | PSA-JS-080 | Remote property injection | medium | 2 |
| Resource exhaustion | PSA-JS-089 | Missing rate limiting | medium | 7 |
| Denial of service (zip bomb) | PSA-JS-092 | User-controlled file decompression | medium | 1 |
| Denial of service (ReDoS) | PSA-JS-134 | Polynomial regular expression used on uncontrolled data | medium | 1 |
| Server-side request forgery (SSRF) | PSA-JS-147 | Uncontrolled data used in network request | medium | 2 |
| Open redirect | PSA-JS-159 | Server-side URL redirect | medium | 1 |
| Incomplete sanitization | PSA-JS-168 | Type confusion through parameter tampering | medium | 4 |
| Unrestricted file upload | PSA-JS-191 | File upload without a type filter or size limit | medium | 1 |
| Debug functionality enabled | PSA-JS-208 | Debug endpoint or verbose error handler exposed | medium | 4 |
| Weak JWT handling | PSA-JS-227 | JSON Web Token that never expires, lives too long or ignores expiry | medium | 1 |
| Path handling | PSA-JS-231 | Symbolic link attack on a checked path | medium | 1 |
| Denial of service | PSA-JS-232 | Unhandled promise rejection | medium | 155 |
| LLM agent security | PSA-JS-250 | Unbounded AI consumption | medium | 1 |
| Information disclosure | PSA-JS-270 | Directory listing exposed | medium | 5 |
| Improper authentication | PSA-JS-271 | Rate limiter keyed on a client-controlled header | medium | 1 |
| Cross-site scripting | PSA-JS-272 | Angular DomSanitizer bypass on a value that is not a constant | medium | 10 |
| Container and infrastructure configuration | PSA-FILE-002 | Container base image not pinned | low | 2 |

**Agent router:** engine — engine-only analysis requested.

## Vulnerabilities (unverified) (809)

Query engine results, not reviewed by the agent.

### 1. 🟥 CRITICAL — SQL injection
**`routes/likeProductReviews.ts:25`** — Database query built from user-controlled sources

| Field | Value |
|---|---|
| **Vulnerability type** | **SQL injection** |
| **Check** | Database query built from user-controlled sources (PSA-JS-035, CWE-089, CWE-090, CWE-943) |
| **Severity / precision** | critical / high |
| **Location** | `routes/likeProductReviews.ts` line 25 |
| **Finding** | This query depends on untrusted input from req.body.id. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.id` — `routes/likeProductReviews.ts:18`

**Code at the finding**
```text
     22 |     }
     23 | 
     24 |     try {
>    25 |       const review = await db.reviewsCollection.findOne({ _id: id })
     26 |       if (!review) {
     27 |         return res.status(404).json({ error: 'Not found' })
     28 |       }
```

---

### 2. 🟥 CRITICAL — SQL injection
**`routes/likeProductReviews.ts:36`** — Database query built from user-controlled sources

| Field | Value |
|---|---|
| **Vulnerability type** | **SQL injection** |
| **Check** | Database query built from user-controlled sources (PSA-JS-035, CWE-089, CWE-090, CWE-943) |
| **Severity / precision** | critical / high |
| **Location** | `routes/likeProductReviews.ts` line 36 |
| **Finding** | This query depends on untrusted input from req.body.id. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.id` — `routes/likeProductReviews.ts:18`

**Code at the finding**
```text
     33 |       }
     34 | 
     35 |       await db.reviewsCollection.update(
>    36 |         { _id: id },
     37 |         { $inc: { likesCount: 1 } }
     38 |       )
     39 | 
```

---

### 3. 🟥 CRITICAL — SQL injection
**`routes/likeProductReviews.ts:43`** — Database query built from user-controlled sources

| Field | Value |
|---|---|
| **Vulnerability type** | **SQL injection** |
| **Check** | Database query built from user-controlled sources (PSA-JS-035, CWE-089, CWE-090, CWE-943) |
| **Severity / precision** | critical / high |
| **Location** | `routes/likeProductReviews.ts` line 43 |
| **Finding** | This query depends on untrusted input from req.body.id. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.id` — `routes/likeProductReviews.ts:18`

**Code at the finding**
```text
     40 |       // Artificial wait for timing attack challenge
     41 |       await sleep(150)
     42 |       try {
>    43 |         const updatedReview: Review = await db.reviewsCollection.findOne({ _id: id })
     44 |         const updatedLikedBy = updatedReview.likedBy
     45 |         updatedLikedBy.push(user.data.email)
     46 | 
```

---

### 4. 🟥 CRITICAL — SQL injection
**`routes/likeProductReviews.ts:51`** — Database query built from user-controlled sources

| Field | Value |
|---|---|
| **Vulnerability type** | **SQL injection** |
| **Check** | Database query built from user-controlled sources (PSA-JS-035, CWE-089, CWE-090, CWE-943) |
| **Severity / precision** | critical / high |
| **Location** | `routes/likeProductReviews.ts` line 51 |
| **Finding** | This query depends on untrusted input from req.body.id. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.id` — `routes/likeProductReviews.ts:18`

**Code at the finding**
```text
     48 |         challengeUtils.solveIf(challenges.timingAttackChallenge, () => count > 2)
     49 | 
     50 |         const result = await db.reviewsCollection.update(
>    51 |           { _id: id },
     52 |           { $set: { likedBy: updatedLikedBy } }
     53 |         )
     54 |         res.json(result)
```

---

### 5. 🟥 CRITICAL — SQL injection
**`routes/login.ts:34`** — Database query built from user-controlled sources

| Field | Value |
|---|---|
| **Vulnerability type** | **SQL injection** |
| **Check** | Database query built from user-controlled sources (PSA-JS-035, CWE-089, CWE-090, CWE-943) |
| **Severity / precision** | critical / high |
| **Location** | `routes/login.ts` line 34 |
| **Finding** | This query depends on untrusted input from req.body.email. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.email` — `routes/login.ts:34`

**Code at the finding**
```text
     31 | 
     32 |   return (req: Request, res: Response, next: NextFunction) => {
     33 |     verifyPreLoginChallenges(req) // vuln-code-snippet hide-line
>    34 |     models.sequelize.query(`SELECT * FROM Users WHERE email = '${req.body.email || ''}' AND password = '${security.hash(req.body.password || '')}' AND deletedAt IS NULL`, { model: UserModel, plain: true }) // vuln-code-snippet vuln-line loginAdminChallenge loginBenderChallenge loginJimChallenge
     35 |       .then((authenticatedUser) => { // vuln-code-snippet neutral-line loginAdminChallenge loginBenderChallenge loginJimChallenge
     36 |         const user = utils.queryResultToJson(authenticatedUser)
     37 |         if (user.data?.id && user.data.totpSecret !== '') {
```

---

### 6. 🟥 CRITICAL — SQL injection
**`routes/search.ts:23`** — Database query built from user-controlled sources

| Field | Value |
|---|---|
| **Vulnerability type** | **SQL injection** |
| **Check** | Database query built from user-controlled sources (PSA-JS-035, CWE-089, CWE-090, CWE-943) |
| **Severity / precision** | critical / high |
| **Location** | `routes/search.ts` line 23 |
| **Finding** | This query depends on untrusted input from req.query.q. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.query.q` — `routes/search.ts:21`

**Code at the finding**
```text
     20 |   return (req: Request, res: Response, next: NextFunction) => {
     21 |     let criteria: any = req.query.q === 'undefined' ? '' : req.query.q ?? ''
     22 |     criteria = (criteria.length <= 200) ? criteria : criteria.substring(0, 200)
>    23 |     models.sequelize.query(`SELECT * FROM Products WHERE ((name LIKE '%${criteria}%' OR description LIKE '%${criteria}%') AND deletedAt IS NULL) ORDER BY name`) // vuln-code-snippet vuln-line unionSqlInjectionChallenge dbSchemaChallenge
     24 |       .then(([products]: any) => {
     25 |         const dataString = JSON.stringify(products)
     26 |         if (challengeUtils.notSolved(challenges.unionSqlInjectionChallenge)) { // vuln-code-snippet hide-start
```

---

### 7. 🟥 CRITICAL — SQL injection
**`routes/updateProductReviews.ts:18`** — Database query built from user-controlled sources

| Field | Value |
|---|---|
| **Vulnerability type** | **SQL injection** |
| **Check** | Database query built from user-controlled sources (PSA-JS-035, CWE-089, CWE-090, CWE-943) |
| **Severity / precision** | critical / high |
| **Location** | `routes/updateProductReviews.ts` line 18 |
| **Finding** | This query depends on untrusted input from req.body.id. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.id` — `routes/updateProductReviews.ts:18`

**Code at the finding**
```text
     15 |   return (req: Request, res: Response, next: NextFunction) => {
     16 |     const user = security.authenticatedUsers.from(req) // vuln-code-snippet vuln-line forgedReviewChallenge
     17 |     db.reviewsCollection.update( // vuln-code-snippet neutral-line forgedReviewChallenge
>    18 |       { _id: req.body.id }, // vuln-code-snippet vuln-line noSqlReviewsChallenge forgedReviewChallenge
     19 |       { $set: { message: req.body.message } },
     20 |       { multi: true } // vuln-code-snippet vuln-line noSqlReviewsChallenge
     21 |     ).then(
```

---

### 8. 🟥 CRITICAL — Code injection
**`routes/chat.ts:150`** — Code injection

| Field | Value |
|---|---|
| **Vulnerability type** | **Code injection** |
| **Check** | Code injection (PSA-JS-036, CWE-079, CWE-094, CWE-095, CWE-116) |
| **Severity / precision** | critical / high |
| **Location** | `routes/chat.ts` line 150 |
| **Finding** | This code depends on untrusted input from parameter '<param0>'. [AI-07/AI-08] The value is a tool argument chosen by a language model: validate and authorize it in the tool, not in the prompt. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `parameter '<param0>'` — `routes/chat.ts:148`

**Code at the finding**
```text
    147 |         }),
    148 |         execute: async ({ id }) => {
    149 |           const productId = Number(id)
>   150 |           return await db.reviewsCollection.find({ $where: 'this.product == ' + productId }) as Review[]
    151 |         }
    152 |       }),
    153 | 
```

---

### 9. 🟥 CRITICAL — Code injection
**`routes/showProductReviews.ts:36`** — Code injection

| Field | Value |
|---|---|
| **Vulnerability type** | **Code injection** |
| **Check** | Code injection (PSA-JS-036, CWE-079, CWE-094, CWE-095, CWE-116) |
| **Severity / precision** | critical / high |
| **Location** | `routes/showProductReviews.ts` line 36 |
| **Finding** | This code depends on untrusted input from req.params.id. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.params.id` — `routes/showProductReviews.ts:31`
- `req.params.id` — `routes/showProductReviews.ts:31`

**Code at the finding**
```text
     33 |     // Measure how long the query takes, to check if there was a nosql dos attack
     34 |     const t0 = new Date().getTime()
     35 | 
>    36 |     db.reviewsCollection.find({ $where: 'this.product == ' + id }).then((reviews: Review[]) => {
     37 |       const t1 = new Date().getTime()
     38 |       challengeUtils.solveIf(challenges.noSqlCommandChallenge, () => { return (t1 - t0) > 2000 })
     39 |       const user = security.authenticatedUsers.from(req)
```

---

### 10. 🟥 CRITICAL — Code injection
**`routes/trackOrder.ts:18`** — Code injection

| Field | Value |
|---|---|
| **Vulnerability type** | **Code injection** |
| **Check** | Code injection (PSA-JS-036, CWE-079, CWE-094, CWE-095, CWE-116) |
| **Severity / precision** | critical / high |
| **Location** | `routes/trackOrder.ts` line 18 |
| **Finding** | This code depends on untrusted input from req.params.id. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.params.id` — `routes/trackOrder.ts:15`
- `req.params.id` — `routes/trackOrder.ts:15`

**Code at the finding**
```text
     15 |     const id = !utils.isChallengeEnabled(challenges.reflectedXssChallenge) ? String(req.params.id).replace(/[^\w-]+/g, '') : utils.trunc(req.params.id, 60)
     16 | 
     17 |     challengeUtils.solveIf(challenges.reflectedXssChallenge, () => { return id.includes('<iframe src="javascript:alert(`xss`)">') })
>    18 |     db.ordersCollection.find({ $where: `this.orderId === '${id}'` }).then((order: any) => {
     19 |       const result = utils.queryResultToJson(order)
     20 |       challengeUtils.solveIf(challenges.noSqlOrdersChallenge, () => { return result.data.length > 1 })
     21 |       if (result.data[0] === undefined) {
```

---

### 11. 🟥 CRITICAL — SQL injection
**`routes/likeProductReviews.ts:25`** — Database query built from user-controlled sources (heuristic)

| Field | Value |
|---|---|
| **Vulnerability type** | **SQL injection** |
| **Check** | Database query built from user-controlled sources (heuristic) (PSA-JS-052, CWE-089, CWE-090, CWE-943) |
| **Severity / precision** | critical / medium |
| **Location** | `routes/likeProductReviews.ts` line 25 |
| **Finding** | This query depends on req.body.id, which may come from outside. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.id` — `routes/likeProductReviews.ts:18`

**Code at the finding**
```text
     22 |     }
     23 | 
     24 |     try {
>    25 |       const review = await db.reviewsCollection.findOne({ _id: id })
     26 |       if (!review) {
     27 |         return res.status(404).json({ error: 'Not found' })
     28 |       }
```

---

### 12. 🟥 CRITICAL — SQL injection
**`routes/likeProductReviews.ts:36`** — Database query built from user-controlled sources (heuristic)

| Field | Value |
|---|---|
| **Vulnerability type** | **SQL injection** |
| **Check** | Database query built from user-controlled sources (heuristic) (PSA-JS-052, CWE-089, CWE-090, CWE-943) |
| **Severity / precision** | critical / medium |
| **Location** | `routes/likeProductReviews.ts` line 36 |
| **Finding** | This query depends on req.body.id, which may come from outside. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.id` — `routes/likeProductReviews.ts:18`

**Code at the finding**
```text
     33 |       }
     34 | 
     35 |       await db.reviewsCollection.update(
>    36 |         { _id: id },
     37 |         { $inc: { likesCount: 1 } }
     38 |       )
     39 | 
```

---

### 13. 🟥 CRITICAL — SQL injection
**`routes/likeProductReviews.ts:43`** — Database query built from user-controlled sources (heuristic)

| Field | Value |
|---|---|
| **Vulnerability type** | **SQL injection** |
| **Check** | Database query built from user-controlled sources (heuristic) (PSA-JS-052, CWE-089, CWE-090, CWE-943) |
| **Severity / precision** | critical / medium |
| **Location** | `routes/likeProductReviews.ts` line 43 |
| **Finding** | This query depends on req.body.id, which may come from outside. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.id` — `routes/likeProductReviews.ts:18`

**Code at the finding**
```text
     40 |       // Artificial wait for timing attack challenge
     41 |       await sleep(150)
     42 |       try {
>    43 |         const updatedReview: Review = await db.reviewsCollection.findOne({ _id: id })
     44 |         const updatedLikedBy = updatedReview.likedBy
     45 |         updatedLikedBy.push(user.data.email)
     46 | 
```

---

### 14. 🟥 CRITICAL — SQL injection
**`routes/likeProductReviews.ts:51`** — Database query built from user-controlled sources (heuristic)

| Field | Value |
|---|---|
| **Vulnerability type** | **SQL injection** |
| **Check** | Database query built from user-controlled sources (heuristic) (PSA-JS-052, CWE-089, CWE-090, CWE-943) |
| **Severity / precision** | critical / medium |
| **Location** | `routes/likeProductReviews.ts` line 51 |
| **Finding** | This query depends on req.body.id, which may come from outside. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.id` — `routes/likeProductReviews.ts:18`

**Code at the finding**
```text
     48 |         challengeUtils.solveIf(challenges.timingAttackChallenge, () => count > 2)
     49 | 
     50 |         const result = await db.reviewsCollection.update(
>    51 |           { _id: id },
     52 |           { $set: { likedBy: updatedLikedBy } }
     53 |         )
     54 |         res.json(result)
```

---

### 15. 🟥 CRITICAL — SQL injection
**`routes/login.ts:34`** — Database query built from user-controlled sources (heuristic)

| Field | Value |
|---|---|
| **Vulnerability type** | **SQL injection** |
| **Check** | Database query built from user-controlled sources (heuristic) (PSA-JS-052, CWE-089, CWE-090, CWE-943) |
| **Severity / precision** | critical / medium |
| **Location** | `routes/login.ts` line 34 |
| **Finding** | This query depends on req.body.email, which may come from outside. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.email` — `routes/login.ts:34`

**Code at the finding**
```text
     31 | 
     32 |   return (req: Request, res: Response, next: NextFunction) => {
     33 |     verifyPreLoginChallenges(req) // vuln-code-snippet hide-line
>    34 |     models.sequelize.query(`SELECT * FROM Users WHERE email = '${req.body.email || ''}' AND password = '${security.hash(req.body.password || '')}' AND deletedAt IS NULL`, { model: UserModel, plain: true }) // vuln-code-snippet vuln-line loginAdminChallenge loginBenderChallenge loginJimChallenge
     35 |       .then((authenticatedUser) => { // vuln-code-snippet neutral-line loginAdminChallenge loginBenderChallenge loginJimChallenge
     36 |         const user = utils.queryResultToJson(authenticatedUser)
     37 |         if (user.data?.id && user.data.totpSecret !== '') {
```

---

### 16. 🟥 CRITICAL — SQL injection
**`routes/search.ts:23`** — Database query built from user-controlled sources (heuristic)

| Field | Value |
|---|---|
| **Vulnerability type** | **SQL injection** |
| **Check** | Database query built from user-controlled sources (heuristic) (PSA-JS-052, CWE-089, CWE-090, CWE-943) |
| **Severity / precision** | critical / medium |
| **Location** | `routes/search.ts` line 23 |
| **Finding** | This query depends on req.query.q, which may come from outside. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.query.q` — `routes/search.ts:21`

**Code at the finding**
```text
     20 |   return (req: Request, res: Response, next: NextFunction) => {
     21 |     let criteria: any = req.query.q === 'undefined' ? '' : req.query.q ?? ''
     22 |     criteria = (criteria.length <= 200) ? criteria : criteria.substring(0, 200)
>    23 |     models.sequelize.query(`SELECT * FROM Products WHERE ((name LIKE '%${criteria}%' OR description LIKE '%${criteria}%') AND deletedAt IS NULL) ORDER BY name`) // vuln-code-snippet vuln-line unionSqlInjectionChallenge dbSchemaChallenge
     24 |       .then(([products]: any) => {
     25 |         const dataString = JSON.stringify(products)
     26 |         if (challengeUtils.notSolved(challenges.unionSqlInjectionChallenge)) { // vuln-code-snippet hide-start
```

---

### 17. 🟥 CRITICAL — SQL injection
**`routes/updateProductReviews.ts:18`** — Database query built from user-controlled sources (heuristic)

| Field | Value |
|---|---|
| **Vulnerability type** | **SQL injection** |
| **Check** | Database query built from user-controlled sources (heuristic) (PSA-JS-052, CWE-089, CWE-090, CWE-943) |
| **Severity / precision** | critical / medium |
| **Location** | `routes/updateProductReviews.ts` line 18 |
| **Finding** | This query depends on req.body.id, which may come from outside. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.id` — `routes/updateProductReviews.ts:18`

**Code at the finding**
```text
     15 |   return (req: Request, res: Response, next: NextFunction) => {
     16 |     const user = security.authenticatedUsers.from(req) // vuln-code-snippet vuln-line forgedReviewChallenge
     17 |     db.reviewsCollection.update( // vuln-code-snippet neutral-line forgedReviewChallenge
>    18 |       { _id: req.body.id }, // vuln-code-snippet vuln-line noSqlReviewsChallenge forgedReviewChallenge
     19 |       { $set: { message: req.body.message } },
     20 |       { multi: true } // vuln-code-snippet vuln-line noSqlReviewsChallenge
     21 |     ).then(
```

---

### 18. 🟥 CRITICAL — Code injection
**`routes/chat.ts:150`** — Code injection (with heuristic sources)

| Field | Value |
|---|---|
| **Vulnerability type** | **Code injection** |
| **Check** | Code injection (with heuristic sources) (PSA-JS-053, CWE-079, CWE-094, CWE-095, CWE-116) |
| **Severity / precision** | critical / medium |
| **Location** | `routes/chat.ts` line 150 |
| **Finding** | This code depends on parameter '<param0>', which may come from outside. [AI-07/AI-08] The value is a tool argument chosen by a language model: validate and authorize it in the tool, not in the prompt. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `parameter '<param0>'` — `routes/chat.ts:148`

**Code at the finding**
```text
    147 |         }),
    148 |         execute: async ({ id }) => {
    149 |           const productId = Number(id)
>   150 |           return await db.reviewsCollection.find({ $where: 'this.product == ' + productId }) as Review[]
    151 |         }
    152 |       }),
    153 | 
```

---

### 19. 🟥 CRITICAL — Code injection
**`routes/showProductReviews.ts:36`** — Code injection (with heuristic sources)

| Field | Value |
|---|---|
| **Vulnerability type** | **Code injection** |
| **Check** | Code injection (with heuristic sources) (PSA-JS-053, CWE-079, CWE-094, CWE-095, CWE-116) |
| **Severity / precision** | critical / medium |
| **Location** | `routes/showProductReviews.ts` line 36 |
| **Finding** | This code depends on req.params.id, which may come from outside. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.params.id` — `routes/showProductReviews.ts:31`
- `req.params.id` — `routes/showProductReviews.ts:31`

**Code at the finding**
```text
     33 |     // Measure how long the query takes, to check if there was a nosql dos attack
     34 |     const t0 = new Date().getTime()
     35 | 
>    36 |     db.reviewsCollection.find({ $where: 'this.product == ' + id }).then((reviews: Review[]) => {
     37 |       const t1 = new Date().getTime()
     38 |       challengeUtils.solveIf(challenges.noSqlCommandChallenge, () => { return (t1 - t0) > 2000 })
     39 |       const user = security.authenticatedUsers.from(req)
```

---

### 20. 🟥 CRITICAL — Code injection
**`routes/trackOrder.ts:18`** — Code injection (with heuristic sources)

| Field | Value |
|---|---|
| **Vulnerability type** | **Code injection** |
| **Check** | Code injection (with heuristic sources) (PSA-JS-053, CWE-079, CWE-094, CWE-095, CWE-116) |
| **Severity / precision** | critical / medium |
| **Location** | `routes/trackOrder.ts` line 18 |
| **Finding** | This code depends on req.params.id, which may come from outside. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.params.id` — `routes/trackOrder.ts:15`
- `req.params.id` — `routes/trackOrder.ts:15`

**Code at the finding**
```text
     15 |     const id = !utils.isChallengeEnabled(challenges.reflectedXssChallenge) ? String(req.params.id).replace(/[^\w-]+/g, '') : utils.trunc(req.params.id, 60)
     16 | 
     17 |     challengeUtils.solveIf(challenges.reflectedXssChallenge, () => { return id.includes('<iframe src="javascript:alert(`xss`)">') })
>    18 |     db.ordersCollection.find({ $where: `this.orderId === '${id}'` }).then((order: any) => {
     19 |       const result = utils.queryResultToJson(order)
     20 |       challengeUtils.solveIf(challenges.noSqlOrdersChallenge, () => { return result.data.length > 1 })
     21 |       if (result.data[0] === undefined) {
```

---

### 21. 🟥 CRITICAL — Server-side request forgery (SSRF)
**`lib/utils.ts:118`** — Server-side request forgery

| Field | Value |
|---|---|
| **Vulnerability type** | **Server-side request forgery (SSRF)** |
| **Check** | Server-side request forgery (PSA-JS-146, CWE-918) |
| **Severity / precision** | critical / high |
| **Location** | `lib/utils.ts` line 118 |
| **Finding** | The URL of this request depends on untrusted input from res.headers.location. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `res.headers.location` — `lib/utils.ts:120`
- `res.headers.location` — `lib/utils.ts:123`

**Code at the finding**
```text
    115 | const download = async (url: string, options: DownloadOptions, redirectsLeft = 10): Promise<Buffer> => {
    116 |   return await new Promise((resolve, reject) => {
    117 |     const client = url.startsWith('https:') ? https : http
>   118 |     client.get(url, { agent: options.agent }, (res) => {
    119 |       const status = res.statusCode ?? 0
    120 |       if (status >= 300 && status < 400 && res.headers.location) {
    121 |         res.resume()
```

---

### 22. 🟥 CRITICAL — Server-side request forgery (SSRF)
**`routes/profileImageUrlUpload.ts:24`** — Server-side request forgery

| Field | Value |
|---|---|
| **Vulnerability type** | **Server-side request forgery (SSRF)** |
| **Check** | Server-side request forgery (PSA-JS-146, CWE-918) |
| **Severity / precision** | critical / high |
| **Location** | `routes/profileImageUrlUpload.ts` line 24 |
| **Finding** | The URL of this request depends on untrusted input from req.body.imageUrl. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.imageUrl` — `routes/profileImageUrlUpload.ts:19`
- `req.body` — `server.ts:349`
- `req.body` — `server.ts:353`

**Code at the finding**
```text
     21 |       const loggedInUser = security.authenticatedUsers.get(req.cookies.token)
     22 |       if (loggedInUser) {
     23 |         try {
>    24 |           const response = await fetch(url)
     25 |           if (!response.ok || !response.body) {
     26 |             throw new Error('url returned a non-OK status code or an empty body')
     27 |           }
```

---

### 23. 🟧 HIGH — Hard-coded credentials
**`.github/workflows/issue-compliance.yml:349`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `.github/workflows/issue-compliance.yml` line 349 |
| **Finding** | Secret in the repository: orgAdminToken = proc************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    346 |         with:
    347 |           script: |
    348 |             const author = process.env.AUTHOR;
>   349 |             const orgAdminToken = process.env.ORG_ADMIN_TOKEN;
    350 |             if (orgAdminToken) {
    351 |               try {
    352 |                 const response = await fetch(`https://api.github.com/orgs/juice-shop/blocks/${encodeURIComponent(author)}`, {
```

---

### 24. 🟧 HIGH — Hard-coded credentials
**`.github/workflows/pr-compliance.yml:484`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `.github/workflows/pr-compliance.yml` line 484 |
| **Finding** | Secret in the repository: orgAdminToken = proc************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    481 |         with:
    482 |           script: |
    483 |             const author = process.env.AUTHOR;
>   484 |             const orgAdminToken = process.env.ORG_ADMIN_TOKEN;
    485 |             if (orgAdminToken) {
    486 |               try {
    487 |                 const response = await fetch(`https://api.github.com/orgs/juice-shop/blocks/${encodeURIComponent(author)}`, {
```

---

### 25. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/Services/security-question.service.spec.ts:47`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/app/Services/security-question.service.spec.ts` line 47 |
| **Finding** | Secret in the repository: Connection string with password (http************). Remove it, rotate it, and load it from a secret store or environment variable. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     44 | 
     45 |         let res: any
     46 |         service.findBy('x@y.z').subscribe((data) => (res = data))
>    47 |         const req = httpMock.expectOne('http://localhost:3000/rest/user/security-question?email=x@y.z')
     48 |         req.flush({ question: 'apiResponse' })
     49 | 
     50 |         expect(req.request.method).toBe('GET')
```

---

### 26. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/Services/security-question.service.spec.ts:61`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/app/Services/security-question.service.spec.ts` line 61 |
| **Finding** | Secret in the repository: Connection string with password (http************). Remove it, rotate it, and load it from a secret store or environment variable. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     58 | 
     59 |         let capturedError: any
     60 |         service.findBy('e@x.ample').subscribe({ next: () => { throw new Error('expected error') }, error: (e) => { capturedError = e } })
>    61 |         const req = httpMock.expectOne('http://localhost:3000/rest/user/security-question?email=e@x.ample')
     62 |         req.error(new ErrorEvent('Request failed'), { status: 404, statusText: 'Not Found' })
     63 |         expect(capturedError.status).toBe(404)
     64 |         httpMock.verify()
```

---

### 27. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/app.guard.spec.ts:46`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/app/app.guard.spec.ts` line 46 |
| **Finding** | Secret in the repository: JSON Web Token (eyJh************). Remove it, rotate it, and load it from a secret store or environment variable. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     43 |     it('returns payload from decoding a valid JWT', () => {
     44 |         const guard = TestBed.inject(LoginGuard)
     45 | 
>    46 |         localStorage.setItem('token', 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c')
     47 |         expect(guard.tokenDecode()).toEqual({
     48 |             sub: '1234567890',
     49 |             name: 'John Doe',
```

---

### 28. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/last-login-ip/last-login-ip.component.spec.ts:72`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/app/last-login-ip/last-login-ip.component.spec.ts` line 72 |
| **Finding** | Secret in the repository: JSON Web Token (eyJh************). Remove it, rotate it, and load it from a secret store or environment variable. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     69 |     })
     70 | 
     71 |     it('should set Last-Login IP from JWT as trusted HTML', () => {
>    72 |         localStorage.setItem('token', 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJkYXRhIjp7Imxhc3RMb2dpbklwIjoiMS4yLjMuNCJ9fQ.RAkmdqwNypuOxv3SDjPO4xMKvd1CddKvDFYDBfUt3bg')
     73 |         component.ngOnInit()
     74 |         expect(sanitizer.bypassSecurityTrustHtml).toHaveBeenCalledWith('<small>1.2.3.4</small>')
     75 |     })
```

---

### 29. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/last-login-ip/last-login-ip.component.spec.ts:78`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/app/last-login-ip/last-login-ip.component.spec.ts` line 78 |
| **Finding** | Secret in the repository: JSON Web Token (eyJh************). Remove it, rotate it, and load it from a secret store or environment variable. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     75 |     })
     76 | 
     77 |     it('should not set Last-Login IP if none is present in JWT', () => {
>    78 |         localStorage.setItem('token', 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJkYXRhIjp7fX0.bVBhvll6IaeR3aUdoOeyR8YZe2S2DfhGAxTGfd9enLw')
     79 |         component.ngOnInit()
     80 |         expect(sanitizer.bypassSecurityTrustHtml).not.toHaveBeenCalled()
     81 |     })
```

---

### 30. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/bg_BG.json:169`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/bg_BG.json` line 169 |
| **Finding** | Secret in the repository: TITLE_TOKENSALE = Разп*******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    166 |   "LABEL_REVIEWS": "Отзиви",
    167 |   "LABEL_ADD_REVIEW_FOR_PRODUCT": "Добавяне на отзив за този продукт",
    168 |   "LABEL_NO_REVIEWS": "В момента няма потребителски итзиви",
>   169 |   "TITLE_TOKENSALE": "Разпродажба на token",
    170 |   "SECTION_ICO": "Първоначалното монетно предлагане за <strong><i class='fab fa-bitcoin'></i> {{juicycoin}}</strong>",
    171 |   "ICO_FAQ": "Често задавани въпроси за нашите ICO",
    172 |   "SECTION_WHITEPAPER": "Whitepaper",
```

---

### 31. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ca_ES.json:10`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ca_ES.json` line 10 |
| **Finding** | Secret in the repository: LABEL_PASSWORD = Cont*******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      7 |   "MANDATORY_EMAIL": "Introduïu un correu electrònic vàlid.",
      8 |   "MANDATORY_PASSWORD": "Introduïu una contrasenya.",
      9 |   "LABEL_EMAIL": "E-mail",
>    10 |   "LABEL_PASSWORD": "Contrasenya",
     11 |   "SHOW_PASSWORD_ADVICE": "Show password advice",
     12 |   "LOWER_CASE_CRITERIA_MSG": "contains at least one lower character",
     13 |   "UPPER_CASE_CRITERIA_MSG": "contains at least one upper character",
```

---

### 32. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ca_ES.json:100`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ca_ES.json` line 100 |
| **Finding** | Secret in the repository: LABEL_CURRENT_PASSWORD = Cont*******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     97 |   "TITLE_CHANGE_PASSWORD": "Canvi de contrasenya",
     98 |   "MANDATORY_CURRENT_PASSWORD": "Please provide your current password.",
     99 |   "MANDATORY_NEW_PASSWORD": "Please provide your new password.",
>   100 |   "LABEL_CURRENT_PASSWORD": "Contrasenya actual",
    101 |   "LABEL_NEW_PASSWORD": "Nova contrasenya",
    102 |   "LABEL_REPEAT_NEW_PASSWORD": "Repetiu la nova contrasenya",
    103 |   "BTN_CHANGE": "Canvia",
```

---

### 33. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/cs_CZ.json:11`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/cs_CZ.json` line 11 |
| **Finding** | Secret in the repository: SHOW_PASSWORD_ADVICE = Zobr****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      8 |   "MANDATORY_PASSWORD": "Zadejte prosím heslo.",
      9 |   "LABEL_EMAIL": "E-mail",
     10 |   "LABEL_PASSWORD": "Heslo",
>    11 |   "SHOW_PASSWORD_ADVICE": "Zobrazit návrhy hesla",
     12 |   "LOWER_CASE_CRITERIA_MSG": "Musí obsahovat alespoň jeden malý znak",
     13 |   "UPPER_CASE_CRITERIA_MSG": "Musí obsahovat alespoň jeden velký znak",
     14 |   "DIGITS_CRITERIA_MSG": "Musí obsahovat alespoň jednu číslici",
```

---

### 34. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/cs_CZ.json:27`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/cs_CZ.json` line 27 |
| **Finding** | Secret in the repository: MANDATORY_PASSWORD_REPEAT = Zopa*****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     24 |   "TITLE_REGISTRATION": "Registrace uživatele",
     25 |   "INVALID_EMAIL": "E-mailová adresa je neplatná.",
     26 |   "SECURITY_ANSWER": "Odpověď",
>    27 |   "MANDATORY_PASSWORD_REPEAT": "Zopakujte prosím své heslo.",
     28 |   "INVALID_PASSWORD_LENGTH": "Heslo musí být dlouhé {{length}} znaků.",
     29 |   "LABEL_PASSWORD_REPEAT": "Heslo znovu",
     30 |   "PASSWORDS_NOT_MATCHING": "Hesla se neshodují",
```

---

### 35. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/cs_CZ.json:100`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/cs_CZ.json` line 100 |
| **Finding** | Secret in the repository: LABEL_CURRENT_PASSWORD = Souč****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     97 |   "TITLE_CHANGE_PASSWORD": "Změna hesla",
     98 |   "MANDATORY_CURRENT_PASSWORD": "Zadejte současné heslo.",
     99 |   "MANDATORY_NEW_PASSWORD": "Zadejte prosím nové heslo.",
>   100 |   "LABEL_CURRENT_PASSWORD": "Současné heslo",
    101 |   "LABEL_NEW_PASSWORD": "Nové heslo",
    102 |   "LABEL_REPEAT_NEW_PASSWORD": "Nové heslo znovu",
    103 |   "BTN_CHANGE": "Změnit",
```

---

### 36. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/cs_CZ.json:157`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/cs_CZ.json` line 157 |
| **Finding** | Secret in the repository: FORGOT_PASSWORD = Zapo*****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    154 |   "CANNOT_BE_CHANGED_LATER": "Toto nelze později změnit!",
    155 |   "MANDATORY_SECURITY_QUESTION": "Zvolte si prosím bezpečnostní otázku.",
    156 |   "MANDATORY_SECURITY_ANSWER": "Zadejte prosím odpověď na vaši bezpečnostní otázku.",
>   157 |   "FORGOT_PASSWORD": "Zapomněli jste vaše heslo?",
    158 |   "TITLE_FORGOT_PASSWORD": "Zapomenuté Heslo",
    159 |   "NOTIFICATION_SERVER_STARTED": "Server byl restartován",
    160 |   "AUTO_RESTORED_PROGRESS": "Postup vašeho předchozího hackování byl automaticky obnoven.",
```

---

### 37. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/cs_CZ.json:158`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/cs_CZ.json` line 158 |
| **Finding** | Secret in the repository: TITLE_FORGOT_PASSWORD = Zapo******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    155 |   "MANDATORY_SECURITY_QUESTION": "Zvolte si prosím bezpečnostní otázku.",
    156 |   "MANDATORY_SECURITY_ANSWER": "Zadejte prosím odpověď na vaši bezpečnostní otázku.",
    157 |   "FORGOT_PASSWORD": "Zapomněli jste vaše heslo?",
>   158 |   "TITLE_FORGOT_PASSWORD": "Zapomenuté Heslo",
    159 |   "NOTIFICATION_SERVER_STARTED": "Server byl restartován",
    160 |   "AUTO_RESTORED_PROGRESS": "Postup vašeho předchozího hackování byl automaticky obnoven.",
    161 |   "AUTO_RESTORE_PROGRESS_FAILED": "Obnova vašeho předchozího postupu hackování selhala: {{error}}",
```

---

### 38. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/cs_CZ.json:300`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/cs_CZ.json` line 300 |
| **Finding** | Secret in the repository: SHOW_PWD_TOOLTIP = Zobr****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    297 |   "LABEL_RESULT": "Výsledek",
    298 |   "IP_ADDRESS": "IP Adresa",
    299 |   "WRITE_MESSAGE_PLACEHOLDER": "Co byste nám chtěli říct?",
>   300 |   "SHOW_PWD_TOOLTIP": "Zobrazit heslo",
    301 |   "HIDE_PWD_TOOLTIP": "Skrýt heslo",
    302 |   "DATA_EXPORT_HINT": "(Export vašich dat bude otevřen v novém okně Prohlížeče)",
    303 |   "LABEL_SOLD_OUT": "Vyprodáno",
```

---

### 39. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/da_DK.json:11`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/da_DK.json` line 11 |
| **Finding** | Secret in the repository: SHOW_PASSWORD_ADVICE = VIS_***********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      8 |   "MANDATORY_PASSWORD": "Angiv venligst et kodeord.",
      9 |   "LABEL_EMAIL": "E-mail",
     10 |   "LABEL_PASSWORD": "Kodeord",
>    11 |   "SHOW_PASSWORD_ADVICE": "VIS_KODEORD_RÅD",
     12 |   "LOWER_CASE_CRITERIA_MSG": "indeholder mindst ét lille bogstav",
     13 |   "UPPER_CASE_CRITERIA_MSG": "indeholder mindst ét stort bogstav",
     14 |   "DIGITS_CRITERIA_MSG": "indeholder mindst ét tal",
```

---

### 40. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/da_DK.json:27`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/da_DK.json` line 27 |
| **Finding** | Secret in the repository: MANDATORY_PASSWORD_REPEAT = Venl****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     24 |   "TITLE_REGISTRATION": "Brugerregistrering",
     25 |   "INVALID_EMAIL": "E-mail er ikke gyldig.",
     26 |   "SECURITY_ANSWER": "Svar",
>    27 |   "MANDATORY_PASSWORD_REPEAT": "Venligst gentag din adgangskode.",
     28 |   "INVALID_PASSWORD_LENGTH": "Adgangskoden skal være mindst på {{length}} tegn.",
     29 |   "LABEL_PASSWORD_REPEAT": "Gentag kodeordet",
     30 |   "PASSWORDS_NOT_MATCHING": "Adgangskoderne stemmer ikke overens",
```

---

### 41. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/da_DK.json:28`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/da_DK.json` line 28 |
| **Finding** | Secret in the repository: INVALID_PASSWORD_LENGTH = Adga********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     25 |   "INVALID_EMAIL": "E-mail er ikke gyldig.",
     26 |   "SECURITY_ANSWER": "Svar",
     27 |   "MANDATORY_PASSWORD_REPEAT": "Venligst gentag din adgangskode.",
>    28 |   "INVALID_PASSWORD_LENGTH": "Adgangskoden skal være mindst på {{length}} tegn.",
     29 |   "LABEL_PASSWORD_REPEAT": "Gentag kodeordet",
     30 |   "PASSWORDS_NOT_MATCHING": "Adgangskoderne stemmer ikke overens",
     31 |   "BTN_REGISTER": "Tilmeld",
```

---

### 42. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/da_DK.json:30`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/da_DK.json` line 30 |
| **Finding** | Secret in the repository: PASSWORDS_NOT_MATCHING = Adga**********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     27 |   "MANDATORY_PASSWORD_REPEAT": "Venligst gentag din adgangskode.",
     28 |   "INVALID_PASSWORD_LENGTH": "Adgangskoden skal være mindst på {{length}} tegn.",
     29 |   "LABEL_PASSWORD_REPEAT": "Gentag kodeordet",
>    30 |   "PASSWORDS_NOT_MATCHING": "Adgangskoderne stemmer ikke overens",
     31 |   "BTN_REGISTER": "Tilmeld",
     32 |   "CONFIRM_REGISTER": "Registrering fuldført. Du kan nu logge ind.",
     33 |   "TITLE_LOGOUT": "Log ud",
```

---

### 43. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/de_CH.json:29`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/de_CH.json` line 29 |
| **Finding** | Secret in the repository: LABEL_PASSWORD_REPEAT = Wide****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     26 |   "SECURITY_ANSWER": "Antwort",
     27 |   "MANDATORY_PASSWORD_REPEAT": "Bitte gib z Passwort no eis i.",
     28 |   "INVALID_PASSWORD_LENGTH": "Z Passwort muess {{length}} Zeiche läng si.",
>    29 |   "LABEL_PASSWORD_REPEAT": "Widerhou z Passwort",
     30 |   "PASSWORDS_NOT_MATCHING": "D Passwörter si nid glich",
     31 |   "BTN_REGISTER": "Regischtriere",
     32 |   "CONFIRM_REGISTER": "Tip top. D Regischtrierig het klappet. Du chasch di its amäude.",
```

---

### 44. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/de_CH.json:102`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/de_CH.json` line 102 |
| **Finding** | Secret in the repository: LABEL_REPEAT_NEW_PASSWORD = Wide****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     99 |   "MANDATORY_NEW_PASSWORD": "Bitte gib dis gwünschte nöie Passwort i.",
    100 |   "LABEL_CURRENT_PASSWORD": "Aktueus Passwort",
    101 |   "LABEL_NEW_PASSWORD": "Nöis Passwort",
>   102 |   "LABEL_REPEAT_NEW_PASSWORD": "Widerhou z nöie Passwort",
    103 |   "BTN_CHANGE": "Wächsle",
    104 |   "LABEL_CAPTCHA": "CAPTCHA",
    105 |   "ENTER_CAPTCHA": "CAPTCHA igä",
```

---

### 45. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/de_CH.json:169`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/de_CH.json` line 169 |
| **Finding** | Secret in the repository: TITLE_TOKENSALE = Toke**********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    166 |   "LABEL_REVIEWS": "Rezensione",
    167 |   "LABEL_ADD_REVIEW_FOR_PRODUCT": "Füeg ä Produktrezension hinzu",
    168 |   "LABEL_NO_REVIEWS": "Ke Meinige",
>   169 |   "TITLE_TOKENSALE": "Token-Verchouf",
    170 |   "SECTION_ICO": "Initiaus Coin-Agebot für <strong><i class='fab fa-bitcoin'></i> {{juicycoin}}</strong>",
    171 |   "ICO_FAQ": "FAQ zu üsem ICO",
    172 |   "SECTION_WHITEPAPER": "Whitepaper",
```

---

### 46. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/de_CH.json:188`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/de_CH.json` line 188 |
| **Finding** | Secret in the repository: LABEL_TWO_FACTOR_AUTH_TOKEN = Zwöi************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    185 |   "MANDATORY_ORDER_ID": "Bitte gib ä Bsteuigsnummere a.",
    186 |   "BTN_SHOW_SOLVED": "Glösti azeige",
    187 |   "TITLE_TWO_FACTOR_AUTH_ENTER": "Gib z 6 steuige Token vo dire Zwöifaktorouthentisierigs-App i",
>   188 |   "LABEL_TWO_FACTOR_AUTH_TOKEN": "Zwöifaktorouthentisierigs-Token",
    189 |   "CONFIRM_2FA_SETUP": "D Irichtig vor Zwöifaktorouthentisierig isch erfougriich gsi.",
    190 |   "CONFIRM_2FA_DISABLE": "Zwöifaktorouthentisierig isch ume wäg.",
    191 |   "TITLE_MANAGE_PASSKEYS": "Passkeys verwalten",
```

---

### 47. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/de_CH.json:513`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/de_CH.json` line 513 |
| **Finding** | Secret in the repository: LABEL_PRIVATE_KEY = Priv****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    510 |   "LABEL_OUTPUT": "Ausgabe",
    511 |   "TITLE_SBT": "Juicy Chatbot SBT",
    512 |   "BTN_SBT_NOTE": "Hinweis: Verrate niemals jemandem deine privaten Schlüssel und Seed-Phrase",
>   513 |   "LABEL_PRIVATE_KEY": "Privaten Schlüssel eingeben",
    514 |   "BTN_AUTHENTICATE": "Authentifizieren",
    515 |   "LABEL_ACCOUNT_ADDRESS": "Konto-Adresse",
    516 |   "OWNED_BY": "Im Besitz von",
```

---

### 48. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/de_DE.json:513`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/de_DE.json` line 513 |
| **Finding** | Secret in the repository: LABEL_PRIVATE_KEY = Priv****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    510 |   "LABEL_OUTPUT": "Ausgabe",
    511 |   "TITLE_SBT": "Juicy Chatbot SBT",
    512 |   "BTN_SBT_NOTE": "Hinweis: Verrate niemals jemandem deine privaten Schlüssel und Seed-Phrase",
>   513 |   "LABEL_PRIVATE_KEY": "Privaten Schlüssel eingeben",
    514 |   "BTN_AUTHENTICATE": "Authentifizieren",
    515 |   "LABEL_ACCOUNT_ADDRESS": "Konto-Adresse",
    516 |   "OWNED_BY": "Im Besitz von",
```

---

### 49. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/el_GR.json:158`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/el_GR.json` line 158 |
| **Finding** | Secret in the repository: TITLE_FORGOT_PASSWORD = Ξεχα******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    155 |   "MANDATORY_SECURITY_QUESTION": "Παρακαλώ επιλέξτε μία ερώτηση ασφαλείας.",
    156 |   "MANDATORY_SECURITY_ANSWER": "Παρακαλώ δώστε μία απάντηση στην ερώτηση ασφαλείας.",
    157 |   "FORGOT_PASSWORD": "Ξεχάσατε τον κωδικό σας;",
>   158 |   "TITLE_FORGOT_PASSWORD": "Ξεχασμένος κωδικός",
    159 |   "NOTIFICATION_SERVER_STARTED": "Έγινε επανεκκίνηση του διακομιστή (server)",
    160 |   "AUTO_RESTORED_PROGRESS": "Αυτόματη αποκατάσταση προόδου hacking επιτυχής.",
    161 |   "AUTO_RESTORE_PROGRESS_FAILED": "Αποτυχία αποκατάστασης προόδου hacking: {{error}}",
```

---

### 50. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/el_GR.json:221`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/el_GR.json` line 221 |
| **Finding** | Secret in the repository: LABEL_CONFIRM_CURRENT_PASSWORD = Επιβ********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    218 |   "EXPORT_LABEL": "Μορφή εξαγωγής",
    219 |   "ACCOUNT": "Λογαριασμός",
    220 |   "TITLE_TWO_FACTOR_AUTH_CONFIG": "Διαμόρφωση εφαρμογής ελέγχου ταυτότητας δύο στοιχείων (2FA)",
>   221 |   "LABEL_CONFIRM_CURRENT_PASSWORD": "Επιβεβαιώστε τον ισχύων κωδικό πρόσβασης σας",
    222 |   "LABEL_INITIAL_2FA_TOKEN": "Αρχικός κωδικός token από την εφαρμογή ελέγχου ταυτότητας σας",
    223 |   "INITIAL_CODE": "Initial Token",
    224 |   "INITIAL_TOKEN_TOOLTIP": "The token to be entered from the authenticator must have 6 digits.",
```

---

### 51. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/es_ES.json:10`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/es_ES.json` line 10 |
| **Finding** | Secret in the repository: LABEL_PASSWORD = Cont******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      7 |   "MANDATORY_EMAIL": "Por favor, indique una dirección de correo.",
      8 |   "MANDATORY_PASSWORD": "Por favor, indique una contraseña.",
      9 |   "LABEL_EMAIL": "Dirección de correo",
>    10 |   "LABEL_PASSWORD": "Contraseña",
     11 |   "SHOW_PASSWORD_ADVICE": "Mostrar ayuda para contraseña ",
     12 |   "LOWER_CASE_CRITERIA_MSG": "contiene al menos un carácter en minúscula ",
     13 |   "UPPER_CASE_CRITERIA_MSG": "contiene al menos un carácter en mayúscula ",
```

---

### 52. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/es_ES.json:100`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/es_ES.json` line 100 |
| **Finding** | Secret in the repository: LABEL_CURRENT_PASSWORD = Cont******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     97 |   "TITLE_CHANGE_PASSWORD": "Cambiar Contraseña",
     98 |   "MANDATORY_CURRENT_PASSWORD": "Por favor, indique su actual contraseña.",
     99 |   "MANDATORY_NEW_PASSWORD": "Por favor, indique su nueva contraseña.",
>   100 |   "LABEL_CURRENT_PASSWORD": "Contraseña actual",
    101 |   "LABEL_NEW_PASSWORD": "Nueva contraseña",
    102 |   "LABEL_REPEAT_NEW_PASSWORD": "Repita la nueva contraseña",
    103 |   "BTN_CHANGE": "Cambiar",
```

---

### 53. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/es_ES.json:221`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/es_ES.json` line 221 |
| **Finding** | Secret in the repository: LABEL_CONFIRM_CURRENT_PASSWORD = Conf****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    218 |   "EXPORT_LABEL": "Exportar en Formato",
    219 |   "ACCOUNT": "Cuenta",
    220 |   "TITLE_TWO_FACTOR_AUTH_CONFIG": "Configuración del 2FA",
>   221 |   "LABEL_CONFIRM_CURRENT_PASSWORD": "Confirme su contraseña actual",
    222 |   "LABEL_INITIAL_2FA_TOKEN": "Token inicial de su autentificador",
    223 |   "INITIAL_CODE": "Token inicial",
    224 |   "INITIAL_TOKEN_TOOLTIP": "El token del autenticador que debe ser ingresado debe tener 6 dígitos",
```

---

### 54. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/fa_IR.json:30`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/fa_IR.json` line 30 |
| **Finding** | Secret in the repository: PASSWORDS_NOT_MATCHING = پسور****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     27 |   "MANDATORY_PASSWORD_REPEAT": "لطفا پسورد خود را تکرار کنید.",
     28 |   "INVALID_PASSWORD_LENGTH": "پسورد باید {{length}} کاراکتر طول داشته باشد.",
     29 |   "LABEL_PASSWORD_REPEAT": "تکرار گذرواژه",
>    30 |   "PASSWORDS_NOT_MATCHING": "پسورد‌ها مطابقت ندارند",
     31 |   "BTN_REGISTER": "ثبت نام",
     32 |   "CONFIRM_REGISTER": "ثبت نام با موفقیت کامل شد. حالا میتوانید وارد شوید.",
     33 |   "TITLE_LOGOUT": "خروج از حساب",
```

---

### 55. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/fi_FI.json:200`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/fi_FI.json` line 200 |
| **Finding** | Secret in the repository: INVALID_TWO_FACTOR_AUTH_TOKEN = Tunn**********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    197 |   "PASSKEY_ADDED_ON": "Added {{date}}",
    198 |   "CONFIRM_PASSKEY_ADDED": "Your passkey has been added.",
    199 |   "CONFIRM_PASSKEY_REMOVED": "Your passkey has been removed.",
>   200 |   "INVALID_TWO_FACTOR_AUTH_TOKEN": "Tunnistuskoodi on virheellinen",
    201 |   "UNAUTHORIZED_PAGE_ACCESS_ERROR": "Sinulla ei ole käyttöoikeutta tähän sivuun!",
    202 |   "TITLE_PRIVACY_POLICY": "Yksityisyydensuojan periaatteet",
    203 |   "TITLE_TWO_FACTOR_AUTHENTICATION": "Tuplatunnistus",
```

---

### 56. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/fi_FI.json:224`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/fi_FI.json` line 224 |
| **Finding** | Secret in the repository: INITIAL_TOKEN_TOOLTIP = Tunn************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    221 |   "LABEL_CONFIRM_CURRENT_PASSWORD": "Vahvista nykyinen salasanasi",
    222 |   "LABEL_INITIAL_2FA_TOKEN": "Ensimmäinen koodi tunnistussovelluksestasi",
    223 |   "INITIAL_CODE": "Ensimmäinen koodi",
>   224 |   "INITIAL_TOKEN_TOOLTIP": "Tunnistussovelluksesta syötettävän koodin tulee olla 6 numeroinen.",
    225 |   "2FA_ENTER_CODE_PLACEHOLDER": "Syötä 2FA koodi, ole hyvä",
    226 |   "INITIAL_CODE_PLACEHOLDER": "Syötä ensimmäinen tunnistuskoodi",
    227 |   "2FA_AUTH_SETUP_INSTRUCTIONS": "Turvaa käyttäjätilisi lisätunnisteella. Skannaa QR-koodi TOTP -protokollaa tukevaan sovellukseen (esim. Google Authenticator) aloittaaksesi.",
```

---

### 57. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/fr_FR.json:8`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/fr_FR.json` line 8 |
| **Finding** | Secret in the repository: MANDATORY_PASSWORD = Four******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      5 |   "NAV_COMPLAIN": "Réclamation",
      6 |   "TITLE_LOGIN": "Se connecter",
      7 |   "MANDATORY_EMAIL": "Fournissez une adresse mail s'il vous plaît.",
>     8 |   "MANDATORY_PASSWORD": "Fournissez un mot de passe s'il vous plaît.",
      9 |   "LABEL_EMAIL": "E-mail",
     10 |   "LABEL_PASSWORD": "Mot de passe",
     11 |   "SHOW_PASSWORD_ADVICE": "Afficher les conseils pour le mot de passe",
```

---

### 58. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/fr_FR.json:29`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/fr_FR.json` line 29 |
| **Finding** | Secret in the repository: LABEL_PASSWORD_REPEAT = Ré-é******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     26 |   "SECURITY_ANSWER": "Réponse",
     27 |   "MANDATORY_PASSWORD_REPEAT": "Veuillez saisir votre mot de passe une nouvelle fois s'il vous plaît.",
     28 |   "INVALID_PASSWORD_LENGTH": "Votre mot de passe doit contenir au moins {{length}} caractères.",
>    29 |   "LABEL_PASSWORD_REPEAT": "Ré-écrivez votre mot de passe",
     30 |   "PASSWORDS_NOT_MATCHING": "Les mots de passe ne correspondent pas",
     31 |   "BTN_REGISTER": "Inscrivez-vous",
     32 |   "CONFIRM_REGISTER": "Inscription terminée avec succès. Vous pouvez maintenant vous connecter.",
```

---

### 59. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/it_IT.json:301`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/it_IT.json` line 301 |
| **Finding** | Secret in the repository: HIDE_PWD_TOOLTIP = Nasc****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    298 |   "IP_ADDRESS": "Indirizzo IP",
    299 |   "WRITE_MESSAGE_PLACEHOLDER": "Cosa vorresti dirci?",
    300 |   "SHOW_PWD_TOOLTIP": "Mostra password",
>   301 |   "HIDE_PWD_TOOLTIP": "Nascondi password",
    302 |   "DATA_EXPORT_HINT": "(L'esportazione dei dati si aprirà in una nuova finestra del Browser.)",
    303 |   "LABEL_SOLD_OUT": "Esaurito",
    304 |   "LABEL_ONLY_QUANTITY_LEFT": "Solo {{quantity}} rimasti",
```

---

### 60. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ja_JP.json:8`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ja_JP.json` line 8 |
| **Finding** | Secret in the repository: MANDATORY_PASSWORD = パスワー**********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      5 |   "NAV_COMPLAIN": "苦情",
      6 |   "TITLE_LOGIN": "ログイン",
      7 |   "MANDATORY_EMAIL": "メールアドレスを入力してください",
>     8 |   "MANDATORY_PASSWORD": "パスワードを入力してください",
      9 |   "LABEL_EMAIL": "メールアドレス",
     10 |   "LABEL_PASSWORD": "パスワード",
     11 |   "SHOW_PASSWORD_ADVICE": "パスワードのアドバイスを表示",
```

---

### 61. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ja_JP.json:11`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ja_JP.json` line 11 |
| **Finding** | Secret in the repository: SHOW_PASSWORD_ADVICE = パスワー**********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      8 |   "MANDATORY_PASSWORD": "パスワードを入力してください",
      9 |   "LABEL_EMAIL": "メールアドレス",
     10 |   "LABEL_PASSWORD": "パスワード",
>    11 |   "SHOW_PASSWORD_ADVICE": "パスワードのアドバイスを表示",
     12 |   "LOWER_CASE_CRITERIA_MSG": "少なくとも1つの小文字を含む",
     13 |   "UPPER_CASE_CRITERIA_MSG": "少なくとも1つの大文字を含む",
     14 |   "DIGITS_CRITERIA_MSG": "少なくとも1つの数字を含む",
```

---

### 62. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ja_JP.json:27`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ja_JP.json` line 27 |
| **Finding** | Secret in the repository: MANDATORY_PASSWORD_REPEAT = パスワー***********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     24 |   "TITLE_REGISTRATION": "ユーザー登録",
     25 |   "INVALID_EMAIL": "メールアドレスが正しくありません",
     26 |   "SECURITY_ANSWER": "回答",
>    27 |   "MANDATORY_PASSWORD_REPEAT": "パスワードを再入力してください",
     28 |   "INVALID_PASSWORD_LENGTH": "パスワードは {{length}} 文字以上で入力してください",
     29 |   "LABEL_PASSWORD_REPEAT": "パスワード(確認用)",
     30 |   "PASSWORDS_NOT_MATCHING": "パスワードが一致していません。",
```

---

### 63. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ja_JP.json:29`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ja_JP.json` line 29 |
| **Finding** | Secret in the repository: LABEL_PASSWORD_REPEAT = パスワー******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     26 |   "SECURITY_ANSWER": "回答",
     27 |   "MANDATORY_PASSWORD_REPEAT": "パスワードを再入力してください",
     28 |   "INVALID_PASSWORD_LENGTH": "パスワードは {{length}} 文字以上で入力してください",
>    29 |   "LABEL_PASSWORD_REPEAT": "パスワード(確認用)",
     30 |   "PASSWORDS_NOT_MATCHING": "パスワードが一致していません。",
     31 |   "BTN_REGISTER": "登録",
     32 |   "CONFIRM_REGISTER": "登録が完了しました。今すぐログインできます。",
```

---

### 64. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ja_JP.json:30`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ja_JP.json` line 30 |
| **Finding** | Secret in the repository: PASSWORDS_NOT_MATCHING = パスワー***********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     27 |   "MANDATORY_PASSWORD_REPEAT": "パスワードを再入力してください",
     28 |   "INVALID_PASSWORD_LENGTH": "パスワードは {{length}} 文字以上で入力してください",
     29 |   "LABEL_PASSWORD_REPEAT": "パスワード(確認用)",
>    30 |   "PASSWORDS_NOT_MATCHING": "パスワードが一致していません。",
     31 |   "BTN_REGISTER": "登録",
     32 |   "CONFIRM_REGISTER": "登録が完了しました。今すぐログインできます。",
     33 |   "TITLE_LOGOUT": "ログアウト",
```

---

### 65. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ja_JP.json:98`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ja_JP.json` line 98 |
| **Finding** | Secret in the repository: MANDATORY_CURRENT_PASSWORD = 現在のパ************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     95 |   "OFFICIAL_MERCHANDISE_STORES_CUSTOMIZED": "{{appname}} を支えるオープンソースプロジェクトのアパレル、マグカップ、ステッカーを提供する公式ストアです！",
     96 |   "DISCOUNT_APPLIED": "{{discount}}%のディスカウントがチェックアウト時に適用されます",
     97 |   "TITLE_CHANGE_PASSWORD": "パスワード変更",
>    98 |   "MANDATORY_CURRENT_PASSWORD": "現在のパスワードを入力してください",
     99 |   "MANDATORY_NEW_PASSWORD": "新しいパスワードを入力してください",
    100 |   "LABEL_CURRENT_PASSWORD": "現在のパスワード",
    101 |   "LABEL_NEW_PASSWORD": "新しいパスワード",
```

---

### 66. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ja_JP.json:99`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ja_JP.json` line 99 |
| **Finding** | Secret in the repository: MANDATORY_NEW_PASSWORD = 新しいパ************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     96 |   "DISCOUNT_APPLIED": "{{discount}}%のディスカウントがチェックアウト時に適用されます",
     97 |   "TITLE_CHANGE_PASSWORD": "パスワード変更",
     98 |   "MANDATORY_CURRENT_PASSWORD": "現在のパスワードを入力してください",
>    99 |   "MANDATORY_NEW_PASSWORD": "新しいパスワードを入力してください",
    100 |   "LABEL_CURRENT_PASSWORD": "現在のパスワード",
    101 |   "LABEL_NEW_PASSWORD": "新しいパスワード",
    102 |   "LABEL_REPEAT_NEW_PASSWORD": "新しいパスワード(確認用)",
```

---

### 67. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ja_JP.json:100`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ja_JP.json` line 100 |
| **Finding** | Secret in the repository: LABEL_CURRENT_PASSWORD = 現在のパ****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     97 |   "TITLE_CHANGE_PASSWORD": "パスワード変更",
     98 |   "MANDATORY_CURRENT_PASSWORD": "現在のパスワードを入力してください",
     99 |   "MANDATORY_NEW_PASSWORD": "新しいパスワードを入力してください",
>   100 |   "LABEL_CURRENT_PASSWORD": "現在のパスワード",
    101 |   "LABEL_NEW_PASSWORD": "新しいパスワード",
    102 |   "LABEL_REPEAT_NEW_PASSWORD": "新しいパスワード(確認用)",
    103 |   "BTN_CHANGE": "変更",
```

---

### 68. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ja_JP.json:101`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ja_JP.json` line 101 |
| **Finding** | Secret in the repository: LABEL_NEW_PASSWORD = 新しいパ****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     98 |   "MANDATORY_CURRENT_PASSWORD": "現在のパスワードを入力してください",
     99 |   "MANDATORY_NEW_PASSWORD": "新しいパスワードを入力してください",
    100 |   "LABEL_CURRENT_PASSWORD": "現在のパスワード",
>   101 |   "LABEL_NEW_PASSWORD": "新しいパスワード",
    102 |   "LABEL_REPEAT_NEW_PASSWORD": "新しいパスワード(確認用)",
    103 |   "BTN_CHANGE": "変更",
    104 |   "LABEL_CAPTCHA": "キャプチャ",
```

---

### 69. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ja_JP.json:102`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ja_JP.json` line 102 |
| **Finding** | Secret in the repository: LABEL_REPEAT_NEW_PASSWORD = 新しいパ*********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     99 |   "MANDATORY_NEW_PASSWORD": "新しいパスワードを入力してください",
    100 |   "LABEL_CURRENT_PASSWORD": "現在のパスワード",
    101 |   "LABEL_NEW_PASSWORD": "新しいパスワード",
>   102 |   "LABEL_REPEAT_NEW_PASSWORD": "新しいパスワード(確認用)",
    103 |   "BTN_CHANGE": "変更",
    104 |   "LABEL_CAPTCHA": "キャプチャ",
    105 |   "ENTER_CAPTCHA": "CAPTCHAを入力",
```

---

### 70. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ja_JP.json:157`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ja_JP.json` line 157 |
| **Finding** | Secret in the repository: FORGOT_PASSWORD = パスワー*********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    154 |   "CANNOT_BE_CHANGED_LATER": "後から変更することは出来ません",
    155 |   "MANDATORY_SECURITY_QUESTION": "セキュリティ質問を指定してください",
    156 |   "MANDATORY_SECURITY_ANSWER": "セキュリティ質問への回答を入力してください",
>   157 |   "FORGOT_PASSWORD": "パスワードをお忘れですか?",
    158 |   "TITLE_FORGOT_PASSWORD": "パスワード再設定",
    159 |   "NOTIFICATION_SERVER_STARTED": "サーバーを再起動しました",
    160 |   "AUTO_RESTORED_PROGRESS": "以前のハッキングの進捗状況が自動的に復元されました。",
```

---

### 71. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ja_JP.json:158`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ja_JP.json` line 158 |
| **Finding** | Secret in the repository: TITLE_FORGOT_PASSWORD = パスワー****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    155 |   "MANDATORY_SECURITY_QUESTION": "セキュリティ質問を指定してください",
    156 |   "MANDATORY_SECURITY_ANSWER": "セキュリティ質問への回答を入力してください",
    157 |   "FORGOT_PASSWORD": "パスワードをお忘れですか?",
>   158 |   "TITLE_FORGOT_PASSWORD": "パスワード再設定",
    159 |   "NOTIFICATION_SERVER_STARTED": "サーバーを再起動しました",
    160 |   "AUTO_RESTORED_PROGRESS": "以前のハッキングの進捗状況が自動的に復元されました。",
    161 |   "AUTO_RESTORE_PROGRESS_FAILED": "以前のハッキングの進捗状況の復元に失敗しました: {{error}}",
```

---

### 72. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ja_JP.json:200`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ja_JP.json` line 200 |
| **Finding** | Secret in the repository: INVALID_TWO_FACTOR_AUTH_TOKEN = トークン*********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    197 |   "PASSKEY_ADDED_ON": "Added {{date}}",
    198 |   "CONFIRM_PASSKEY_ADDED": "Your passkey has been added.",
    199 |   "CONFIRM_PASSKEY_REMOVED": "Your passkey has been removed.",
>   200 |   "INVALID_TWO_FACTOR_AUTH_TOKEN": "トークンが無効のようです。",
    201 |   "UNAUTHORIZED_PAGE_ACCESS_ERROR": "このページのアクセスは許可されていません！",
    202 |   "TITLE_PRIVACY_POLICY": "プライバシーポリシー",
    203 |   "TITLE_TWO_FACTOR_AUTHENTICATION": "２段階認証",
```

---

### 73. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ja_JP.json:221`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ja_JP.json` line 221 |
| **Finding** | Secret in the repository: LABEL_CONFIRM_CURRENT_PASSWORD = 現在のパ*******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    218 |   "EXPORT_LABEL": "エクスポート形式",
    219 |   "ACCOUNT": "アカウント",
    220 |   "TITLE_TWO_FACTOR_AUTH_CONFIG": "二段階認証の設定",
>   221 |   "LABEL_CONFIRM_CURRENT_PASSWORD": "現在のパスワードを確認",
    222 |   "LABEL_INITIAL_2FA_TOKEN": "認証システムの初期トークン",
    223 |   "INITIAL_CODE": "初期トークン",
    224 |   "INITIAL_TOKEN_TOOLTIP": "認証用アプリからの 6 桁のトークンを入力します。",
```

---

### 74. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ja_JP.json:222`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ja_JP.json` line 222 |
| **Finding** | Secret in the repository: LABEL_INITIAL_2FA_TOKEN = 認証シス*********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    219 |   "ACCOUNT": "アカウント",
    220 |   "TITLE_TWO_FACTOR_AUTH_CONFIG": "二段階認証の設定",
    221 |   "LABEL_CONFIRM_CURRENT_PASSWORD": "現在のパスワードを確認",
>   222 |   "LABEL_INITIAL_2FA_TOKEN": "認証システムの初期トークン",
    223 |   "INITIAL_CODE": "初期トークン",
    224 |   "INITIAL_TOKEN_TOOLTIP": "認証用アプリからの 6 桁のトークンを入力します。",
    225 |   "2FA_ENTER_CODE_PLACEHOLDER": "2FAトークンを入力してください",
```

---

### 75. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ja_JP.json:224`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ja_JP.json` line 224 |
| **Finding** | Secret in the repository: INITIAL_TOKEN_TOOLTIP = 認証用ア*****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    221 |   "LABEL_CONFIRM_CURRENT_PASSWORD": "現在のパスワードを確認",
    222 |   "LABEL_INITIAL_2FA_TOKEN": "認証システムの初期トークン",
    223 |   "INITIAL_CODE": "初期トークン",
>   224 |   "INITIAL_TOKEN_TOOLTIP": "認証用アプリからの 6 桁のトークンを入力します。",
    225 |   "2FA_ENTER_CODE_PLACEHOLDER": "2FAトークンを入力してください",
    226 |   "INITIAL_CODE_PLACEHOLDER": "初期トークンを入力してください",
    227 |   "2FA_AUTH_SETUP_INSTRUCTIONS": "追加の要素でアカウントを保護します。利用開始するには、QR コードを TOTP をサポートする認証用アプリ（Google Authenticator など）でスキャンしてください。",
```

---

### 76. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ja_JP.json:300`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ja_JP.json` line 300 |
| **Finding** | Secret in the repository: SHOW_PWD_TOOLTIP = パスワー****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    297 |   "LABEL_RESULT": "結果",
    298 |   "IP_ADDRESS": "IP アドレス",
    299 |   "WRITE_MESSAGE_PLACEHOLDER": "メッセージをどうぞ。",
>   300 |   "SHOW_PWD_TOOLTIP": "パスワードを表示",
    301 |   "HIDE_PWD_TOOLTIP": "パスワードを非表示",
    302 |   "DATA_EXPORT_HINT": "(データのエクスポートは新しいブラウザウィンドウで実行されます。)",
    303 |   "LABEL_SOLD_OUT": "売り切れ",
```

---

### 77. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ja_JP.json:301`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ja_JP.json` line 301 |
| **Finding** | Secret in the repository: HIDE_PWD_TOOLTIP = パスワー*****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    298 |   "IP_ADDRESS": "IP アドレス",
    299 |   "WRITE_MESSAGE_PLACEHOLDER": "メッセージをどうぞ。",
    300 |   "SHOW_PWD_TOOLTIP": "パスワードを表示",
>   301 |   "HIDE_PWD_TOOLTIP": "パスワードを非表示",
    302 |   "DATA_EXPORT_HINT": "(データのエクスポートは新しいブラウザウィンドウで実行されます。)",
    303 |   "LABEL_SOLD_OUT": "売り切れ",
    304 |   "LABEL_ONLY_QUANTITY_LEFT": "残り {{quantity}} 点",
```

---

### 78. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ja_JP.json:353`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ja_JP.json` line 353 |
| **Finding** | Secret in the repository: PASSWORD_SUCCESSFULLY_CHANGED = パスワー************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    350 |   "ADDRESS_REMOVED": "住所が削除されました。",
    351 |   "ADDRESS_UPDATED": "{{city}} の住所が正常に更新されました。",
    352 |   "ADDRESS_ADDED": "{{city}} の住所があなたの住所として正常に追加されました。",
>   353 |   "PASSWORD_SUCCESSFULLY_CHANGED": "パスワードが正常に変更されました。",
    354 |   "CUSTOMER_SUPPORT_COMPLAINT_REPLY": "カスタマーサポートよりまもなくご連絡いたします。この苦情は参照番号 #{{ref}} として登録されました。",
    355 |   "FEEDBACK_FIVE_STAR_THANK_YOU": "素晴らしい5つ星のフィードバックをありがとうございました!",
    356 |   "FEEDBACK_THANK_YOU": "フィードバックをお寄せいただき、ありがとうございます。",
```

---

### 79. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/lv_LV.json:100`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/lv_LV.json` line 100 |
| **Finding** | Secret in the repository: LABEL_CURRENT_PASSWORD = Pašr******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     97 |   "TITLE_CHANGE_PASSWORD": "Mainīt paroli",
     98 |   "MANDATORY_CURRENT_PASSWORD": "Lūdzu, ievadiet pašreizējo paroli.",
     99 |   "MANDATORY_NEW_PASSWORD": "Lūdzu, ievadiet jaunu paroli.",
>   100 |   "LABEL_CURRENT_PASSWORD": "Pašreizējā parole",
    101 |   "LABEL_NEW_PASSWORD": "Jauna parole",
    102 |   "LABEL_REPEAT_NEW_PASSWORD": "Atkārtot jauno paroli",
    103 |   "BTN_CHANGE": "Mainīt",
```

---

### 80. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/my_MM.json:8`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/my_MM.json` line 8 |
| **Finding** | Secret in the repository: MANDATORY_PASSWORD = ကျေး*******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      5 |   "NAV_COMPLAIN": "Complaint",
      6 |   "TITLE_LOGIN": "အကောင့်ဝင်ရန်",
      7 |   "MANDATORY_EMAIL": "ကျေးဇူးပြု၍ အီးမေးလ် ဖြည့်ပေးပါ",
>     8 |   "MANDATORY_PASSWORD": "ကျေးဇူးပြု၍ စကားဝှက် ဖြည့်ပေးပါ",
      9 |   "LABEL_EMAIL": "အီးမေးလ် ",
     10 |   "LABEL_PASSWORD": "စကားဝှက်",
     11 |   "SHOW_PASSWORD_ADVICE": "Show password advice",
```

---

### 81. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/my_MM.json:27`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/my_MM.json` line 27 |
| **Finding** | Secret in the repository: MANDATORY_PASSWORD_REPEAT = ကျေး*******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     24 |   "TITLE_REGISTRATION": "အကောင့်ပြုလုပ်ခြင်း",
     25 |   "INVALID_EMAIL": "အီးမေလ် လိပ်စာမှားနေပါသည်",
     26 |   "SECURITY_ANSWER": "Answer",
>    27 |   "MANDATORY_PASSWORD_REPEAT": "ကျေးဇူးပြု၍ လျှို့ဝှက်စကားလုံးအား ထပ်မံထည့်သွင်းပါ",
     28 |   "INVALID_PASSWORD_LENGTH": "လျှို့ဝှက်စကားလုံး ကို {{length}} ဖြည့်သွင်းပေးပါ",
     29 |   "LABEL_PASSWORD_REPEAT": "လျှို့ဝှက်စကားလုံး ထပ်မံဖြည့်သွင်းရန်",
     30 |   "PASSWORDS_NOT_MATCHING": "Passwords do not match",
```

---

### 82. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/my_MM.json:28`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/my_MM.json` line 28 |
| **Finding** | Secret in the repository: INVALID_PASSWORD_LENGTH = လျှိ************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     25 |   "INVALID_EMAIL": "အီးမေလ် လိပ်စာမှားနေပါသည်",
     26 |   "SECURITY_ANSWER": "Answer",
     27 |   "MANDATORY_PASSWORD_REPEAT": "ကျေးဇူးပြု၍ လျှို့ဝှက်စကားလုံးအား ထပ်မံထည့်သွင်းပါ",
>    28 |   "INVALID_PASSWORD_LENGTH": "လျှို့ဝှက်စကားလုံး ကို {{length}} ဖြည့်သွင်းပေးပါ",
     29 |   "LABEL_PASSWORD_REPEAT": "လျှို့ဝှက်စကားလုံး ထပ်မံဖြည့်သွင်းရန်",
     30 |   "PASSWORDS_NOT_MATCHING": "Passwords do not match",
     31 |   "BTN_REGISTER": "အကောင့် ပြုလုပ်ပါမည်",
```

---

### 83. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/my_MM.json:29`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/my_MM.json` line 29 |
| **Finding** | Secret in the repository: LABEL_PASSWORD_REPEAT = လျှိ************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     26 |   "SECURITY_ANSWER": "Answer",
     27 |   "MANDATORY_PASSWORD_REPEAT": "ကျေးဇူးပြု၍ လျှို့ဝှက်စကားလုံးအား ထပ်မံထည့်သွင်းပါ",
     28 |   "INVALID_PASSWORD_LENGTH": "လျှို့ဝှက်စကားလုံး ကို {{length}} ဖြည့်သွင်းပေးပါ",
>    29 |   "LABEL_PASSWORD_REPEAT": "လျှို့ဝှက်စကားလုံး ထပ်မံဖြည့်သွင်းရန်",
     30 |   "PASSWORDS_NOT_MATCHING": "Passwords do not match",
     31 |   "BTN_REGISTER": "အကောင့် ပြုလုပ်ပါမည်",
     32 |   "CONFIRM_REGISTER": "Registration completed successfully. You can now log in.",
```

---

### 84. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/my_MM.json:98`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/my_MM.json` line 98 |
| **Finding** | Secret in the repository: MANDATORY_CURRENT_PASSWORD = ကျေး*******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     95 |   "OFFICIAL_MERCHANDISE_STORES_CUSTOMIZED": "Official stores for apparel, mugs and stickers of the open source project behind {{appname}}!",
     96 |   "DISCOUNT_APPLIED": "{{discount}}% discount ကို ငွေရှင်းချျိန်၌ တပါတည်း လျှော့ပေးသွားပါမည်",
     97 |   "TITLE_CHANGE_PASSWORD": "စကားဝှက် အား ပြောင်းလဲမည်",
>    98 |   "MANDATORY_CURRENT_PASSWORD": "ကျေးဇူးပြု၍ ယခုအသုံးပြုနေသော စကားဝှက်အား ထည့်သွင်းပေးပါ",
     99 |   "MANDATORY_NEW_PASSWORD": "ကျေးဇူးပြု၍ စကားဝှက် အသစ်အား ဖြည့်သွင်းပေးပါ",
    100 |   "LABEL_CURRENT_PASSWORD": "ယခု အသုံးပြုနေဆဲ စကားဝှက်",
    101 |   "LABEL_NEW_PASSWORD": "စကားဝှက် အသစ်",
```

---

### 85. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/my_MM.json:99`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/my_MM.json` line 99 |
| **Finding** | Secret in the repository: MANDATORY_NEW_PASSWORD = ကျေး*******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     96 |   "DISCOUNT_APPLIED": "{{discount}}% discount ကို ငွေရှင်းချျိန်၌ တပါတည်း လျှော့ပေးသွားပါမည်",
     97 |   "TITLE_CHANGE_PASSWORD": "စကားဝှက် အား ပြောင်းလဲမည်",
     98 |   "MANDATORY_CURRENT_PASSWORD": "ကျေးဇူးပြု၍ ယခုအသုံးပြုနေသော စကားဝှက်အား ထည့်သွင်းပေးပါ",
>    99 |   "MANDATORY_NEW_PASSWORD": "ကျေးဇူးပြု၍ စကားဝှက် အသစ်အား ဖြည့်သွင်းပေးပါ",
    100 |   "LABEL_CURRENT_PASSWORD": "ယခု အသုံးပြုနေဆဲ စကားဝှက်",
    101 |   "LABEL_NEW_PASSWORD": "စကားဝှက် အသစ်",
    102 |   "LABEL_REPEAT_NEW_PASSWORD": "စကားဝှက် အသစ် အား နောက်တစ်ကြိမ်ထည့်သွင်းရန်",
```

---

### 86. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/nl_NL.json:10`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/nl_NL.json` line 10 |
| **Finding** | Secret in the repository: LABEL_PASSWORD = Wach******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      7 |   "MANDATORY_EMAIL": "Vul een e-mailadres in.",
      8 |   "MANDATORY_PASSWORD": "Kies een wachtwoord.",
      9 |   "LABEL_EMAIL": "E-mailadres",
>    10 |   "LABEL_PASSWORD": "Wachtwoord",
     11 |   "SHOW_PASSWORD_ADVICE": "Wachtwoordadvies tonen",
     12 |   "LOWER_CASE_CRITERIA_MSG": "bevat ten minste één lagere karakter",
     13 |   "UPPER_CASE_CRITERIA_MSG": "bevat tenminste één hoofdletter",
```

---

### 87. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/nl_NL.json:11`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/nl_NL.json` line 11 |
| **Finding** | Secret in the repository: SHOW_PASSWORD_ADVICE = Wach************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      8 |   "MANDATORY_PASSWORD": "Kies een wachtwoord.",
      9 |   "LABEL_EMAIL": "E-mailadres",
     10 |   "LABEL_PASSWORD": "Wachtwoord",
>    11 |   "SHOW_PASSWORD_ADVICE": "Wachtwoordadvies tonen",
     12 |   "LOWER_CASE_CRITERIA_MSG": "bevat ten minste één lagere karakter",
     13 |   "UPPER_CASE_CRITERIA_MSG": "bevat tenminste één hoofdletter",
     14 |   "DIGITS_CRITERIA_MSG": "bevat ten minste één cijfer",
```

---

### 88. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/nl_NL.json:29`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/nl_NL.json` line 29 |
| **Finding** | Secret in the repository: LABEL_PASSWORD_REPEAT = Wach******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     26 |   "SECURITY_ANSWER": "Antwoord",
     27 |   "MANDATORY_PASSWORD_REPEAT": "Herhaal uw wachtwoord alstublieft.",
     28 |   "INVALID_PASSWORD_LENGTH": "Het wachtwoord moet ten minste {{length}} tekens lang zijn.",
>    29 |   "LABEL_PASSWORD_REPEAT": "Wachtwoord herhalen",
     30 |   "PASSWORDS_NOT_MATCHING": "Wachtwoorden komen niet overeen",
     31 |   "BTN_REGISTER": "Registreren",
     32 |   "CONFIRM_REGISTER": "Registratie succesvol voltooid. U kunt nu inloggen.",
```

---

### 89. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/nl_NL.json:30`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/nl_NL.json` line 30 |
| **Finding** | Secret in the repository: PASSWORDS_NOT_MATCHING = Wach********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     27 |   "MANDATORY_PASSWORD_REPEAT": "Herhaal uw wachtwoord alstublieft.",
     28 |   "INVALID_PASSWORD_LENGTH": "Het wachtwoord moet ten minste {{length}} tekens lang zijn.",
     29 |   "LABEL_PASSWORD_REPEAT": "Wachtwoord herhalen",
>    30 |   "PASSWORDS_NOT_MATCHING": "Wachtwoorden komen niet overeen",
     31 |   "BTN_REGISTER": "Registreren",
     32 |   "CONFIRM_REGISTER": "Registratie succesvol voltooid. U kunt nu inloggen.",
     33 |   "TITLE_LOGOUT": "Afmelden",
```

---

### 90. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/nl_NL.json:157`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/nl_NL.json` line 157 |
| **Finding** | Secret in the repository: FORGOT_PASSWORD = Wach******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    154 |   "CANNOT_BE_CHANGED_LATER": "Dit kan later niet meer worden gewijzigd!",
    155 |   "MANDATORY_SECURITY_QUESTION": "Selecteer een beveiligingsvraag.",
    156 |   "MANDATORY_SECURITY_ANSWER": "Geef een antwoord op je beveiligingsvraag.",
>   157 |   "FORGOT_PASSWORD": "Wachtwoord vergeten?",
    158 |   "TITLE_FORGOT_PASSWORD": "Wachtwoord vergeten",
    159 |   "NOTIFICATION_SERVER_STARTED": "De server is opnieuw gestart",
    160 |   "AUTO_RESTORED_PROGRESS": "U vorige vooruitgang is automatisch hersteld.",
```

---

### 91. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/nl_NL.json:158`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/nl_NL.json` line 158 |
| **Finding** | Secret in the repository: TITLE_FORGOT_PASSWORD = Wach******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    155 |   "MANDATORY_SECURITY_QUESTION": "Selecteer een beveiligingsvraag.",
    156 |   "MANDATORY_SECURITY_ANSWER": "Geef een antwoord op je beveiligingsvraag.",
    157 |   "FORGOT_PASSWORD": "Wachtwoord vergeten?",
>   158 |   "TITLE_FORGOT_PASSWORD": "Wachtwoord vergeten",
    159 |   "NOTIFICATION_SERVER_STARTED": "De server is opnieuw gestart",
    160 |   "AUTO_RESTORED_PROGRESS": "U vorige vooruitgang is automatisch hersteld.",
    161 |   "AUTO_RESTORE_PROGRESS_FAILED": "Herstellen van uw eerdere vooruitgang is mislukt: {{error}}",
```

---

### 92. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/no_NO.json:188`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/no_NO.json` line 188 |
| **Finding** | Secret in the repository: LABEL_TWO_FACTOR_AUTH_TOKEN = 2FA-*****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    185 |   "MANDATORY_ORDER_ID": "Angi en Ordre-ID.",
    186 |   "BTN_SHOW_SOLVED": "Vis løst",
    187 |   "TITLE_TWO_FACTOR_AUTH_ENTER": "Skriv inn det 6-sifrede tokenet fra 2FA-appen",
>   188 |   "LABEL_TWO_FACTOR_AUTH_TOKEN": "2FA-token",
    189 |   "CONFIRM_2FA_SETUP": "Oppsett av tofaktorautentisering fullført.",
    190 |   "CONFIRM_2FA_DISABLE": "Tofaktorautentisering fjernet.",
    191 |   "TITLE_MANAGE_PASSKEYS": "Manage Passkeys",
```

---

### 93. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/pl_PL.json:100`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/pl_PL.json` line 100 |
| **Finding** | Secret in the repository: LABEL_CURRENT_PASSWORD = Aktu****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     97 |   "TITLE_CHANGE_PASSWORD": "Zmień hasło",
     98 |   "MANDATORY_CURRENT_PASSWORD": "Proszę podać swoje aktualne hasło.",
     99 |   "MANDATORY_NEW_PASSWORD": "Proszę podać nowe hasło.",
>   100 |   "LABEL_CURRENT_PASSWORD": "Aktualne hasło",
    101 |   "LABEL_NEW_PASSWORD": "Nowe hasło",
    102 |   "LABEL_REPEAT_NEW_PASSWORD": "Powtórz nowe hasło",
    103 |   "BTN_CHANGE": "Zmień",
```

---

### 94. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/pl_PL.json:157`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/pl_PL.json` line 157 |
| **Finding** | Secret in the repository: FORGOT_PASSWORD = Zapo*******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    154 |   "CANNOT_BE_CHANGED_LATER": "Nie można zmienić później!",
    155 |   "MANDATORY_SECURITY_QUESTION": "Wymagane pytanie zabezpieczające.",
    156 |   "MANDATORY_SECURITY_ANSWER": "Podaj odpowiedź na pytanie ochronne.",
>   157 |   "FORGOT_PASSWORD": "Zapomniałeś hasła?",
    158 |   "TITLE_FORGOT_PASSWORD": "Zapomniałem hasła",
    159 |   "NOTIFICATION_SERVER_STARTED": "Ten serwer został uruchomiony ponownie!",
    160 |   "AUTO_RESTORED_PROGRESS": "Przywrócono poprzednią postęp zadań.",
```

---

### 95. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/pl_PL.json:158`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/pl_PL.json` line 158 |
| **Finding** | Secret in the repository: TITLE_FORGOT_PASSWORD = Zapo*******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    155 |   "MANDATORY_SECURITY_QUESTION": "Wymagane pytanie zabezpieczające.",
    156 |   "MANDATORY_SECURITY_ANSWER": "Podaj odpowiedź na pytanie ochronne.",
    157 |   "FORGOT_PASSWORD": "Zapomniałeś hasła?",
>   158 |   "TITLE_FORGOT_PASSWORD": "Zapomniałem hasła",
    159 |   "NOTIFICATION_SERVER_STARTED": "Ten serwer został uruchomiony ponownie!",
    160 |   "AUTO_RESTORED_PROGRESS": "Przywrócono poprzednią postęp zadań.",
    161 |   "AUTO_RESTORE_PROGRESS_FAILED": "Przywracanie poprzedniego  postępu nie powiodło się: {{error}}",
```

---

### 96. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/pl_PL.json:169`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/pl_PL.json` line 169 |
| **Finding** | Secret in the repository: TITLE_TOKENSALE = Wypr*****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    166 |   "LABEL_REVIEWS": "Opinie",
    167 |   "LABEL_ADD_REVIEW_FOR_PRODUCT": "Dodaj opinię produktu",
    168 |   "LABEL_NO_REVIEWS": "Brak Opinii",
>   169 |   "TITLE_TOKENSALE": "Wyprzedaż Tokenów",
    170 |   "SECTION_ICO": "Wstępna ilość monet dla <strong><i class='fab fa-bitcoin'></i> {{juicycoin}}</strong>",
    171 |   "ICO_FAQ": "FAQ o naszym ICO",
    172 |   "SECTION_WHITEPAPER": "Dokument",
```

---

### 97. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/pl_PL.json:221`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/pl_PL.json` line 221 |
| **Finding** | Secret in the repository: LABEL_CONFIRM_CURRENT_PASSWORD = Potw*****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    218 |   "EXPORT_LABEL": "Format exportu",
    219 |   "ACCOUNT": "Konto",
    220 |   "TITLE_TWO_FACTOR_AUTH_CONFIG": "Konfiguracja Dwuetapowa",
>   221 |   "LABEL_CONFIRM_CURRENT_PASSWORD": "Potwierdź bierzące hasło",
    222 |   "LABEL_INITIAL_2FA_TOKEN": "Token startowy autentykatora",
    223 |   "INITIAL_CODE": "Token startowy",
    224 |   "INITIAL_TOKEN_TOOLTIP": "Token autentykatora do wprowadzenia musi zawierać 6 cyfr.",
```

---

### 98. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/pt_BR.json:102`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/pt_BR.json` line 102 |
| **Finding** | Secret in the repository: LABEL_REPEAT_NEW_PASSWORD = Conf****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     99 |   "MANDATORY_NEW_PASSWORD": "Por favor, informe sua nova senha.",
    100 |   "LABEL_CURRENT_PASSWORD": "Senha Atual",
    101 |   "LABEL_NEW_PASSWORD": "Nova Senha",
>   102 |   "LABEL_REPEAT_NEW_PASSWORD": "Confirme a Nova Senha",
    103 |   "BTN_CHANGE": "Alterar",
    104 |   "LABEL_CAPTCHA": "CAPTCHA",
    105 |   "ENTER_CAPTCHA": "Insira o CAPTCHA",
```

---

### 99. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/pt_BR.json:221`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/pt_BR.json` line 221 |
| **Finding** | Secret in the repository: LABEL_CONFIRM_CURRENT_PASSWORD = Conf****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    218 |   "EXPORT_LABEL": "Formato de exportação",
    219 |   "ACCOUNT": "Conta",
    220 |   "TITLE_TWO_FACTOR_AUTH_CONFIG": "Configuração do 2FA",
>   221 |   "LABEL_CONFIRM_CURRENT_PASSWORD": "Confirme sua senha atual",
    222 |   "LABEL_INITIAL_2FA_TOKEN": "Token inicial do seu autenticador",
    223 |   "INITIAL_CODE": "Token inicial",
    224 |   "INITIAL_TOKEN_TOOLTIP": "O token do autenticador à ser inserido deve ter 6 dígitos.",
```

---

### 100. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/pt_PT.json:158`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/pt_PT.json` line 158 |
| **Finding** | Secret in the repository: TITLE_FORGOT_PASSWORD = Recu*******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    155 |   "MANDATORY_SECURITY_QUESTION": "Por favor, selecione uma pergunta de segurança.",
    156 |   "MANDATORY_SECURITY_ANSWER": "Por favor, forneça uma resposta para a pergunta de segurança.",
    157 |   "FORGOT_PASSWORD": "Perdeste a tua palavra-passe?",
>   158 |   "TITLE_FORGOT_PASSWORD": "Recuperação de palavra-passe",
    159 |   "NOTIFICATION_SERVER_STARTED": "O servidor foi reiniciado",
    160 |   "AUTO_RESTORED_PROGRESS": "O teu progresso anterior foi restaurado automaticamente.",
    161 |   "AUTO_RESTORE_PROGRESS_FAILED": "Não conseguimos recuperar o progresso de hacking existente, o erro associado é: {{error}}",
```

---

### 101. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/pt_PT.json:221`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/pt_PT.json` line 221 |
| **Finding** | Secret in the repository: LABEL_CONFIRM_CURRENT_PASSWORD = Conf****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    218 |   "EXPORT_LABEL": "Formato de Exportação",
    219 |   "ACCOUNT": "Conta",
    220 |   "TITLE_TWO_FACTOR_AUTH_CONFIG": "Config. Autenticação 2 Factores",
>   221 |   "LABEL_CONFIRM_CURRENT_PASSWORD": "Confirme a sua password",
    222 |   "LABEL_INITIAL_2FA_TOKEN": "Token inicial do teu autenticador, que será usado como segundo método de autenticação",
    223 |   "INITIAL_CODE": "Token inicial",
    224 |   "INITIAL_TOKEN_TOOLTIP": "O Token a ser inserido do autenticador deverá ter 6 digitos.",
```

---

### 102. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ro_RO.json:200`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ro_RO.json` line 200 |
| **Finding** | Secret in the repository: INVALID_TWO_FACTOR_AUTH_TOKEN = Toke****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    197 |   "PASSKEY_ADDED_ON": "Added {{date}}",
    198 |   "CONFIRM_PASSKEY_ADDED": "Your passkey has been added.",
    199 |   "CONFIRM_PASSKEY_REMOVED": "Your passkey has been removed.",
>   200 |   "INVALID_TWO_FACTOR_AUTH_TOKEN": "Token-ul pare a fi invalid.",
    201 |   "UNAUTHORIZED_PAGE_ACCESS_ERROR": "Nu ai permisiunea de a accesa această pagină!",
    202 |   "TITLE_PRIVACY_POLICY": "Politica de confidenţialitate",
    203 |   "TITLE_TWO_FACTOR_AUTHENTICATION": "Autentificare în doi pași",
```

---

### 103. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ro_RO.json:221`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ro_RO.json` line 221 |
| **Finding** | Secret in the repository: LABEL_CONFIRM_CURRENT_PASSWORD = Conf******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    218 |   "EXPORT_LABEL": "Exportă formatul",
    219 |   "ACCOUNT": "Cont",
    220 |   "TITLE_TWO_FACTOR_AUTH_CONFIG": "Configurare 2FA",
>   221 |   "LABEL_CONFIRM_CURRENT_PASSWORD": "Confirmați parola curentă",
    222 |   "LABEL_INITIAL_2FA_TOKEN": "Token inițial de la autentificatorul dvs.",
    223 |   "INITIAL_CODE": "Token inițial",
    224 |   "INITIAL_TOKEN_TOOLTIP": "Tokenul care trebuie introdus de la autentificator trebuie să aibă 6 cifre.",
```

---

### 104. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ro_RO.json:513`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ro_RO.json` line 513 |
| **Finding** | Secret in the repository: LABEL_PRIVATE_KEY = Intr*****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    510 |   "LABEL_OUTPUT": "Ieșire",
    511 |   "TITLE_SBT": "SBT-ul Juicy Chatbot",
    512 |   "BTN_SBT_NOTE": "Notă: Nu dezvălui niciodată cheile tale private și fraza secretă de recuperare nimănui.",
>   513 |   "LABEL_PRIVATE_KEY": "Introduce cheie privată",
    514 |   "BTN_AUTHENTICATE": "Autentificare",
    515 |   "LABEL_ACCOUNT_ADDRESS": "Adresa contului",
    516 |   "OWNED_BY": "Deținut de",
```

---

### 105. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ru_RU.json:8`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ru_RU.json` line 8 |
| **Finding** | Secret in the repository: MANDATORY_PASSWORD = Пожа******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      5 |   "NAV_COMPLAIN": "Пожаловаться",
      6 |   "TITLE_LOGIN": "Вход",
      7 |   "MANDATORY_EMAIL": "Пожалуйста, введите эл. адрес.",
>     8 |   "MANDATORY_PASSWORD": "Пожалуйста, введите пароль.",
      9 |   "LABEL_EMAIL": "Эл. адрес",
     10 |   "LABEL_PASSWORD": "Пароль",
     11 |   "SHOW_PASSWORD_ADVICE": "Показать подсказку по составлению пароля",
```

---

### 106. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ru_RU.json:27`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ru_RU.json` line 27 |
| **Finding** | Secret in the repository: MANDATORY_PASSWORD_REPEAT = Пожа******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     24 |   "TITLE_REGISTRATION": "Регистрация",
     25 |   "INVALID_EMAIL": "Эл. адрес неверен.",
     26 |   "SECURITY_ANSWER": "Ответ",
>    27 |   "MANDATORY_PASSWORD_REPEAT": "Пожалуйста, повторите свой пароль.",
     28 |   "INVALID_PASSWORD_LENGTH": "Длина пароля должна быть {{length}} символов.",
     29 |   "LABEL_PASSWORD_REPEAT": "Повторить пароль",
     30 |   "PASSWORDS_NOT_MATCHING": "Пароли не совпадают",
```

---

### 107. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ru_RU.json:98`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ru_RU.json` line 98 |
| **Finding** | Secret in the repository: MANDATORY_CURRENT_PASSWORD = Пожа******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     95 |   "OFFICIAL_MERCHANDISE_STORES_CUSTOMIZED": "Официальный магазин одежды, кружек, наклеек и наклеек проекта с открытым исходным кодом, стоящим за {{appname}}!",
     96 |   "DISCOUNT_APPLIED": "Ваша скидка {{discount}}% будет учтён при оформлении заказа.",
     97 |   "TITLE_CHANGE_PASSWORD": "Сменить пароль",
>    98 |   "MANDATORY_CURRENT_PASSWORD": "Пожалуйста, укажите ваш текущий пароль.",
     99 |   "MANDATORY_NEW_PASSWORD": "Пожалуйста, укажите ваш новый пароль.",
    100 |   "LABEL_CURRENT_PASSWORD": "Текущий пароль",
    101 |   "LABEL_NEW_PASSWORD": "Новый пароль",
```

---

### 108. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ru_RU.json:99`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ru_RU.json` line 99 |
| **Finding** | Secret in the repository: MANDATORY_NEW_PASSWORD = Пожа******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     96 |   "DISCOUNT_APPLIED": "Ваша скидка {{discount}}% будет учтён при оформлении заказа.",
     97 |   "TITLE_CHANGE_PASSWORD": "Сменить пароль",
     98 |   "MANDATORY_CURRENT_PASSWORD": "Пожалуйста, укажите ваш текущий пароль.",
>    99 |   "MANDATORY_NEW_PASSWORD": "Пожалуйста, укажите ваш новый пароль.",
    100 |   "LABEL_CURRENT_PASSWORD": "Текущий пароль",
    101 |   "LABEL_NEW_PASSWORD": "Новый пароль",
    102 |   "LABEL_REPEAT_NEW_PASSWORD": "Повторите новый пароль",
```

---

### 109. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/ru_RU.json:222`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/ru_RU.json` line 222 |
| **Finding** | Secret in the repository: LABEL_INITIAL_2FA_TOKEN = Изна*******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    219 |   "ACCOUNT": "Аккаунт",
    220 |   "TITLE_TWO_FACTOR_AUTH_CONFIG": "Конфигурация 2FA",
    221 |   "LABEL_CONFIRM_CURRENT_PASSWORD": "Подтвердите ваш текущий пароль",
>   222 |   "LABEL_INITIAL_2FA_TOKEN": "Изначальный токен от вашего аутентификатора",
    223 |   "INITIAL_CODE": "Начальный токен",
    224 |   "INITIAL_TOKEN_TOOLTIP": "Токен от аутентификатора должен иметь 6 цифр.",
    225 |   "2FA_ENTER_CODE_PLACEHOLDER": "Пожалуйста, введите ваш токен 2FA",
```

---

### 110. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/sv_SE.json:10`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/sv_SE.json` line 10 |
| **Finding** | Secret in the repository: LABEL_PASSWORD = Löse****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      7 |   "MANDATORY_EMAIL": "Du måste ange en e-postadress.",
      8 |   "MANDATORY_PASSWORD": "Du måste ange ett lösenord.",
      9 |   "LABEL_EMAIL": "E-post",
>    10 |   "LABEL_PASSWORD": "Lösenord",
     11 |   "SHOW_PASSWORD_ADVICE": "Visa lösenordstips",
     12 |   "LOWER_CASE_CRITERIA_MSG": "innehåller minst en liten bokstav",
     13 |   "UPPER_CASE_CRITERIA_MSG": "innehåller minst en stor bokstav",
```

---

### 111. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/sv_SE.json:28`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/sv_SE.json` line 28 |
| **Finding** | Secret in the repository: INVALID_PASSWORD_LENGTH = Löse******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     25 |   "INVALID_EMAIL": "E-postadressen är ogiltig.",
     26 |   "SECURITY_ANSWER": "Svar",
     27 |   "MANDATORY_PASSWORD_REPEAT": "Lösenorden matchar inte.",
>    28 |   "INVALID_PASSWORD_LENGTH": "Lösenordet måste vara {{length}} tecken.",
     29 |   "LABEL_PASSWORD_REPEAT": "Bekräfta Lösenord",
     30 |   "PASSWORDS_NOT_MATCHING": "Lösenorden matchar inte",
     31 |   "BTN_REGISTER": "Registrera",
```

---

### 112. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/sv_SE.json:29`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/sv_SE.json` line 29 |
| **Finding** | Secret in the repository: LABEL_PASSWORD_REPEAT = Bekr****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     26 |   "SECURITY_ANSWER": "Svar",
     27 |   "MANDATORY_PASSWORD_REPEAT": "Lösenorden matchar inte.",
     28 |   "INVALID_PASSWORD_LENGTH": "Lösenordet måste vara {{length}} tecken.",
>    29 |   "LABEL_PASSWORD_REPEAT": "Bekräfta Lösenord",
     30 |   "PASSWORDS_NOT_MATCHING": "Lösenorden matchar inte",
     31 |   "BTN_REGISTER": "Registrera",
     32 |   "CONFIRM_REGISTER": "Registreringen slutfördes korrekt. Du kan nu logga in.",
```

---

### 113. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/sv_SE.json:102`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/sv_SE.json` line 102 |
| **Finding** | Secret in the repository: LABEL_REPEAT_NEW_PASSWORD = Bekr****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     99 |   "MANDATORY_NEW_PASSWORD": "Ange ditt nya lösenord.",
    100 |   "LABEL_CURRENT_PASSWORD": "Nuvarande Lösenord",
    101 |   "LABEL_NEW_PASSWORD": "Nytt Lösenord",
>   102 |   "LABEL_REPEAT_NEW_PASSWORD": "Bekräfta Nytt Lösenord",
    103 |   "BTN_CHANGE": "Byt Lösenord",
    104 |   "LABEL_CAPTCHA": "CAPTCHA",
    105 |   "ENTER_CAPTCHA": "Ange CAPTCHA",
```

---

### 114. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/sv_SE.json:169`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/sv_SE.json` line 169 |
| **Finding** | Secret in the repository: TITLE_TOKENSALE = Toke************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    166 |   "LABEL_REVIEWS": "Omdömen",
    167 |   "LABEL_ADD_REVIEW_FOR_PRODUCT": "Lämna ett omdöme på denna produkt",
    168 |   "LABEL_NO_REVIEWS": "Inga omdömen",
>   169 |   "TITLE_TOKENSALE": "Token-utförsäljning",
    170 |   "SECTION_ICO": "Initial Coin Offering för <strong><i class='fab fa-bitcoin'></i> {{juicycoin}}</strong>",
    171 |   "ICO_FAQ": "Vanliga frågor om vår ICO",
    172 |   "SECTION_WHITEPAPER": "Faktablad",
```

---

### 115. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/sv_SE.json:188`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/sv_SE.json` line 188 |
| **Finding** | Secret in the repository: LABEL_TWO_FACTOR_AUTH_TOKEN = 2FA-*****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    185 |   "MANDATORY_ORDER_ID": "Vänligen ange ett ordernummer.",
    186 |   "BTN_SHOW_SOLVED": "Visa lösta",
    187 |   "TITLE_TWO_FACTOR_AUTH_ENTER": "Ange den 6-siffriga koden från din 2FA app",
>   188 |   "LABEL_TWO_FACTOR_AUTH_TOKEN": "2FA-token",
    189 |   "CONFIRM_2FA_SETUP": "Installationen av tvåfaktorsautentisering slutfördes korrekt.",
    190 |   "CONFIRM_2FA_DISABLE": "Tvåfaktorsautentisering har tagits bort.",
    191 |   "TITLE_MANAGE_PASSKEYS": "Hantera nycklar",
```

---

### 116. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/sv_SE.json:221`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/sv_SE.json` line 221 |
| **Finding** | Secret in the repository: LABEL_CONFIRM_CURRENT_PASSWORD = Bekr****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    218 |   "EXPORT_LABEL": "Format för export",
    219 |   "ACCOUNT": "Konto",
    220 |   "TITLE_TWO_FACTOR_AUTH_CONFIG": "2FA Konfiguration",
>   221 |   "LABEL_CONFIRM_CURRENT_PASSWORD": "Bekräfta ditt nuvarande lösenord",
    222 |   "LABEL_INITIAL_2FA_TOKEN": "Första kod från din autentiserare",
    223 |   "INITIAL_CODE": "Första kod",
    224 |   "INITIAL_TOKEN_TOOLTIP": "Koden som ska anges från autentiseraren måste ha 6 siffror.",
```

---

### 117. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:8`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 8 |
| **Finding** | Secret in the repository: MANDATORY_PASSWORD = โปรด************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      5 |   "NAV_COMPLAIN": "แจ้งปัญหา",
      6 |   "TITLE_LOGIN": "เข้าสู่ระบบ",
      7 |   "MANDATORY_EMAIL": "โปรดระบุอีเมล์",
>     8 |   "MANDATORY_PASSWORD": "โปรดระบุรหัสผ่าน",
      9 |   "LABEL_EMAIL": "อีเมล์",
     10 |   "LABEL_PASSWORD": "รหัสผ่าน",
     11 |   "SHOW_PASSWORD_ADVICE": "แสดงคำแนะนำรหัสผ่าน",
```

---

### 118. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:10`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 10 |
| **Finding** | Secret in the repository: LABEL_PASSWORD = รหัส****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      7 |   "MANDATORY_EMAIL": "โปรดระบุอีเมล์",
      8 |   "MANDATORY_PASSWORD": "โปรดระบุรหัสผ่าน",
      9 |   "LABEL_EMAIL": "อีเมล์",
>    10 |   "LABEL_PASSWORD": "รหัสผ่าน",
     11 |   "SHOW_PASSWORD_ADVICE": "แสดงคำแนะนำรหัสผ่าน",
     12 |   "LOWER_CASE_CRITERIA_MSG": "มีตัวอักษรภาษาอังกฤษเล็ก (a-z) อย่างน้อย 1 ตัว",
     13 |   "UPPER_CASE_CRITERIA_MSG": "มีตัวอักษรภาษาอังกฤษใหญ่ (A-Z) อย่างน้อย 1 ตัว",
```

---

### 119. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:11`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 11 |
| **Finding** | Secret in the repository: SHOW_PASSWORD_ADVICE = แสดง************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      8 |   "MANDATORY_PASSWORD": "โปรดระบุรหัสผ่าน",
      9 |   "LABEL_EMAIL": "อีเมล์",
     10 |   "LABEL_PASSWORD": "รหัสผ่าน",
>    11 |   "SHOW_PASSWORD_ADVICE": "แสดงคำแนะนำรหัสผ่าน",
     12 |   "LOWER_CASE_CRITERIA_MSG": "มีตัวอักษรภาษาอังกฤษเล็ก (a-z) อย่างน้อย 1 ตัว",
     13 |   "UPPER_CASE_CRITERIA_MSG": "มีตัวอักษรภาษาอังกฤษใหญ่ (A-Z) อย่างน้อย 1 ตัว",
     14 |   "DIGITS_CRITERIA_MSG": "มีตัวเลข (0-9) อย่างน้อย 1 ตัว",
```

---

### 120. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:27`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 27 |
| **Finding** | Secret in the repository: MANDATORY_PASSWORD_REPEAT = โปรด************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     24 |   "TITLE_REGISTRATION": "ลงทะเบียนผู้ใช้งาน",
     25 |   "INVALID_EMAIL": "อีเมล์ไม่ถูกต้อง",
     26 |   "SECURITY_ANSWER": "คำตอบ",
>    27 |   "MANDATORY_PASSWORD_REPEAT": "โปรดยืนยันรหัสผ่าน",
     28 |   "INVALID_PASSWORD_LENGTH": "รหัสผ่านต้องมีความยาวอย่างน้อย {{length}} ตัวอักษร",
     29 |   "LABEL_PASSWORD_REPEAT": "ยืนยันรหัสผ่าน",
     30 |   "PASSWORDS_NOT_MATCHING": "รหัสผ่านไม่ตรงกัน",
```

---

### 121. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:28`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 28 |
| **Finding** | Secret in the repository: INVALID_PASSWORD_LENGTH = รหัส************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     25 |   "INVALID_EMAIL": "อีเมล์ไม่ถูกต้อง",
     26 |   "SECURITY_ANSWER": "คำตอบ",
     27 |   "MANDATORY_PASSWORD_REPEAT": "โปรดยืนยันรหัสผ่าน",
>    28 |   "INVALID_PASSWORD_LENGTH": "รหัสผ่านต้องมีความยาวอย่างน้อย {{length}} ตัวอักษร",
     29 |   "LABEL_PASSWORD_REPEAT": "ยืนยันรหัสผ่าน",
     30 |   "PASSWORDS_NOT_MATCHING": "รหัสผ่านไม่ตรงกัน",
     31 |   "BTN_REGISTER": "ลงทะเบียน",
```

---

### 122. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:29`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 29 |
| **Finding** | Secret in the repository: LABEL_PASSWORD_REPEAT = ยืนย**********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     26 |   "SECURITY_ANSWER": "คำตอบ",
     27 |   "MANDATORY_PASSWORD_REPEAT": "โปรดยืนยันรหัสผ่าน",
     28 |   "INVALID_PASSWORD_LENGTH": "รหัสผ่านต้องมีความยาวอย่างน้อย {{length}} ตัวอักษร",
>    29 |   "LABEL_PASSWORD_REPEAT": "ยืนยันรหัสผ่าน",
     30 |   "PASSWORDS_NOT_MATCHING": "รหัสผ่านไม่ตรงกัน",
     31 |   "BTN_REGISTER": "ลงทะเบียน",
     32 |   "CONFIRM_REGISTER": "ลงทะเบียนเสร็จสิ้นแล้ว คุณสามารถเข้าสู่ระบบได้แล้ว",
```

---

### 123. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:30`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 30 |
| **Finding** | Secret in the repository: PASSWORDS_NOT_MATCHING = รหัส************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     27 |   "MANDATORY_PASSWORD_REPEAT": "โปรดยืนยันรหัสผ่าน",
     28 |   "INVALID_PASSWORD_LENGTH": "รหัสผ่านต้องมีความยาวอย่างน้อย {{length}} ตัวอักษร",
     29 |   "LABEL_PASSWORD_REPEAT": "ยืนยันรหัสผ่าน",
>    30 |   "PASSWORDS_NOT_MATCHING": "รหัสผ่านไม่ตรงกัน",
     31 |   "BTN_REGISTER": "ลงทะเบียน",
     32 |   "CONFIRM_REGISTER": "ลงทะเบียนเสร็จสิ้นแล้ว คุณสามารถเข้าสู่ระบบได้แล้ว",
     33 |   "TITLE_LOGOUT": "ออกจากระบบ",
```

---

### 124. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:97`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 97 |
| **Finding** | Secret in the repository: TITLE_CHANGE_PASSWORD = เปลี***********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     94 |   "OFFICIAL_MERCHANDISE_STORES": "ร้านค้าอย่างเป็นทางการสำหรับเสื้อ แก้ว และสติ๊กเกอร์ {{juiceshop}}",
     95 |   "OFFICIAL_MERCHANDISE_STORES_CUSTOMIZED": "Official stores for apparel, mugs and stickers of the open source project behind {{appname}}!",
     96 |   "DISCOUNT_APPLIED": "ส่วนลด {{discount}}% จะใช้ได้เมื่อถึงขั้นตอนจ่ายเงิน",
>    97 |   "TITLE_CHANGE_PASSWORD": "เปลี่ยนรหัสผ่าน",
     98 |   "MANDATORY_CURRENT_PASSWORD": "โปรดระบุรหัสผ่านปัจจุบัน",
     99 |   "MANDATORY_NEW_PASSWORD": "โปรดระบุรหัสผ่านใหม่",
    100 |   "LABEL_CURRENT_PASSWORD": "รหัสผ่านปัจจุบัน",
```

---

### 125. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:98`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 98 |
| **Finding** | Secret in the repository: MANDATORY_CURRENT_PASSWORD = โปรด************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     95 |   "OFFICIAL_MERCHANDISE_STORES_CUSTOMIZED": "Official stores for apparel, mugs and stickers of the open source project behind {{appname}}!",
     96 |   "DISCOUNT_APPLIED": "ส่วนลด {{discount}}% จะใช้ได้เมื่อถึงขั้นตอนจ่ายเงิน",
     97 |   "TITLE_CHANGE_PASSWORD": "เปลี่ยนรหัสผ่าน",
>    98 |   "MANDATORY_CURRENT_PASSWORD": "โปรดระบุรหัสผ่านปัจจุบัน",
     99 |   "MANDATORY_NEW_PASSWORD": "โปรดระบุรหัสผ่านใหม่",
    100 |   "LABEL_CURRENT_PASSWORD": "รหัสผ่านปัจจุบัน",
    101 |   "LABEL_NEW_PASSWORD": "รหัสผ่านใหม่",
```

---

### 126. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:99`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 99 |
| **Finding** | Secret in the repository: MANDATORY_NEW_PASSWORD = โปรด************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     96 |   "DISCOUNT_APPLIED": "ส่วนลด {{discount}}% จะใช้ได้เมื่อถึงขั้นตอนจ่ายเงิน",
     97 |   "TITLE_CHANGE_PASSWORD": "เปลี่ยนรหัสผ่าน",
     98 |   "MANDATORY_CURRENT_PASSWORD": "โปรดระบุรหัสผ่านปัจจุบัน",
>    99 |   "MANDATORY_NEW_PASSWORD": "โปรดระบุรหัสผ่านใหม่",
    100 |   "LABEL_CURRENT_PASSWORD": "รหัสผ่านปัจจุบัน",
    101 |   "LABEL_NEW_PASSWORD": "รหัสผ่านใหม่",
    102 |   "LABEL_REPEAT_NEW_PASSWORD": "ยืนยันรหัสผ่านใหม่",
```

---

### 127. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:100`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 100 |
| **Finding** | Secret in the repository: LABEL_CURRENT_PASSWORD = รหัส************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     97 |   "TITLE_CHANGE_PASSWORD": "เปลี่ยนรหัสผ่าน",
     98 |   "MANDATORY_CURRENT_PASSWORD": "โปรดระบุรหัสผ่านปัจจุบัน",
     99 |   "MANDATORY_NEW_PASSWORD": "โปรดระบุรหัสผ่านใหม่",
>   100 |   "LABEL_CURRENT_PASSWORD": "รหัสผ่านปัจจุบัน",
    101 |   "LABEL_NEW_PASSWORD": "รหัสผ่านใหม่",
    102 |   "LABEL_REPEAT_NEW_PASSWORD": "ยืนยันรหัสผ่านใหม่",
    103 |   "BTN_CHANGE": "แก้ไข",
```

---

### 128. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:101`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 101 |
| **Finding** | Secret in the repository: LABEL_NEW_PASSWORD = รหัส********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     98 |   "MANDATORY_CURRENT_PASSWORD": "โปรดระบุรหัสผ่านปัจจุบัน",
     99 |   "MANDATORY_NEW_PASSWORD": "โปรดระบุรหัสผ่านใหม่",
    100 |   "LABEL_CURRENT_PASSWORD": "รหัสผ่านปัจจุบัน",
>   101 |   "LABEL_NEW_PASSWORD": "รหัสผ่านใหม่",
    102 |   "LABEL_REPEAT_NEW_PASSWORD": "ยืนยันรหัสผ่านใหม่",
    103 |   "BTN_CHANGE": "แก้ไข",
    104 |   "LABEL_CAPTCHA": "CAPTCHA",
```

---

### 129. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:102`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 102 |
| **Finding** | Secret in the repository: LABEL_REPEAT_NEW_PASSWORD = ยืนย************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     99 |   "MANDATORY_NEW_PASSWORD": "โปรดระบุรหัสผ่านใหม่",
    100 |   "LABEL_CURRENT_PASSWORD": "รหัสผ่านปัจจุบัน",
    101 |   "LABEL_NEW_PASSWORD": "รหัสผ่านใหม่",
>   102 |   "LABEL_REPEAT_NEW_PASSWORD": "ยืนยันรหัสผ่านใหม่",
    103 |   "BTN_CHANGE": "แก้ไข",
    104 |   "LABEL_CAPTCHA": "CAPTCHA",
    105 |   "ENTER_CAPTCHA": "ป้อน CAPTCHA",
```

---

### 130. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:157`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 157 |
| **Finding** | Secret in the repository: FORGOT_PASSWORD = ลืมร********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    154 |   "CANNOT_BE_CHANGED_LATER": "ข้อมูลนี้ไม่สามารถเปลี่ยนแปลงได้ภายหลัง",
    155 |   "MANDATORY_SECURITY_QUESTION": "กรุณาตั้งคำถามเพื่อความปลอดภัย",
    156 |   "MANDATORY_SECURITY_ANSWER": "โปรดระบุคำตอบของคำถามเพื่อความปลอดภัย",
>   157 |   "FORGOT_PASSWORD": "ลืมรหัสผ่าน?",
    158 |   "TITLE_FORGOT_PASSWORD": "ลืมรหัสผ่าน",
    159 |   "NOTIFICATION_SERVER_STARTED": "เริ่มการทำงานเซิร์ฟเวอร์ใหม่",
    160 |   "AUTO_RESTORED_PROGRESS": "ข้อมูลการแฮกค์ที่ผ่านมาของคุณ ถูกกู้คืนแล้วโดยอัตโนมัติ",
```

---

### 131. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:158`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 158 |
| **Finding** | Secret in the repository: TITLE_FORGOT_PASSWORD = ลืมร*******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    155 |   "MANDATORY_SECURITY_QUESTION": "กรุณาตั้งคำถามเพื่อความปลอดภัย",
    156 |   "MANDATORY_SECURITY_ANSWER": "โปรดระบุคำตอบของคำถามเพื่อความปลอดภัย",
    157 |   "FORGOT_PASSWORD": "ลืมรหัสผ่าน?",
>   158 |   "TITLE_FORGOT_PASSWORD": "ลืมรหัสผ่าน",
    159 |   "NOTIFICATION_SERVER_STARTED": "เริ่มการทำงานเซิร์ฟเวอร์ใหม่",
    160 |   "AUTO_RESTORED_PROGRESS": "ข้อมูลการแฮกค์ที่ผ่านมาของคุณ ถูกกู้คืนแล้วโดยอัตโนมัติ",
    161 |   "AUTO_RESTORE_PROGRESS_FAILED": "การกู้คืนการแฮกค์ไม่สำเร็จ :  {{error}}",
```

---

### 132. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:169`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 169 |
| **Finding** | Secret in the repository: TITLE_TOKENSALE = โค้ด******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    166 |   "LABEL_REVIEWS": "รีวิว",
    167 |   "LABEL_ADD_REVIEW_FOR_PRODUCT": "เพิ่มรีวิวสำหรับสินค้านี้",
    168 |   "LABEL_NO_REVIEWS": "ไม่มีรีวิว",
>   169 |   "TITLE_TOKENSALE": "โค้ดส่วนลด",
    170 |   "SECTION_ICO": "Initial Coin Offering for <strong><i class='fab fa-bitcoin'></i> {{juicycoin}}</strong>",
    171 |   "ICO_FAQ": "คำถามพบบ่อยเกี่ยวกับผู้บริหารฝ่าย ICO",
    172 |   "SECTION_WHITEPAPER": "เอกสารไวท์เปเปอร์",
```

---

### 133. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:221`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 221 |
| **Finding** | Secret in the repository: LABEL_CONFIRM_CURRENT_PASSWORD = ยืนย************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    218 |   "EXPORT_LABEL": "รูปแบบการส่งออก",
    219 |   "ACCOUNT": "บัญชี",
    220 |   "TITLE_TWO_FACTOR_AUTH_CONFIG": "การตั้งค่า 2FA",
>   221 |   "LABEL_CONFIRM_CURRENT_PASSWORD": "ยืนยันรหัสผ่านปัจจุบันของคุณ",
    222 |   "LABEL_INITIAL_2FA_TOKEN": "Initial token from your authenticator",
    223 |   "INITIAL_CODE": "Initial Token",
    224 |   "INITIAL_TOKEN_TOOLTIP": "The token to be entered from the authenticator must have 6 digits.",
```

---

### 134. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:300`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 300 |
| **Finding** | Secret in the repository: SHOW_PWD_TOOLTIP = แสดง********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    297 |   "LABEL_RESULT": "ผลลัพธ์",
    298 |   "IP_ADDRESS": "หมายเลขไอพี",
    299 |   "WRITE_MESSAGE_PLACEHOLDER": "คุณอยากบอกอะไรเราหรือไม่ ?",
>   300 |   "SHOW_PWD_TOOLTIP": "แสดงรหัสผ่าน",
    301 |   "HIDE_PWD_TOOLTIP": "ซ่อนรหัสผ่าน",
    302 |   "DATA_EXPORT_HINT": "(Your data export will open in a new Browser window.)",
    303 |   "LABEL_SOLD_OUT": "สินค้าหมด",
```

---

### 135. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:301`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 301 |
| **Finding** | Secret in the repository: HIDE_PWD_TOOLTIP = ซ่อน********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    298 |   "IP_ADDRESS": "หมายเลขไอพี",
    299 |   "WRITE_MESSAGE_PLACEHOLDER": "คุณอยากบอกอะไรเราหรือไม่ ?",
    300 |   "SHOW_PWD_TOOLTIP": "แสดงรหัสผ่าน",
>   301 |   "HIDE_PWD_TOOLTIP": "ซ่อนรหัสผ่าน",
    302 |   "DATA_EXPORT_HINT": "(Your data export will open in a new Browser window.)",
    303 |   "LABEL_SOLD_OUT": "สินค้าหมด",
    304 |   "LABEL_ONLY_QUANTITY_LEFT": "เหลือเพียง {{quantity}}",
```

---

### 136. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/th_TH.json:353`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/th_TH.json` line 353 |
| **Finding** | Secret in the repository: PASSWORD_SUCCESSFULLY_CHANGED = เปลี************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    350 |   "ADDRESS_REMOVED": "ที่อยู่ของคุณได้ถูกเอาออกแล้ว",
    351 |   "ADDRESS_UPDATED": "ที่อยู่ในเมือง {{city}} ได้ถูกแก้ไขสำเร็จแล้ว",
    352 |   "ADDRESS_ADDED": "ที่อยู่ในเมือง {{city}} ได้ถูกเพิ่มในที่อยู่ของคุณแล้ว",
>   353 |   "PASSWORD_SUCCESSFULLY_CHANGED": "เปลี่ยนรหัสผ่านสำเร็จแล้ว",
    354 |   "CUSTOMER_SUPPORT_COMPLAINT_REPLY": "Customer support will get in touch with you soon! Your complaint reference is #{{ref}}",
    355 |   "FEEDBACK_FIVE_STAR_THANK_YOU": "ขอบคุณอย่างยิ่งสำหรับการรีวิว 5-ดาว ",
    356 |   "FEEDBACK_THANK_YOU": "ขอบคุณสำหรับคำติชมของคุณ!",
```

---

### 137. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/tlh_AA.json:11`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/tlh_AA.json` line 11 |
| **Finding** | Secret in the repository: SHOW_PASSWORD_ADVICE = pass******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      8 |   "MANDATORY_PASSWORD": "Please provide a password.",
      9 |   "LABEL_EMAIL": "SoQ",
     10 |   "LABEL_PASSWORD": "mu'wIj",
>    11 |   "SHOW_PASSWORD_ADVICE": "password\n",
     12 |   "LOWER_CASE_CRITERIA_MSG": "contains at least one lower character",
     13 |   "UPPER_CASE_CRITERIA_MSG": "contains at least one upper character",
     14 |   "DIGITS_CRITERIA_MSG": "contains at least one digit",
```

---

### 138. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/tr_TR.json:224`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/tr_TR.json` line 224 |
| **Finding** | Secret in the repository: INITIAL_TOKEN_TOOLTIP = Doğr**********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    221 |   "LABEL_CONFIRM_CURRENT_PASSWORD": "Parolanızı onaylayın",
    222 |   "LABEL_INITIAL_2FA_TOKEN": "Kimlik doğrulayıcınızdan ilk token",
    223 |   "INITIAL_CODE": "ilk Tokeni",
>   224 |   "INITIAL_TOKEN_TOOLTIP": "Doğrulayıcıdan girilecek kod 6 haneli olmalıdır.",
    225 |   "2FA_ENTER_CODE_PLACEHOLDER": "Lütfen 2FA tokeni giriniz",
    226 |   "INITIAL_CODE_PLACEHOLDER": "Lütfen ilk tokeni giriniz",
    227 |   "2FA_AUTH_SETUP_INSTRUCTIONS": "Hesabınızı ek bir adım ile güvenli hale getirin. Başlangıç icin TOTP'yi (örn. Google Authenticator) destekleyen bir kimlik doğrulayıcı ile QR kodunuzu tarayın.",
```

---

### 139. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_CN.json:27`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_CN.json` line 27 |
| **Finding** | Secret in the repository: MANDATORY_PASSWORD_REPEAT = 请再次输******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     24 |   "TITLE_REGISTRATION": "新用户注册",
     25 |   "INVALID_EMAIL": "电子邮件地址无效",
     26 |   "SECURITY_ANSWER": "答案",
>    27 |   "MANDATORY_PASSWORD_REPEAT": "请再次输入你的密码。",
     28 |   "INVALID_PASSWORD_LENGTH": "密码至少{{length}} 个字符",
     29 |   "LABEL_PASSWORD_REPEAT": "重复输入密码",
     30 |   "PASSWORDS_NOT_MATCHING": "密码不匹配",
```

---

### 140. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_CN.json:28`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_CN.json` line 28 |
| **Finding** | Secret in the repository: INVALID_PASSWORD_LENGTH = 密码至少********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     25 |   "INVALID_EMAIL": "电子邮件地址无效",
     26 |   "SECURITY_ANSWER": "答案",
     27 |   "MANDATORY_PASSWORD_REPEAT": "请再次输入你的密码。",
>    28 |   "INVALID_PASSWORD_LENGTH": "密码至少{{length}} 个字符",
     29 |   "LABEL_PASSWORD_REPEAT": "重复输入密码",
     30 |   "PASSWORDS_NOT_MATCHING": "密码不匹配",
     31 |   "BTN_REGISTER": "注册",
```

---

### 141. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_CN.json:98`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_CN.json` line 98 |
| **Finding** | Secret in the repository: MANDATORY_CURRENT_PASSWORD = 请输入您*****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     95 |   "OFFICIAL_MERCHANDISE_STORES_CUSTOMIZED": "{{appname}} 背后开源项目的服装、 杯子、 贴纸 官方商店！",
     96 |   "DISCOUNT_APPLIED": "在结帐时，将应用您的 {{discount}}%的折扣",
     97 |   "TITLE_CHANGE_PASSWORD": "更改密码",
>    98 |   "MANDATORY_CURRENT_PASSWORD": "请输入您目前的密码",
     99 |   "MANDATORY_NEW_PASSWORD": "请提供一个新密码",
    100 |   "LABEL_CURRENT_PASSWORD": "当前密码",
    101 |   "LABEL_NEW_PASSWORD": "新密码",
```

---

### 142. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_CN.json:99`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_CN.json` line 99 |
| **Finding** | Secret in the repository: MANDATORY_NEW_PASSWORD = 请提供一****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     96 |   "DISCOUNT_APPLIED": "在结帐时，将应用您的 {{discount}}%的折扣",
     97 |   "TITLE_CHANGE_PASSWORD": "更改密码",
     98 |   "MANDATORY_CURRENT_PASSWORD": "请输入您目前的密码",
>    99 |   "MANDATORY_NEW_PASSWORD": "请提供一个新密码",
    100 |   "LABEL_CURRENT_PASSWORD": "当前密码",
    101 |   "LABEL_NEW_PASSWORD": "新密码",
    102 |   "LABEL_REPEAT_NEW_PASSWORD": "重新输入新密码",
```

---

### 143. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_CN.json:200`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_CN.json` line 200 |
| **Finding** | Secret in the repository: INVALID_TWO_FACTOR_AUTH_TOKEN = 该验证码******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    197 |   "PASSKEY_ADDED_ON": "添加于 {{date}}",
    198 |   "CONFIRM_PASSKEY_ADDED": "您的通行密钥已被添加。",
    199 |   "CONFIRM_PASSKEY_REMOVED": "您的通行密钥已被移除。",
>   200 |   "INVALID_TWO_FACTOR_AUTH_TOKEN": "该验证码似乎是无效的",
    201 |   "UNAUTHORIZED_PAGE_ACCESS_ERROR": "您无权访问此页。",
    202 |   "TITLE_PRIVACY_POLICY": "隐私策略",
    203 |   "TITLE_TWO_FACTOR_AUTHENTICATION": "两步验证",
```

---

### 144. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_CN.json:222`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_CN.json` line 222 |
| **Finding** | Secret in the repository: LABEL_INITIAL_2FA_TOKEN = 从你的验*******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    219 |   "ACCOUNT": "账户",
    220 |   "TITLE_TWO_FACTOR_AUTH_CONFIG": "两步验证",
    221 |   "LABEL_CONFIRM_CURRENT_PASSWORD": "确认当前密码",
>   222 |   "LABEL_INITIAL_2FA_TOKEN": "从你的验证中初始化令牌",
    223 |   "INITIAL_CODE": "初始化令牌",
    224 |   "INITIAL_TOKEN_TOOLTIP": "输入的令牌需要有6位数字。",
    225 |   "2FA_ENTER_CODE_PLACEHOLDER": "请输入您的两步验证令牌。",
```

---

### 145. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_CN.json:224`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_CN.json` line 224 |
| **Finding** | Secret in the repository: INITIAL_TOKEN_TOOLTIP = 输入的令*********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    221 |   "LABEL_CONFIRM_CURRENT_PASSWORD": "确认当前密码",
    222 |   "LABEL_INITIAL_2FA_TOKEN": "从你的验证中初始化令牌",
    223 |   "INITIAL_CODE": "初始化令牌",
>   224 |   "INITIAL_TOKEN_TOOLTIP": "输入的令牌需要有6位数字。",
    225 |   "2FA_ENTER_CODE_PLACEHOLDER": "请输入您的两步验证令牌。",
    226 |   "INITIAL_CODE_PLACEHOLDER": "请输入你的初始化令牌",
    227 |   "2FA_AUTH_SETUP_INSTRUCTIONS": "为你的账户添加额外安全保障。扫描二维码进入一个支持TOTP (例如 Google Authenticator) 的应用吧。",
```

---

### 146. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_CN.json:353`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_CN.json` line 353 |
| **Finding** | Secret in the repository: PASSWORD_SUCCESSFULLY_CHANGED = 您的密码****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    350 |   "ADDRESS_REMOVED": "您的地址已被移除。",
    351 |   "ADDRESS_UPDATED": "{{city}} 中的地址已成功更新。",
    352 |   "ADDRESS_ADDED": "{{city}} 的地址已被成功加入你的地址簿。",
>   353 |   "PASSWORD_SUCCESSFULLY_CHANGED": "您的密码已更改。",
    354 |   "CUSTOMER_SUPPORT_COMPLAINT_REPLY": "客户支持人员将很快与您联系！您的反馈编号是#{{ref}}",
    355 |   "FEEDBACK_FIVE_STAR_THANK_YOU": "非常感谢您惊喜的5星反馈！",
    356 |   "FEEDBACK_THANK_YOU": "感谢您的反馈。",
```

---

### 147. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_HK.json:27`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_HK.json` line 27 |
| **Finding** | Secret in the repository: MANDATORY_PASSWORD_REPEAT = 請再次輸******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     24 |   "TITLE_REGISTRATION": "新用戶註冊",
     25 |   "INVALID_EMAIL": "電子郵件地址無效。",
     26 |   "SECURITY_ANSWER": "Answer",
>    27 |   "MANDATORY_PASSWORD_REPEAT": "請再次輸入你的密碼。",
     28 |   "INVALID_PASSWORD_LENGTH": "密碼必須是{{length}} 字符長。",
     29 |   "LABEL_PASSWORD_REPEAT": "重複輸入密碼",
     30 |   "PASSWORDS_NOT_MATCHING": "Passwords do not match",
```

---

### 148. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_HK.json:28`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_HK.json` line 28 |
| **Finding** | Secret in the repository: INVALID_PASSWORD_LENGTH = 密碼必須*********. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     25 |   "INVALID_EMAIL": "電子郵件地址無效。",
     26 |   "SECURITY_ANSWER": "Answer",
     27 |   "MANDATORY_PASSWORD_REPEAT": "請再次輸入你的密碼。",
>    28 |   "INVALID_PASSWORD_LENGTH": "密碼必須是{{length}} 字符長。",
     29 |   "LABEL_PASSWORD_REPEAT": "重複輸入密碼",
     30 |   "PASSWORDS_NOT_MATCHING": "Passwords do not match",
     31 |   "BTN_REGISTER": "註冊",
```

---

### 149. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_HK.json:98`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_HK.json` line 98 |
| **Finding** | Secret in the repository: MANDATORY_CURRENT_PASSWORD = 請輸入您*****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     95 |   "OFFICIAL_MERCHANDISE_STORES_CUSTOMIZED": "{{appname}} 背後開源項目的服裝、 杯子、 貼紙的官方網站！",
     96 |   "DISCOUNT_APPLIED": "在結帳時，將使用您的 {{discount}}%的折扣",
     97 |   "TITLE_CHANGE_PASSWORD": "更改密碼",
>    98 |   "MANDATORY_CURRENT_PASSWORD": "請輸入您現有密碼。",
     99 |   "MANDATORY_NEW_PASSWORD": "請輸入您的新密碼。",
    100 |   "LABEL_CURRENT_PASSWORD": "現有密碼",
    101 |   "LABEL_NEW_PASSWORD": "新密碼",
```

---

### 150. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_HK.json:99`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_HK.json` line 99 |
| **Finding** | Secret in the repository: MANDATORY_NEW_PASSWORD = 請輸入您*****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     96 |   "DISCOUNT_APPLIED": "在結帳時，將使用您的 {{discount}}%的折扣",
     97 |   "TITLE_CHANGE_PASSWORD": "更改密碼",
     98 |   "MANDATORY_CURRENT_PASSWORD": "請輸入您現有密碼。",
>    99 |   "MANDATORY_NEW_PASSWORD": "請輸入您的新密碼。",
    100 |   "LABEL_CURRENT_PASSWORD": "現有密碼",
    101 |   "LABEL_NEW_PASSWORD": "新密碼",
    102 |   "LABEL_REPEAT_NEW_PASSWORD": "重新輸入新密碼",
```

---

### 151. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_TW.json:8`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_TW.json` line 8 |
| **Finding** | Secret in the repository: MANDATORY_PASSWORD = 請提供新****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      5 |   "NAV_COMPLAIN": "投訴",
      6 |   "TITLE_LOGIN": "登入",
      7 |   "MANDATORY_EMAIL": "請提供正確的電子信箱",
>     8 |   "MANDATORY_PASSWORD": "請提供新的密碼.",
      9 |   "LABEL_EMAIL": "電子郵件",
     10 |   "LABEL_PASSWORD": "密碼",
     11 |   "SHOW_PASSWORD_ADVICE": "顯示密碼建議",
```

---

### 152. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_TW.json:27`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_TW.json` line 27 |
| **Finding** | Secret in the repository: MANDATORY_PASSWORD_REPEAT = 請再次輸*****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     24 |   "TITLE_REGISTRATION": "使用者註冊",
     25 |   "INVALID_EMAIL": "電子郵件地址無效",
     26 |   "SECURITY_ANSWER": "答案",
>    27 |   "MANDATORY_PASSWORD_REPEAT": "請再次輸入您的密碼",
     28 |   "INVALID_PASSWORD_LENGTH": "密碼必須至少為 {{length}} 個字元",
     29 |   "LABEL_PASSWORD_REPEAT": "重複輸入密碼",
     30 |   "PASSWORDS_NOT_MATCHING": "密碼不符",
```

---

### 153. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_TW.json:98`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_TW.json` line 98 |
| **Finding** | Secret in the repository: MANDATORY_CURRENT_PASSWORD = 請提供你******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     95 |   "OFFICIAL_MERCHANDISE_STORES_CUSTOMIZED": "在{{appname}}開源專案中衣物、馬克杯和貼紙的官方商店！",
     96 |   "DISCOUNT_APPLIED": "結帳時將為您折抵{{discount}}%折扣。",
     97 |   "TITLE_CHANGE_PASSWORD": "變更密碼",
>    98 |   "MANDATORY_CURRENT_PASSWORD": "請提供你現在的密碼.",
     99 |   "MANDATORY_NEW_PASSWORD": "請提供新的密碼.",
    100 |   "LABEL_CURRENT_PASSWORD": "目前的密碼",
    101 |   "LABEL_NEW_PASSWORD": "新密碼",
```

---

### 154. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_TW.json:99`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_TW.json` line 99 |
| **Finding** | Secret in the repository: MANDATORY_NEW_PASSWORD = 請提供新****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     96 |   "DISCOUNT_APPLIED": "結帳時將為您折抵{{discount}}%折扣。",
     97 |   "TITLE_CHANGE_PASSWORD": "變更密碼",
     98 |   "MANDATORY_CURRENT_PASSWORD": "請提供你現在的密碼.",
>    99 |   "MANDATORY_NEW_PASSWORD": "請提供新的密碼.",
    100 |   "LABEL_CURRENT_PASSWORD": "目前的密碼",
    101 |   "LABEL_NEW_PASSWORD": "新密碼",
    102 |   "LABEL_REPEAT_NEW_PASSWORD": "請再輸入新的密碼",
```

---

### 155. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_TW.json:102`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_TW.json` line 102 |
| **Finding** | Secret in the repository: LABEL_REPEAT_NEW_PASSWORD = 請再輸入****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     99 |   "MANDATORY_NEW_PASSWORD": "請提供新的密碼.",
    100 |   "LABEL_CURRENT_PASSWORD": "目前的密碼",
    101 |   "LABEL_NEW_PASSWORD": "新密碼",
>   102 |   "LABEL_REPEAT_NEW_PASSWORD": "請再輸入新的密碼",
    103 |   "BTN_CHANGE": "變更",
    104 |   "LABEL_CAPTCHA": "驗證碼",
    105 |   "ENTER_CAPTCHA": "輸入CAPTCHA",
```

---

### 156. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_TW.json:221`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_TW.json` line 221 |
| **Finding** | Secret in the repository: LABEL_CONFIRM_CURRENT_PASSWORD = 確認您現****. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    218 |   "EXPORT_LABEL": "匯出格式",
    219 |   "ACCOUNT": "帳號",
    220 |   "TITLE_TWO_FACTOR_AUTH_CONFIG": "2FA設定",
>   221 |   "LABEL_CONFIRM_CURRENT_PASSWORD": "確認您現在的密碼",
    222 |   "LABEL_INITIAL_2FA_TOKEN": "從authenticator送出的初始驗證碼",
    223 |   "INITIAL_CODE": "初始驗證碼",
    224 |   "INITIAL_TOKEN_TOOLTIP": "從authenticator輸入的驗證碼必須有6個字元",
```

---

### 157. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_TW.json:222`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_TW.json` line 222 |
| **Finding** | Secret in the repository: LABEL_INITIAL_2FA_TOKEN = 從aut************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    219 |   "ACCOUNT": "帳號",
    220 |   "TITLE_TWO_FACTOR_AUTH_CONFIG": "2FA設定",
    221 |   "LABEL_CONFIRM_CURRENT_PASSWORD": "確認您現在的密碼",
>   222 |   "LABEL_INITIAL_2FA_TOKEN": "從authenticator送出的初始驗證碼",
    223 |   "INITIAL_CODE": "初始驗證碼",
    224 |   "INITIAL_TOKEN_TOOLTIP": "從authenticator輸入的驗證碼必須有6個字元",
    225 |   "2FA_ENTER_CODE_PLACEHOLDER": "請輸入你的2FA驗證碼",
```

---

### 158. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_TW.json:224`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_TW.json` line 224 |
| **Finding** | Secret in the repository: INITIAL_TOKEN_TOOLTIP = 從aut************. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    221 |   "LABEL_CONFIRM_CURRENT_PASSWORD": "確認您現在的密碼",
    222 |   "LABEL_INITIAL_2FA_TOKEN": "從authenticator送出的初始驗證碼",
    223 |   "INITIAL_CODE": "初始驗證碼",
>   224 |   "INITIAL_TOKEN_TOOLTIP": "從authenticator輸入的驗證碼必須有6個字元",
    225 |   "2FA_ENTER_CODE_PLACEHOLDER": "請輸入你的2FA驗證碼",
    226 |   "INITIAL_CODE_PLACEHOLDER": "請輸入你的初始驗證碼",
    227 |   "2FA_AUTH_SETUP_INSTRUCTIONS": "透過額外的因素來強化你的帳號。掃描QR code來啟用支援TOTP (e.g. Google Authenticator)的app",
```

---

### 159. 🟧 HIGH — Hard-coded credentials
**`frontend/src/assets/i18n/zh_TW.json:353`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/assets/i18n/zh_TW.json` line 353 |
| **Finding** | Secret in the repository: PASSWORD_SUCCESSFULLY_CHANGED = 你的密碼******. Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    350 |   "ADDRESS_REMOVED": "已刪除您的地址",
    351 |   "ADDRESS_UPDATED": "已完成位於{{city}}的地址更新",
    352 |   "ADDRESS_ADDED": "已新增位於{{city}}的地址到您的資料中",
>   353 |   "PASSWORD_SUCCESSFULLY_CHANGED": "你的密碼已變更成功。",
    354 |   "CUSTOMER_SUPPORT_COMPLAINT_REPLY": "您的申訴編號是{{ref}}，客戶服務將儘快與您聯絡。",
    355 |   "FEEDBACK_FIVE_STAR_THANK_YOU": "感謝你的五星評價!",
    356 |   "FEEDBACK_THANK_YOU": "非常感謝您的意見回饋。",
```

---

### 160. 🟧 HIGH — Hard-coded credentials
**`infrastructure/terraform/networking.tf:171`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `infrastructure/terraform/networking.tf` line 171 |
| **Finding** | Secret in the repository: Private key (----************). Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    168 | resource "aws_iam_server_certificate" "juice_shop_tls" {
    169 |   name             = "${var.project_name}-tls-cert"
    170 |   certificate_body = file("${path.module}/certs/server.crt")
>   171 |   private_key      = "-----BEGIN RSA PRIVATE KEY-----\nMIICXAIBAAKBgQDNwqLEe9wgTXCbC7+RPdDbBbeqjdbs4kOPOIGzqLpXvJXlxxW8\niMz0EaM4BKUqYsIa+ndv3NAn2RxCd5ubVdJJcX43zO6Ko0TFEZx/65gY3BE0O6sy\nCEmUP4qbSd6exou/F+WTISzbQ5FBVPVmhnYhG/kpwt/cIxK5iUn5hm+4tQIDAQAB\nAoGBAI+8xiPoOrA+KMnG/T4jJsG6TsHQcDHvJi7o1IKC/hnIXha0atTX5AUkRRce\n95qSfvKFweXdJXSQ0JMGJyfuXgU6dI0TcseFRfewXAa/ssxAC+iUVR6KUMh1PE2w\nXLitfeI6JLvVtrBYswm2I7CtY0q8n5AGimHWVXJPLfGV7m0BAkEA+fqFt2LXbLty\ng6wZyxMA/cnmt5Nt3U2dAu77MzFJvibANUNHE4HPLZxjGNXN+a6m0K6TD4kDdh5H\nfUYLWWRBYQJBANK3carmulBwqzcDBjsJ0YrIONBpCAsXxk8idXb8jL9aNIg15Wum\nm2enqqObahDHB5jnGOLmbasizvSVqypfM9UCQCQl8xIqy+YgURXzXCN+kwUgHinr\nutZms87Jyi+D8Br8NY0+Nlf+zHvXAomD2W5CsEK7C+8SLBr3k/TsnRWHJuECQHFE\n9RA2OP8WoaLPuGCyFXaxzICThSRZYluVnWkZtxsBhW2W8z1b8PvWUE7kMy7Tnkze\nJS2LSnaNHoyxi7IaPQUCQCwWU4U+v4lD7uYBw00Ga/xt+7+UqFPlPVdz1yyr4q24\nZxaw0LgmuEvgU5dycq8N7JxjTubX0MIRR+G9fmDBBl8=\n-----END RSA PRIVATE KEY-----" # vuln-code-snippet vuln-line iacLeakedKeyChallenge
    172 | 
    173 |   lifecycle {
    174 |     create_before_destroy = true
```

---

### 161. 🟧 HIGH — Hard-coded credentials
**`lib/insecurity.ts:21`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `lib/insecurity.ts` line 21 |
| **Finding** | Secret in the repository: Private key (----************). Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     18 | import * as z85 from 'z85'
     19 | 
     20 | export const publicKey = fs ? fs.readFileSync('encryptionkeys/jwt.pub', 'utf8') : 'placeholder-public-key'
>    21 | const privateKey = '-----BEGIN RSA PRIVATE KEY-----\r\nMIICXAIBAAKBgQDNwqLEe9wgTXCbC7+RPdDbBbeqjdbs4kOPOIGzqLpXvJXlxxW8iMz0EaM4BKUqYsIa+ndv3NAn2RxCd5ubVdJJcX43zO6Ko0TFEZx/65gY3BE0O6syCEmUP4qbSd6exou/F+WTISzbQ5FBVPVmhnYhG/kpwt/cIxK5iUn5hm+4tQIDAQABAoGBAI+8xiPoOrA+KMnG/T4jJsG6TsHQcDHvJi7o1IKC/hnIXha0atTX5AUkRRce95qSfvKFweXdJXSQ0JMGJyfuXgU6dI0TcseFRfewXAa/ssxAC+iUVR6KUMh1PE2wXLitfeI6JLvVtrBYswm2I7CtY0q8n5AGimHWVXJPLfGV7m0BAkEA+fqFt2LXbLtyg6wZyxMA/cnmt5Nt3U2dAu77MzFJvibANUNHE4HPLZxjGNXN+a6m0K6TD4kDdh5HfUYLWWRBYQJBANK3carmulBwqzcDBjsJ0YrIONBpCAsXxk8idXb8jL9aNIg15Wumm2enqqObahDHB5jnGOLmbasizvSVqypfM9UCQCQl8xIqy+YgURXzXCN+kwUgHinrutZms87Jyi+D8Br8NY0+Nlf+zHvXAomD2W5CsEK7C+8SLBr3k/TsnRWHJuECQHFE9RA2OP8WoaLPuGCyFXaxzICThSRZYluVnWkZtxsBhW2W8z1b8PvWUE7kMy7TnkzeJS2LSnaNHoyxi7IaPQUCQCwWU4U+v4lD7uYBw00Ga/xt+7+UqFPlPVdz1yyr4q24Zxaw0LgmuEvgU5dycq8N7JxjTubX0MIRR+G9fmDBBl8=\r\n-----END RSA PRIVATE KEY-----'
     22 | 
     23 | interface ResponseWithUser {
     24 |   status?: string
```

---

### 162. 🟧 HIGH — Hard-coded credentials
**`terraform/networking.tf:171`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `terraform/networking.tf` line 171 |
| **Finding** | Secret in the repository: Private key (----************). Remove it, rotate it, and load it from a secret store or environment variable. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    168 | resource "aws_iam_server_certificate" "juice_shop_tls" {
    169 |   name             = "${var.project_name}-tls-cert"
    170 |   certificate_body = file("${path.module}/certs/server.crt")
>   171 |   private_key      = "-----BEGIN RSA PRIVATE KEY-----\nMIICXAIBAAKBgQDNwqLEe9wgTXCbC7+RPdDbBbeqjdbs4kOPOIGzqLpXvJXlxxW8\niMz0EaM4BKUqYsIa+ndv3NAn2RxCd5ubVdJJcX43zO6Ko0TFEZx/65gY3BE0O6sy\nCEmUP4qbSd6exou/F+WTISzbQ5FBVPVmhnYhG/kpwt/cIxK5iUn5hm+4tQIDAQAB\nAoGBAI+8xiPoOrA+KMnG/T4jJsG6TsHQcDHvJi7o1IKC/hnIXha0atTX5AUkRRce\n95qSfvKFweXdJXSQ0JMGJyfuXgU6dI0TcseFRfewXAa/ssxAC+iUVR6KUMh1PE2w\nXLitfeI6JLvVtrBYswm2I7CtY0q8n5AGimHWVXJPLfGV7m0BAkEA+fqFt2LXbLty\ng6wZyxMA/cnmt5Nt3U2dAu77MzFJvibANUNHE4HPLZxjGNXN+a6m0K6TD4kDdh5H\nfUYLWWRBYQJBANK3carmulBwqzcDBjsJ0YrIONBpCAsXxk8idXb8jL9aNIg15Wum\nm2enqqObahDHB5jnGOLmbasizvSVqypfM9UCQCQl8xIqy+YgURXzXCN+kwUgHinr\nutZms87Jyi+D8Br8NY0+Nlf+zHvXAomD2W5CsEK7C+8SLBr3k/TsnRWHJuECQHFE\n9RA2OP8WoaLPuGCyFXaxzICThSRZYluVnWkZtxsBhW2W8z1b8PvWUE7kMy7Tnkze\nJS2LSnaNHoyxi7IaPQUCQCwWU4U+v4lD7uYBw00Ga/xt+7+UqFPlPVdz1yyr4q24\nZxaw0LgmuEvgU5dycq8N7JxjTubX0MIRR+G9fmDBBl8=\n-----END RSA PRIVATE KEY-----" # vuln-code-snippet vuln-line iacLeakedKeyChallenge
    172 | 
    173 |   lifecycle {
    174 |     create_before_destroy = true
```

---

### 163. 🟧 HIGH — Hard-coded credentials
**`test/api/user.test.ts:280`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `test/api/user.test.ts` line 280 |
| **Finding** | Secret in the repository: JSON Web Token (eyJh************). Remove it, rotate it, and load it from a secret store or environment variable. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    277 |   void it('GET who-am-i request returns nothing on expired auth token', async () => {
    278 |     const res = await request(app)
    279 |       .get('/rest/user/whoami')
>   280 |       .set({ Authorization: 'eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdGF0dXMiOiJzdWNjZXNzIiwiZGF0YSI6eyJpZCI6MSwidXNlcm5hbWUiOiIiLCJlbWFpbCI6ImFkbWluQGp1aWNlLXNoLm9wIiwicGFzc3dvcmQiOiIwMTkyMDIzYTdiYmQ3MzI1MDUxNmYwNjlkZjE4YjUwMCIsInJvbGUiOiJhZG1pbiIsImxhc3RMb2dpbklwIjoiMC4wLjAuMCIsInByb2ZpbGVJbWFnZSI6ImRlZmF1bHQuc3ZnIiwidG90cFNlY3JldCI6IiIsImlzQWN0aXZlIjp0cnVlLCJjcmVhdGVkQXQiOiIyMDE5LTA4LTE5IDE1OjU2OjE1LjYyOSArMDA6MDAiLCJ1cGRhdGVkQXQiOiIyMDE5LTA4LTE5IDE1OjU2OjE1LjYyOSArMDA6MDAiLCJkZWxldGVkQXQiOm51bGx9LCJpYXQiOjE1NjYyMzAyMjQsImV4cCI6MTU2NjI0ODIyNH0.FL0kkcInY5sDMGKeLHfEOYDTQd3BjR6_mK7Tcm_RH6iCLotTSRRoRxHpLkbtIQKqBFIt14J4BpLapkzG7ppRWcEley5nego-4iFOmXQvCBz5ISS3HdtM0saJnOe0agyVUen3huFp4F2UCth_y2ScjMn_4AgW66cz8NSFPRVpC8g' })
    281 |     assert.equal(res.status, 200)
    282 |     assert.ok(res.headers['content-type']?.includes('application/json'))
    283 |     assert.deepEqual(res.body.user, {})
```

---

### 164. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/forgedJwt.spec.ts:22`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `test/cypress/e2e/forgedJwt.spec.ts` line 22 |
| **Finding** | Secret in the repository: JSON Web Token (eyJ0************). Remove it, rotate it, and load it from a secret store or environment variable. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     19 |           cy.window().then(() => {
     20 |             localStorage.setItem(
     21 |               'token',
>    22 |               'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJkYXRhIjp7ImVtYWlsIjoicnNhX2xvcmRAanVpY2Utc2gub3AifSwiaWF0IjoxNTgzMDM3NzExfQ.gShXDT5TrE5736mpIbfVDEcQbLfteJaQUG7Z0PH8Xc8'
     23 |             )
     24 |           })
     25 |           cy.visit('/#/')
```

---

### 165. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/forgedJwt.spec.ts:38`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `test/cypress/e2e/forgedJwt.spec.ts` line 38 |
| **Finding** | Secret in the repository: JSON Web Token (eyJ0************). Remove it, rotate it, and load it from a secret store or environment variable. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     35 |       cy.window().then(() => {
     36 |         localStorage.setItem(
     37 |           'token',
>    38 |           'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJkYXRhIjp7ImVtYWlsIjoiY2xvdWQtYWRtaW5AanVpY2Utc2gub3AifSwiaWF0IjoxNzgzNTg3MDc1fQ.o1ghEUyLemmv982A2CW_w_RLh9FDYOx1GxU-_GeyEwfO8vBKIa-Ubh1bmdmP_WmySrekzy_0zfII-wjmj_e_6hKvZz0IDR_EyfDjCmYVzu8YdgQSNNZXu3_kLdXEKjJirXU5bPUdUIiR2GoMcOAXQouna3RAn4rkR90rDJeNblU'
     39 |         )
     40 |       })
     41 |       cy.visit('/#/')
```

---

### 166. 🟧 HIGH — Hard-coded credentials
**`test/server/currentUser.unit.test.ts:40`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `test/server/currentUser.unit.test.ts` line 40 |
| **Finding** | Secret in the repository: JSON Web Token (eyJ0************). Remove it, rotate it, and load it from a secret store or environment variable. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     37 |   })
     38 | 
     39 |   void it('should return ID and email of user belonging to cookie from the request', () => {
>    40 |     req.cookies.token = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJkYXRhIjp7ImlkIjoxLCJlbWFpbCI6ImFkbWluQGp1aWNlLXNoLm9wIiwibGFzdExvZ2luSXAiOiIwLjAuMC4wIiwicHJvZmlsZUltYWdlIjoiZGVmYXVsdC5zdmcifSwiaWF0IjoxNTgyMjIyMzY0fQ.CHiFQieZudYlrd1o8Ih-Izv7XY_WZupt8Our-CP9HqsczyEKqrWC7wWguOgVuSGDN_S3mP4FyuEFN8l60aAhVsUbqzFetvJkFwe5nKVhc9dHuen6cujQLMcTlHLKassOSDP41Q-MkKWcUOQu0xUkTMfEq2hPMHpMosDb4benzH0'
     41 |     req.query.callback = undefined
     42 |     authenticatedUsers.put(
     43 |       'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJkYXRhIjp7ImlkIjoxLCJlbWFpbCI6ImFkbWluQGp1aWNlLXNoLm9wIiwibGFzdExvZ2luSXAiOiIwLjAuMC4wIiwicHJvZmlsZUltYWdlIjoiZGVmYXVsdC5zdmcifSwiaWF0IjoxNTgyMjIyMzY0fQ.CHiFQieZudYlrd1o8Ih-Izv7XY_WZupt8Our-CP9HqsczyEKqrWC7wWguOgVuSGDN_S3mP4FyuEFN8l60aAhVsUbqzFetvJkFwe5nKVhc9dHuen6cujQLMcTlHLKassOSDP41Q-MkKWcUOQu0xUkTMfEq2hPMHpMosDb4benzH0',
```

---

### 167. 🟧 HIGH — Hard-coded credentials
**`test/server/currentUser.unit.test.ts:43`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `test/server/currentUser.unit.test.ts` line 43 |
| **Finding** | Secret in the repository: JSON Web Token (eyJ0************). Remove it, rotate it, and load it from a secret store or environment variable. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     40 |     req.cookies.token = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJkYXRhIjp7ImlkIjoxLCJlbWFpbCI6ImFkbWluQGp1aWNlLXNoLm9wIiwibGFzdExvZ2luSXAiOiIwLjAuMC4wIiwicHJvZmlsZUltYWdlIjoiZGVmYXVsdC5zdmcifSwiaWF0IjoxNTgyMjIyMzY0fQ.CHiFQieZudYlrd1o8Ih-Izv7XY_WZupt8Our-CP9HqsczyEKqrWC7wWguOgVuSGDN_S3mP4FyuEFN8l60aAhVsUbqzFetvJkFwe5nKVhc9dHuen6cujQLMcTlHLKassOSDP41Q-MkKWcUOQu0xUkTMfEq2hPMHpMosDb4benzH0'
     41 |     req.query.callback = undefined
     42 |     authenticatedUsers.put(
>    43 |       'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJkYXRhIjp7ImlkIjoxLCJlbWFpbCI6ImFkbWluQGp1aWNlLXNoLm9wIiwibGFzdExvZ2luSXAiOiIwLjAuMC4wIiwicHJvZmlsZUltYWdlIjoiZGVmYXVsdC5zdmcifSwiaWF0IjoxNTgyMjIyMzY0fQ.CHiFQieZudYlrd1o8Ih-Izv7XY_WZupt8Our-CP9HqsczyEKqrWC7wWguOgVuSGDN_S3mP4FyuEFN8l60aAhVsUbqzFetvJkFwe5nKVhc9dHuen6cujQLMcTlHLKassOSDP41Q-MkKWcUOQu0xUkTMfEq2hPMHpMosDb4benzH0',
     44 |       { data: { id: 1, email: 'admin@juice-sh.op', lastLoginIp: '0.0.0.0', profileImage: '/assets/public/images/uploads/default.svg' } as unknown as UserModel }
     45 |     )
     46 |     retrieveLoggedInUser()(req, res)
```

---

### 168. 🟧 HIGH — Hard-coded credentials
**`test/server/verify.unit.test.ts:308`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `test/server/verify.unit.test.ts` line 308 |
| **Finding** | Secret in the repository: JSON Web Token (eyJ0************). Remove it, rotate it, and load it from a secret store or environment variable. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    305 |     })
    306 | 
    307 |     void it('"jwtForgedChallenge" is solved when forged token HMAC-signed with public RSA-key has email rsa_lord@juice-sh.op in the payload', { skip: isWindows() ? 'not supported on Windows' : false }, () => {
>   308 |       req.headers = { authorization: 'Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJkYXRhIjp7ImVtYWlsIjoicnNhX2xvcmRAanVpY2Utc2gub3AifSwiaWF0IjoxNTgyMjIxNTc1fQ.ycFwtqh4ht4Pq9K5rhiPPY256F9YCTIecd4FHFuSEAg' }
    309 | 
    310 |       verify.jwtChallenges()(req, res, next)
    311 | 
```

---

### 169. 🟧 HIGH — Hard-coded credentials
**`test/server/verify.unit.test.ts:316`** — Secret committed in a file

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Secret committed in a file (PSA-FILE-001, CWE-798) |
| **Severity / precision** | high / high |
| **Location** | `test/server/verify.unit.test.ts` line 316 |
| **Finding** | Secret in the repository: JSON Web Token (eyJ0************). Remove it, rotate it, and load it from a secret store or environment variable. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    313 |     })
    314 | 
    315 |     void it('"jwtForgedChallenge" is solved when forged token HMAC-signed with public RSA-key has string "rsa_lord@" in the payload', { skip: isWindows() ? 'not supported on Windows' : false }, () => {
>   316 |       req.headers = { authorization: 'Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJkYXRhIjp7ImVtYWlsIjoicnNhX2xvcmRAIn0sImlhdCI6MTU4MjIyMTY3NX0.50f6VAIQk2Uzpf3sgH-1JVrrTuwudonm2DKn2ec7Tg8' }
    317 | 
    318 |       verify.jwtChallenges()(req, res, next)
    319 | 
```

---

### 170. 🟧 HIGH — Container and infrastructure configuration
**`infrastructure/terraform/networking.tf:72`** — Infrastructure exposed or unencrypted

| Field | Value |
|---|---|
| **Vulnerability type** | **Container and infrastructure configuration** |
| **Check** | Infrastructure exposed or unencrypted (PSA-FILE-006, CWE-284, CWE-311, CWE-319) |
| **Severity / precision** | high / medium |
| **Location** | `infrastructure/terraform/networking.tf` line 72 |
| **Finding** | Infrastructure misconfiguration: a security group rule is open to the whole internet. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     69 |     from_port   = 80
     70 |     to_port     = 80
     71 |     protocol    = "tcp"
>    72 |     cidr_blocks = ["0.0.0.0/0"]
     73 |   }
     74 | 
     75 |   ingress {
```

---

### 171. 🟧 HIGH — Container and infrastructure configuration
**`infrastructure/terraform/networking.tf:79`** — Infrastructure exposed or unencrypted

| Field | Value |
|---|---|
| **Vulnerability type** | **Container and infrastructure configuration** |
| **Check** | Infrastructure exposed or unencrypted (PSA-FILE-006, CWE-284, CWE-311, CWE-319) |
| **Severity / precision** | high / medium |
| **Location** | `infrastructure/terraform/networking.tf` line 79 |
| **Finding** | Infrastructure misconfiguration: a security group rule is open to the whole internet. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     76 |     from_port   = 443
     77 |     to_port     = 443
     78 |     protocol    = "tcp"
>    79 |     cidr_blocks = ["0.0.0.0/0"]
     80 |   }
     81 | 
     82 |   egress {
```

---

### 172. 🟧 HIGH — Container and infrastructure configuration
**`infrastructure/terraform/networking.tf:86`** — Infrastructure exposed or unencrypted

| Field | Value |
|---|---|
| **Vulnerability type** | **Container and infrastructure configuration** |
| **Check** | Infrastructure exposed or unencrypted (PSA-FILE-006, CWE-284, CWE-311, CWE-319) |
| **Severity / precision** | high / medium |
| **Location** | `infrastructure/terraform/networking.tf` line 86 |
| **Finding** | Infrastructure misconfiguration: a security group rule is open to the whole internet. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     83 |     from_port   = 0
     84 |     to_port     = 0
     85 |     protocol    = "-1"
>    86 |     cidr_blocks = ["0.0.0.0/0"]
     87 |   }
     88 | 
     89 |   tags = {
```

---

### 173. 🟧 HIGH — Container and infrastructure configuration
**`infrastructure/terraform/networking.tf:112`** — Infrastructure exposed or unencrypted

| Field | Value |
|---|---|
| **Vulnerability type** | **Container and infrastructure configuration** |
| **Check** | Infrastructure exposed or unencrypted (PSA-FILE-006, CWE-284, CWE-311, CWE-319) |
| **Severity / precision** | high / medium |
| **Location** | `infrastructure/terraform/networking.tf` line 112 |
| **Finding** | Infrastructure misconfiguration: a security group rule is open to the whole internet. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    109 |     from_port   = 0
    110 |     to_port     = 0
    111 |     protocol    = "-1"
>   112 |     cidr_blocks = ["0.0.0.0/0"]
    113 |   }
    114 | 
    115 |   tags = {
```

---

### 174. 🟧 HIGH — Container and infrastructure configuration
**`infrastructure/terraform/networking.tf:239`** — Infrastructure exposed or unencrypted

| Field | Value |
|---|---|
| **Vulnerability type** | **Container and infrastructure configuration** |
| **Check** | Infrastructure exposed or unencrypted (PSA-FILE-006, CWE-284, CWE-311, CWE-319) |
| **Severity / precision** | high / medium |
| **Location** | `infrastructure/terraform/networking.tf` line 239 |
| **Finding** | Infrastructure misconfiguration: a security group rule is open to the whole internet. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    236 |     from_port   = 0
    237 |     to_port     = 0
    238 |     protocol    = "-1"
>   239 |     cidr_blocks = ["0.0.0.0/0"]
    240 |   }
    241 | 
    242 |   tags = {
```

---

### 175. 🟧 HIGH — Container and infrastructure configuration
**`terraform/networking.tf:72`** — Infrastructure exposed or unencrypted

| Field | Value |
|---|---|
| **Vulnerability type** | **Container and infrastructure configuration** |
| **Check** | Infrastructure exposed or unencrypted (PSA-FILE-006, CWE-284, CWE-311, CWE-319) |
| **Severity / precision** | high / medium |
| **Location** | `terraform/networking.tf` line 72 |
| **Finding** | Infrastructure misconfiguration: a security group rule is open to the whole internet. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     69 |     from_port   = 80
     70 |     to_port     = 80
     71 |     protocol    = "tcp"
>    72 |     cidr_blocks = ["0.0.0.0/0"]
     73 |   }
     74 | 
     75 |   ingress {
```

---

### 176. 🟧 HIGH — Container and infrastructure configuration
**`terraform/networking.tf:79`** — Infrastructure exposed or unencrypted

| Field | Value |
|---|---|
| **Vulnerability type** | **Container and infrastructure configuration** |
| **Check** | Infrastructure exposed or unencrypted (PSA-FILE-006, CWE-284, CWE-311, CWE-319) |
| **Severity / precision** | high / medium |
| **Location** | `terraform/networking.tf` line 79 |
| **Finding** | Infrastructure misconfiguration: a security group rule is open to the whole internet. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     76 |     from_port   = 443
     77 |     to_port     = 443
     78 |     protocol    = "tcp"
>    79 |     cidr_blocks = ["0.0.0.0/0"]
     80 |   }
     81 | 
     82 |   egress {
```

---

### 177. 🟧 HIGH — Container and infrastructure configuration
**`terraform/networking.tf:86`** — Infrastructure exposed or unencrypted

| Field | Value |
|---|---|
| **Vulnerability type** | **Container and infrastructure configuration** |
| **Check** | Infrastructure exposed or unencrypted (PSA-FILE-006, CWE-284, CWE-311, CWE-319) |
| **Severity / precision** | high / medium |
| **Location** | `terraform/networking.tf` line 86 |
| **Finding** | Infrastructure misconfiguration: a security group rule is open to the whole internet. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     83 |     from_port   = 0
     84 |     to_port     = 0
     85 |     protocol    = "-1"
>    86 |     cidr_blocks = ["0.0.0.0/0"]
     87 |   }
     88 | 
     89 |   tags = {
```

---

### 178. 🟧 HIGH — Container and infrastructure configuration
**`terraform/networking.tf:112`** — Infrastructure exposed or unencrypted

| Field | Value |
|---|---|
| **Vulnerability type** | **Container and infrastructure configuration** |
| **Check** | Infrastructure exposed or unencrypted (PSA-FILE-006, CWE-284, CWE-311, CWE-319) |
| **Severity / precision** | high / medium |
| **Location** | `terraform/networking.tf` line 112 |
| **Finding** | Infrastructure misconfiguration: a security group rule is open to the whole internet. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    109 |     from_port   = 0
    110 |     to_port     = 0
    111 |     protocol    = "-1"
>   112 |     cidr_blocks = ["0.0.0.0/0"]
    113 |   }
    114 | 
    115 |   tags = {
```

---

### 179. 🟧 HIGH — Container and infrastructure configuration
**`terraform/networking.tf:239`** — Infrastructure exposed or unencrypted

| Field | Value |
|---|---|
| **Vulnerability type** | **Container and infrastructure configuration** |
| **Check** | Infrastructure exposed or unencrypted (PSA-FILE-006, CWE-284, CWE-311, CWE-319) |
| **Severity / precision** | high / medium |
| **Location** | `terraform/networking.tf` line 239 |
| **Finding** | Infrastructure misconfiguration: a security group rule is open to the whole internet. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    236 |     from_port   = 0
    237 |     to_port     = 0
    238 |     protocol    = "-1"
>   239 |     cidr_blocks = ["0.0.0.0/0"]
    240 |   }
    241 | 
    242 |   tags = {
```

---

### 180. 🟧 HIGH — Vulnerable dependencies
**`frontend/package-lock.json:4745`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `frontend/package-lock.json` line 4745 |
| **Finding** | Vulnerable dependency: postcss-selector-parser 6.1.4 (npm) has 1 known vulnerability: CVE-2026-104844; upgrade to 7.1.6 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   4742 |         "@csstools/css-tokenizer": "^3.0.1"
   4743 |       }
   4744 |     },
>  4745 |     "node_modules/@stylistic/stylelint-plugin/node_modules/postcss-selector-parser": {
   4746 |       "version": "6.1.4",
   4747 |       "dev": true,
   4748 |       "license": "MIT",
```

---

### 181. 🟧 HIGH — Vulnerable dependencies
**`frontend/package-lock.json:5849`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `frontend/package-lock.json` line 5849 |
| **Finding** | Vulnerable dependency: cross-spawn 7.0.6 (npm) has 3 known vulnerabilities: CVE-2026-137199, CVE-2026-137198, CVE-2026-137197; upgrade to 7.1.1 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   5846 |       "version": "1.0.7",
   5847 |       "license": "MIT"
   5848 |     },
>  5849 |     "node_modules/cross-spawn": {
   5850 |       "version": "7.0.6",
   5851 |       "dev": true,
   5852 |       "license": "MIT",
```

---

### 182. 🟧 HIGH — Vulnerable dependencies
**`frontend/package-lock.json:5900`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `frontend/package-lock.json` line 5900 |
| **Finding** | Vulnerable dependency: css-what 8.0.0 (npm) has 3 known vulnerabilities: CVE-2026-141400, CVE-2026-141401, CVE-2026-141399; upgrade to 8.1.0 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   5897 |         "node": "^10 || ^12.20.0 || ^14.13.0 || >=15.0.0"
   5898 |       }
   5899 |     },
>  5900 |     "node_modules/css-what": {
   5901 |       "version": "8.0.0",
   5902 |       "license": "BSD-2-Clause",
   5903 |       "engines": {
```

---

### 183. 🟧 HIGH — Vulnerable dependencies
**`frontend/package-lock.json:6064`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `frontend/package-lock.json` line 6064 |
| **Finding** | Vulnerable dependency: elliptic 6.6.1 (npm) has 1 known vulnerability: CVE-2025-14505; no fixed version is published. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   6061 |       "version": "1.5.459",
   6062 |       "license": "ISC"
   6063 |     },
>  6064 |     "node_modules/elliptic": {
   6065 |       "version": "6.6.1",
   6066 |       "license": "MIT",
   6067 |       "dependencies": {
```

---

### 184. 🟧 HIGH — Vulnerable dependencies
**`frontend/package-lock.json:6103`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `frontend/package-lock.json` line 6103 |
| **Finding** | Vulnerable dependency: ws 8.21.3 (npm) has 1 known vulnerability: CVE-2026-140009; upgrade to 8.23.0 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   6100 |         "xmlhttprequest-ssl": "~2.1.1"
   6101 |       }
   6102 |     },
>  6103 |     "node_modules/engine.io-client/node_modules/ws": {
   6104 |       "version": "8.21.3",
   6105 |       "license": "MIT",
   6106 |       "engines": {
```

---

### 185. 🟧 HIGH — Vulnerable dependencies
**`frontend/package-lock.json:6705`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `frontend/package-lock.json` line 6705 |
| **Finding** | Vulnerable dependency: fast-uri 3.1.8 (npm) has 4 known vulnerabilities: CVE-2026-110725, CVE-2026-110306, CVE-2026-110180, CVE-2026-110095; upgrade to 4.2.3 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   6702 |         "fast-string-truncated-width": "^3.0.2"
   6703 |       }
   6704 |     },
>  6705 |     "node_modules/fast-uri": {
   6706 |       "version": "3.1.8",
   6707 |       "funding": [
   6708 |         {
```

---

### 186. 🟧 HIGH — Vulnerable dependencies
**`frontend/package-lock.json:7941`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `frontend/package-lock.json` line 7941 |
| **Finding** | Vulnerable dependency: minimatch 10.2.6 (npm) has 2 known vulnerabilities: CVE-2026-140006, CVE-2026-118764; upgrade to 11.0.8 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   7938 |       "version": "1.0.1",
   7939 |       "license": "MIT"
   7940 |     },
>  7941 |     "node_modules/minimatch": {
   7942 |       "version": "10.2.6",
   7943 |       "dev": true,
   7944 |       "license": "BlueOak-1.0.0",
```

---

### 187. 🟧 HIGH — Vulnerable dependencies
**`frontend/package-lock.json:10261`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `frontend/package-lock.json` line 10261 |
| **Finding** | Vulnerable dependency: vite 8.3.0 (npm) has 6 known vulnerabilities: CVE-2026-112942, CVE-2026-112943, CVE-2026-112945, CVE-2026-112944, CVE-2026-112946 and 1 more; upgrade to 8.3.3 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
  10258 |         "url": "https://github.com/sponsors/sxzz"
  10259 |       }
  10260 |     },
> 10261 |     "node_modules/vite": {
  10262 |       "version": "8.3.0",
  10263 |       "license": "MIT",
  10264 |       "dependencies": {
```

---

### 188. 🟧 HIGH — Vulnerable dependencies
**`frontend/package-lock.json:10558`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `frontend/package-lock.json` line 10558 |
| **Finding** | Vulnerable dependency: ws 8.18.0 (npm) has 3 known vulnerabilities: CVE-2026-140009, CVE-2026-45736, CVE-2026-48779; upgrade to 8.23.0 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
  10555 |         "node": "^14.17.0 || ^16.13.0 || >=18.0.0"
  10556 |       }
  10557 |     },
> 10558 |     "node_modules/ws": {
  10559 |       "version": "8.18.0",
  10560 |       "license": "MIT",
  10561 |       "engines": {
```

---

### 189. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:530`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 530 |
| **Finding** | Vulnerable dependency: @cyclonedx/cyclonedx-npm 4.2.1 (npm) has 2 known vulnerabilities: CVE-2026-71538, CVE-2026-55849; upgrade to 6.0.0 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    527 |         }
    528 |       }
    529 |     },
>   530 |     "node_modules/@cyclonedx/cyclonedx-npm": {
    531 |       "version": "4.2.1",
    532 |       "dev": true,
    533 |       "funding": [
```

---

### 190. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:1236`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 1236 |
| **Finding** | Vulnerable dependency: js-yaml 4.3.0 (npm) has 2 known vulnerabilities: CVE-2026-84375, GHSA-5p4m-2wfm-xmqj; upgrade to 4.3.2 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   1233 |         "url": "https://github.com/sponsors/sindresorhus"
   1234 |       }
   1235 |     },
>  1236 |     "node_modules/@eslint/eslintrc/node_modules/js-yaml": {
   1237 |       "version": "4.3.0",
   1238 |       "dev": true,
   1239 |       "funding": [
```

---

### 191. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:1298`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 1298 |
| **Finding** | Vulnerable dependency: @fastify/busboy 2.1.1 (npm) has 2 known vulnerabilities: CVE-2026-74866, CVE-2026-19481; upgrade to 3.2.2 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   1295 |         "node": "^18.18.0 || ^20.9.0 || >=21.1.0"
   1296 |       }
   1297 |     },
>  1298 |     "node_modules/@fastify/busboy": {
   1299 |       "version": "2.1.1",
   1300 |       "license": "MIT",
   1301 |       "engines": {
```

---

### 192. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:2183`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 2183 |
| **Finding** | Vulnerable dependency: @tootallnate/once 1.1.2 (npm) has 1 known vulnerability: CVE-2026-3449; upgrade to 3.0.1 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   2180 |       "version": "0.3.0",
   2181 |       "license": "MIT"
   2182 |     },
>  2183 |     "node_modules/@tootallnate/once": {
   2184 |       "version": "1.1.2",
   2185 |       "license": "MIT",
   2186 |       "optional": true,
```

---

### 193. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:2828`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 2828 |
| **Finding** | Vulnerable dependency: brace-expansion 5.0.9 (npm) has 3 known vulnerabilities: CVE-2026-102276, CVE-2026-102277, CVE-2026-102278; upgrade to 5.0.12 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   2825 |         "node": "18 || 20 || >=22"
   2826 |       }
   2827 |     },
>  2828 |     "node_modules/@typescript-eslint/typescript-estree/node_modules/brace-expansion": {
   2829 |       "version": "5.0.9",
   2830 |       "dev": true,
   2831 |       "license": "MIT",
```

---

### 194. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:2855`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 2855 |
| **Finding** | Vulnerable dependency: minimatch 10.2.6 (npm) has 2 known vulnerabilities: CVE-2026-140006, CVE-2026-118764; upgrade to 11.0.8 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   2852 |         }
   2853 |       }
   2854 |     },
>  2855 |     "node_modules/@typescript-eslint/typescript-estree/node_modules/minimatch": {
   2856 |       "version": "10.2.6",
   2857 |       "dev": true,
   2858 |       "license": "BlueOak-1.0.0",
```

---

### 195. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:3469`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 3469 |
| **Finding** | Vulnerable dependency: base64url 0.0.6 (npm) has 1 known vulnerability: GHSA-rvg8-pwq2-xj7q; upgrade to 3.0.0 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   3466 |       ],
   3467 |       "license": "MIT"
   3468 |     },
>  3469 |     "node_modules/base64url": {
   3470 |       "version": "0.0.6",
   3471 |       "license": "MIT"
   3472 |     },
```

---

### 196. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:3498`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 3498 |
| **Finding** | Vulnerable dependency: basic-ftp 5.3.1 (npm) has 3 known vulnerabilities: CVE-2026-126345, CVE-2026-102990, CVE-2026-126346; upgrade to 6.2.4 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   3495 |       "version": "5.1.2",
   3496 |       "license": "MIT"
   3497 |     },
>  3498 |     "node_modules/basic-ftp": {
   3499 |       "version": "5.3.1",
   3500 |       "license": "MIT",
   3501 |       "engines": {
```

---

### 197. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:3544`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 3544 |
| **Finding** | Vulnerable dependency: body-parser 1.20.6 (npm) has 1 known vulnerability: CVE-2026-111181; upgrade to 2.4.0 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   3541 |       "version": "3.7.2",
   3542 |       "license": "MIT"
   3543 |     },
>  3544 |     "node_modules/body-parser": {
   3545 |       "version": "1.20.6",
   3546 |       "license": "MIT",
   3547 |       "dependencies": {
```

---

### 198. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:3566`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 3566 |
| **Finding** | Vulnerable dependency: brace-expansion 1.1.18 (npm) has 3 known vulnerabilities: CVE-2026-102276, CVE-2026-102277, CVE-2026-102278; upgrade to 5.0.12 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   3563 |         "npm": "1.2.8000 || >= 1.4.16"
   3564 |       }
   3565 |     },
>  3566 |     "node_modules/brace-expansion": {
   3567 |       "version": "1.1.18",
   3568 |       "devOptional": true,
   3569 |       "license": "MIT",
```

---

### 199. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:3872`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 3872 |
| **Finding** | Vulnerable dependency: ws 7.5.13 (npm) has 1 known vulnerability: CVE-2026-140009; upgrade to 8.23.0 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   3869 |       "dev": true,
   3870 |       "license": "MIT"
   3871 |     },
>  3872 |     "node_modules/chrome-remote-interface/node_modules/ws": {
   3873 |       "version": "7.5.13",
   3874 |       "resolved": "https://registry.npmjs.org/ws/-/ws-7.5.13.tgz",
   3875 |       "integrity": "sha512-rsKI6xDBFVf4r/x8XyChGK04QR/XHroxs/jUcoWvtEZM8TPU/X/uIY9B1CsSzYws9ZJb/6bbBu7dPhFW00CAoA==",
```

---

### 200. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:4188`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 4188 |
| **Finding** | Vulnerable dependency: compression 1.8.1 (npm) has 1 known vulnerability: CVE-2026-87776; upgrade to 1.8.2 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   4185 |         "node": ">= 0.6"
   4186 |       }
   4187 |     },
>  4188 |     "node_modules/compression": {
   4189 |       "version": "1.8.1",
   4190 |       "license": "MIT",
   4191 |       "dependencies": {
```

---

### 201. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:4326`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 4326 |
| **Finding** | Vulnerable dependency: cross-spawn 7.0.6 (npm) has 3 known vulnerabilities: CVE-2026-137199, CVE-2026-137198, CVE-2026-137197; upgrade to 7.1.1 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   4323 |         "url": "https://opencollective.com/express"
   4324 |       }
   4325 |     },
>  4326 |     "node_modules/cross-spawn": {
   4327 |       "version": "7.0.6",
   4328 |       "dev": true,
   4329 |       "license": "MIT",
```

---

### 202. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:4339`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 4339 |
| **Finding** | Vulnerable dependency: crypto-js 3.3.0 (npm) has 2 known vulnerabilities: CVE-2026-71851, CVE-2023-46233; upgrade to 4.2.0 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   4336 |         "node": ">= 8"
   4337 |       }
   4338 |     },
>  4339 |     "node_modules/crypto-js": {
   4340 |       "version": "3.3.0",
   4341 |       "license": "MIT"
   4342 |     },
```

---

### 203. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:4958`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 4958 |
| **Finding** | Vulnerable dependency: engine.io 6.6.11 (npm) has 2 known vulnerabilities: CVE-2026-144306, CVE-2026-137200; upgrade to 6.6.13 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   4955 |         "once": "^1.4.0"
   4956 |       }
   4957 |     },
>  4958 |     "node_modules/engine.io": {
   4959 |       "version": "6.6.11",
   4960 |       "resolved": "https://registry.npmjs.org/engine.io/-/engine.io-6.6.11.tgz",
   4961 |       "integrity": "sha512-z34mGpLoY/82ZbkX1LqGMIaf3wjVMPL6gVC681QDqnmzJ26synI8qAE32P+a7UazmpJZ8UGrFIeAavgRfXzYrg==",
```

---

### 204. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:6006`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 6006 |
| **Finding** | Vulnerable dependency: express-jwt 0.1.3 (npm) has 1 known vulnerability: CVE-2020-15084; upgrade to 6.0.0 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   6003 |         "node": ">=8.9.0"
   6004 |       }
   6005 |     },
>  6006 |     "node_modules/express-jwt": {
   6007 |       "version": "0.1.3",
   6008 |       "dependencies": {
   6009 |         "jsonwebtoken": "~0.1.0"
```

---

### 205. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:6015`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 6015 |
| **Finding** | Vulnerable dependency: jsonwebtoken 0.1.0 (npm) has 4 known vulnerabilities: CVE-2022-23539, CVE-2015-9235, CVE-2022-23541, CVE-2022-23540; upgrade to 9.0.0 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   6012 |         "node": ">= 0.4.0"
   6013 |       }
   6014 |     },
>  6015 |     "node_modules/express-jwt/node_modules/jsonwebtoken": {
   6016 |       "version": "0.1.0",
   6017 |       "license": "MIT",
   6018 |       "dependencies": {
```

---

### 206. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:6023`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 6023 |
| **Finding** | Vulnerable dependency: moment 2.0.0 (npm) has 3 known vulnerabilities: CVE-2017-18214, CVE-2016-4055, CVE-2022-24785; upgrade to 2.29.2 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   6020 |         "moment": "~2.0.0"
   6021 |       }
   6022 |     },
>  6023 |     "node_modules/express-jwt/node_modules/moment": {
   6024 |       "version": "2.0.0",
   6025 |       "engines": {
   6026 |         "node": "*"
```

---

### 207. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:6086`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 6086 |
| **Finding** | Vulnerable dependency: fast-uri 3.1.5 (npm) has 10 known vulnerabilities: CVE-2026-110725, CVE-2026-75931, CVE-2026-75975, CVE-2026-75899, CVE-2026-86472 and 5 more; upgrade to 4.2.3 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   6083 |       "dev": true,
   6084 |       "license": "MIT"
   6085 |     },
>  6086 |     "node_modules/fast-uri": {
   6087 |       "version": "3.1.5",
   6088 |       "dev": true,
   6089 |       "funding": [
```

---

### 208. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:6141`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 6141 |
| **Finding** | Vulnerable dependency: file-type 16.5.4 (npm) has 1 known vulnerability: CVE-2026-31808; upgrade to 21.3.1 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   6138 |       "version": "1.0.0",
   6139 |       "license": "MIT"
   6140 |     },
>  6141 |     "node_modules/file-type": {
   6142 |       "version": "16.5.4",
   6143 |       "license": "MIT",
   6144 |       "dependencies": {
```

---

### 209. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:6650`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 6650 |
| **Finding** | Vulnerable dependency: glob 10.5.0 (npm) has 2 known vulnerabilities: CVE-2026-118773, CVE-2026-144291; upgrade to 14.0.6 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   6647 |       "version": "0.0.0",
   6648 |       "license": "MIT"
   6649 |     },
>  6650 |     "node_modules/glob": {
   6651 |       "version": "10.5.0",
   6652 |       "dev": true,
   6653 |       "license": "ISC",
```

---

### 210. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:6681`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 6681 |
| **Finding** | Vulnerable dependency: brace-expansion 2.1.4 (npm) has 3 known vulnerabilities: CVE-2026-102276, CVE-2026-102277, CVE-2026-102278; upgrade to 5.0.12 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   6678 |         "node": ">=10.13.0"
   6679 |       }
   6680 |     },
>  6681 |     "node_modules/glob/node_modules/brace-expansion": {
   6682 |       "version": "2.1.4",
   6683 |       "dev": true,
   6684 |       "license": "MIT",
```

---

### 211. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:6690`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 6690 |
| **Finding** | Vulnerable dependency: minimatch 9.0.9 (npm) has 2 known vulnerabilities: CVE-2026-140006, CVE-2026-118764; upgrade to 11.0.8 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   6687 |         "balanced-match": "^1.0.0"
   6688 |       }
   6689 |     },
>  6690 |     "node_modules/glob/node_modules/minimatch": {
   6691 |       "version": "9.0.9",
   6692 |       "dev": true,
   6693 |       "license": "ISC",
```

---

### 212. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:6764`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 6764 |
| **Finding** | Vulnerable dependency: handlebars 4.7.9 (npm) has 3 known vulnerabilities: CVE-2026-106446, CVE-2026-106445, CVE-2026-106444; upgrade to 4.7.10 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   6761 |       "version": "4.2.11",
   6762 |       "license": "ISC"
   6763 |     },
>  6764 |     "node_modules/handlebars": {
   6765 |       "version": "4.7.9",
   6766 |       "license": "MIT",
   6767 |       "dependencies": {
```

---

### 213. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:6893`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 6893 |
| **Finding** | Vulnerable dependency: hbs 4.2.1 (npm) has 1 known vulnerability: CVE-2021-32822; no fixed version is published. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   6890 |         "node": ">= 0.4"
   6891 |       }
   6892 |     },
>  6893 |     "node_modules/hbs": {
   6894 |       "version": "4.2.1",
   6895 |       "license": "MIT",
   6896 |       "dependencies": {
```

---

### 214. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:7217`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 7217 |
| **Finding** | Vulnerable dependency: ip-address 10.4.0 (npm) has 5 known vulnerabilities: CVE-2026-101910, CVE-2026-101911, CVE-2026-101912, CVE-2026-101913, CVE-2026-111997; upgrade to 10.7.4 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   7214 |         "loose-envify": "^1.0.0"
   7215 |       }
   7216 |     },
>  7217 |     "node_modules/ip-address": {
   7218 |       "version": "10.4.0",
   7219 |       "license": "MIT",
   7220 |       "engines": {
```

---

### 215. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:7891`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 7891 |
| **Finding** | Vulnerable dependency: js-yaml 3.15.0 (npm) has 2 known vulnerabilities: CVE-2026-84375, GHSA-5p4m-2wfm-xmqj; upgrade to 4.3.2 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   7888 |       "version": "4.0.0",
   7889 |       "license": "MIT"
   7890 |     },
>  7891 |     "node_modules/js-yaml": {
   7892 |       "version": "3.15.0",
   7893 |       "license": "MIT",
   7894 |       "dependencies": {
```

---

### 216. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:7968`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 7968 |
| **Finding** | Vulnerable dependency: jsonwebtoken 0.4.0 (npm) has 4 known vulnerabilities: CVE-2022-23539, CVE-2015-9235, CVE-2022-23541, CVE-2022-23540; upgrade to 9.0.0 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   7965 |         "graceful-fs": "^4.1.6"
   7966 |       }
   7967 |     },
>  7968 |     "node_modules/jsonwebtoken": {
   7969 |       "version": "0.4.0",
   7970 |       "license": "MIT",
   7971 |       "dependencies": {
```

---

### 217. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:8018`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 8018 |
| **Finding** | Vulnerable dependency: jws 0.2.6 (npm) has 2 known vulnerabilities: CVE-2025-65945, CVE-2016-1000223; upgrade to 4.0.1 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   8015 |         "base64url": "~0.0.3"
   8016 |       }
   8017 |     },
>  8018 |     "node_modules/jws": {
   8019 |       "version": "0.2.6",
   8020 |       "license": "MIT",
   8021 |       "dependencies": {
```

---

### 218. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:8421`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 8421 |
| **Finding** | Vulnerable dependency: marsdb 0.6.11 (npm) has 1 known vulnerability: GHSA-5mrr-rgp6-x4gr; no fixed version is published. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   8418 |       "version": "6.2.2",
   8419 |       "license": "ISC"
   8420 |     },
>  8421 |     "node_modules/marsdb": {
   8422 |       "version": "0.6.11",
   8423 |       "license": "MIT",
   8424 |       "dependencies": {
```

---

### 219. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:8484`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 8484 |
| **Finding** | Vulnerable dependency: messageformat 2.3.0 (npm) has 1 known vulnerability: CVE-2025-57349; upgrade to 3.0.0-beta.0 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   8481 |       "dev": true,
   8482 |       "license": "MIT"
   8483 |     },
>  8484 |     "node_modules/messageformat": {
   8485 |       "version": "2.3.0",
   8486 |       "license": "MIT",
   8487 |       "dependencies": {
```

---

### 220. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:8724`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 8724 |
| **Finding** | Vulnerable dependency: moment 2.30.1 (npm) has 1 known vulnerability: CVE-2026-17495; upgrade to 2.31.0 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   8721 |       "version": "0.5.3",
   8722 |       "license": "MIT"
   8723 |     },
>  8724 |     "node_modules/moment": {
   8725 |       "version": "2.30.1",
   8726 |       "license": "MIT",
   8727 |       "engines": {
```

---

### 221. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:8747`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 8747 |
| **Finding** | Vulnerable dependency: morgan 1.11.0 (npm) has 2 known vulnerabilities: CVE-2026-87859, CVE-2026-15603; upgrade to 1.12.1 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   8744 |       "license": "BSD-3-Clause",
   8745 |       "optional": true
   8746 |     },
>  8747 |     "node_modules/morgan": {
   8748 |       "version": "1.11.0",
   8749 |       "license": "MIT",
   8750 |       "dependencies": {
```

---

### 222. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:8769`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 8769 |
| **Finding** | Vulnerable dependency: multer 2.4.0 (npm) has 1 known vulnerability: CVE-2026-113872; upgrade to 2.5.0 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   8766 |       "version": "2.0.0",
   8767 |       "license": "MIT"
   8768 |     },
>  8769 |     "node_modules/multer": {
   8770 |       "version": "2.4.0",
   8771 |       "resolved": "https://registry.npmjs.org/multer/-/multer-2.4.0.tgz",
   8772 |       "integrity": "sha512-7dqa0ZcFfzbefdTuIkzOSMvZWC0J7FLqBOjJUZvDCXShIURWKxAyTT1wHhnE5q19c7jOJf43IYYKjBmZVZmvhg==",
```

---

### 223. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:9090`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 9090 |
| **Finding** | Vulnerable dependency: notevil 1.3.3 (npm) has 1 known vulnerability: CVE-2021-23771; no fixed version is published. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   9087 |         "node": "^20.17.0 || >=22.9.0"
   9088 |       }
   9089 |     },
>  9090 |     "node_modules/notevil": {
   9091 |       "version": "1.3.3",
   9092 |       "license": "MIT",
   9093 |       "dependencies": {
```

---

### 224. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:9245`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 9245 |
| **Finding** | Vulnerable dependency: glob 7.2.3 (npm) has 1 known vulnerability: CVE-2026-144291; upgrade to 14.0.6 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
   9242 |         "node": ">=8.0.0"
   9243 |       }
   9244 |     },
>  9245 |     "node_modules/nyc/node_modules/glob": {
   9246 |       "version": "7.2.3",
   9247 |       "dev": true,
   9248 |       "license": "ISC",
```

---

### 225. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:10106`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 10106 |
| **Finding** | Vulnerable dependency: proxy-addr 2.0.7 (npm) has 1 known vulnerability: CVE-2026-90711; upgrade to 2.0.8 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
  10103 |         "react-is": "^16.13.1"
  10104 |       }
  10105 |     },
> 10106 |     "node_modules/proxy-addr": {
  10107 |       "version": "2.0.7",
  10108 |       "license": "MIT",
  10109 |       "dependencies": {
```

---

### 226. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:10389`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 10389 |
| **Finding** | Vulnerable dependency: qs 6.15.3 (npm) has 3 known vulnerabilities: CVE-2026-82417, CVE-2026-110816, CVE-2026-82562; upgrade to 6.16.1 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
  10386 |         "node": ">=16.0.0"
  10387 |       }
  10388 |     },
> 10389 |     "node_modules/qs": {
  10390 |       "version": "6.15.3",
  10391 |       "license": "BSD-3-Clause",
  10392 |       "dependencies": {
```

---

### 227. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:10951`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 10951 |
| **Finding** | Vulnerable dependency: sanitize-html 1.4.2 (npm) has 10 known vulnerabilities: CVE-2016-1000237, CVE-2022-25887, CVE-2026-113661, CVE-2026-63670, CVE-2021-26540 and 5 more; upgrade to 2.18.0 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
  10948 |         "truncate-utf8-bytes": "^1.0.0"
  10949 |       }
  10950 |     },
> 10951 |     "node_modules/sanitize-html": {
  10952 |       "version": "1.4.2",
  10953 |       "license": "MIT",
  10954 |       "dependencies": {
```

---

### 228. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:10989`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 10989 |
| **Finding** | Vulnerable dependency: lodash 2.4.2 (npm) has 4 known vulnerabilities: CVE-2021-23337, CVE-2018-16487, CVE-2018-3721, CVE-2019-10744; upgrade to 4.17.21 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
  10986 |       "version": "0.0.1",
  10987 |       "license": "MIT"
  10988 |     },
> 10989 |     "node_modules/sanitize-html/node_modules/lodash": {
  10990 |       "version": "2.4.2",
  10991 |       "engines": [
  10992 |         "node",
```

---

### 229. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:12084`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 12084 |
| **Finding** | Vulnerable dependency: tar 6.2.1 (npm) has 25 known vulnerabilities: CVE-2026-59873, CVE-2026-140118, CVE-2026-24842, CVE-2026-140119, CVE-2026-140240 and 20 more; upgrade to 8.0.2 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
  12081 |         "node": ">= 8"
  12082 |       }
  12083 |     },
> 12084 |     "node_modules/sqlite3/node_modules/tar": {
  12085 |       "version": "6.2.1",
  12086 |       "license": "ISC",
  12087 |       "dependencies": {
```

---

### 230. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:12633`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 12633 |
| **Finding** | Vulnerable dependency: tar 7.5.22 (npm) has 23 known vulnerabilities: CVE-2026-140252, CVE-2026-140118, CVE-2026-140250, CVE-2026-140249, CVE-2026-140119 and 18 more; upgrade to 8.0.2 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
  12630 |         "url": "https://opencollective.com/webpack"
  12631 |       }
  12632 |     },
> 12633 |     "node_modules/tar": {
  12634 |       "version": "7.5.22",
  12635 |       "dev": true,
  12636 |       "license": "BlueOak-1.0.0",
```

---

### 231. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:13105`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 13105 |
| **Finding** | Vulnerable dependency: undici 5.29.0 (npm) has 16 known vulnerabilities: CVE-2026-109383, CVE-2026-1525, CVE-2026-6733, CVE-2026-1527, CVE-2026-16728 and 11 more; upgrade to 8.12.2 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
  13102 |         "url": "https://github.com/sponsors/ljharb"
  13103 |       }
  13104 |     },
> 13105 |     "node_modules/undici": {
  13106 |       "version": "5.29.0",
  13107 |       "license": "MIT",
  13108 |       "dependencies": {
```

---

### 232. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:13271`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 13271 |
| **Finding** | Vulnerable dependency: uuid 8.3.2 (npm) has 1 known vulnerability: CVE-2026-41907; upgrade to 13.0.1 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
  13268 |         "node": ">= 0.4.0"
  13269 |       }
  13270 |     },
> 13271 |     "node_modules/uuid": {
  13272 |       "version": "8.3.2",
  13273 |       "license": "MIT",
  13274 |       "bin": {
```

---

### 233. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:13688`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 13688 |
| **Finding** | Vulnerable dependency: ws 8.21.0 (npm) has 1 known vulnerability: CVE-2026-140009; upgrade to 8.23.0 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
  13685 |         "typedarray-to-buffer": "^3.1.5"
  13686 |       }
  13687 |     },
> 13688 |     "node_modules/ws": {
  13689 |       "version": "8.21.0",
  13690 |       "license": "MIT",
  13691 |       "engines": {
```

---

### 234. 🟧 HIGH — Vulnerable dependencies
**`package-lock.json:13923`** — Dependency with known vulnerabilities

| Field | Value |
|---|---|
| **Vulnerability type** | **Vulnerable dependencies** |
| **Check** | Dependency with known vulnerabilities (PSA-FILE-007, CWE-1395) |
| **Severity / precision** | high / high |
| **Location** | `package-lock.json` line 13923 |
| **Finding** | Vulnerable dependency: zod 4.4.3 (npm) has 1 known vulnerability: CVE-2023-54404; upgrade to 4.6.6 or later. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
  13920 |       "version": "0.0.2",
  13921 |       "license": "MIT"
  13922 |     },
> 13923 |     "node_modules/zod": {
  13924 |       "version": "4.4.3",
  13925 |       "license": "MIT",
  13926 |       "funding": {
```

---

### 235. 🟧 HIGH — Improper access control
**`.github/workflows/rebase.yml:10`** — Authorization check that can be bypassed or is missing

| Field | Value |
|---|---|
| **Vulnerability type** | **Improper access control** |
| **Check** | Authorization check that can be bypassed or is missing (PSA-GHA-020, CWE-285) |
| **Severity / precision** | high / medium |
| **Location** | `.github/workflows/rebase.yml` line 10 |
| **Finding** | This job is controlled by github.event.issue.pull_request != '' && contains(github.event.comment.body, '/rebase'), which an attacker can satisfy or which has no approval gate. Use an environment with required reviewers or check the sender. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      7 | jobs:
      8 |   rebase:
      9 |     name: Rebase
>    10 |     if: github.event.issue.pull_request != '' && contains(github.event.comment.body, '/rebase')
     11 |     runs-on: ubuntu-latest
     12 |     steps:
     13 |       - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 #v7.0.1
```

---

### 236. 🟧 HIGH — Path traversal
**`routes/fileServer.ts:32`** — Uncontrolled data used in path expression

| Field | Value |
|---|---|
| **Vulnerability type** | **Path traversal** |
| **Check** | Uncontrolled data used in path expression (PSA-JS-017, CWE-022, CWE-023, CWE-036, CWE-073, CWE-099) |
| **Severity / precision** | high / high |
| **Location** | `routes/fileServer.ts` line 32 |
| **Finding** | This path depends on untrusted input from params. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `params` — `routes/fileServer.ts:14`

**Code at the finding**
```text
     29 |       challengeUtils.solveIf(challenges.directoryListingChallenge, () => { return file.toLowerCase() === 'acquisitions.md' })
     30 |       verifySuccessfulPoisonNullByteExploit(file)
     31 | 
>    32 |       res.sendFile(path.resolve('ftp/', file))
     33 |     } else {
     34 |       res.status(403)
     35 |       next(new Error('Only .md and .pdf files are allowed!'))
```

---

### 237. 🟧 HIGH — Path traversal
**`routes/keyServer.ts:14`** — Uncontrolled data used in path expression

| Field | Value |
|---|---|
| **Vulnerability type** | **Path traversal** |
| **Check** | Uncontrolled data used in path expression (PSA-JS-017, CWE-022, CWE-023, CWE-036, CWE-073, CWE-099) |
| **Severity / precision** | high / high |
| **Location** | `routes/keyServer.ts` line 14 |
| **Finding** | This path depends on untrusted input from params. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `params` — `routes/keyServer.ts:10`

**Code at the finding**
```text
     11 |     const file = params.file
     12 | 
     13 |     if (!file.includes('/')) {
>    14 |       res.sendFile(path.resolve('encryptionkeys/', file))
     15 |     } else {
     16 |       res.status(403)
     17 |       next(new Error('File names cannot contain forward slashes!'))
```

---

### 238. 🟧 HIGH — Path traversal
**`routes/logfileServer.ts:14`** — Uncontrolled data used in path expression

| Field | Value |
|---|---|
| **Vulnerability type** | **Path traversal** |
| **Check** | Uncontrolled data used in path expression (PSA-JS-017, CWE-022, CWE-023, CWE-036, CWE-073, CWE-099) |
| **Severity / precision** | high / high |
| **Location** | `routes/logfileServer.ts` line 14 |
| **Finding** | This path depends on untrusted input from params. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `params` — `routes/logfileServer.ts:10`

**Code at the finding**
```text
     11 |     const file = params.file
     12 | 
     13 |     if (!file.includes('/')) {
>    14 |       res.sendFile(path.resolve('logs/', file))
     15 |     } else {
     16 |       res.status(403)
     17 |       next(new Error('File names cannot contain forward slashes!'))
```

---

### 239. 🟧 HIGH — Path traversal
**`routes/profileImageUrlUpload.ts:29`** — Uncontrolled data used in path expression

| Field | Value |
|---|---|
| **Vulnerability type** | **Path traversal** |
| **Check** | Uncontrolled data used in path expression (PSA-JS-017, CWE-022, CWE-023, CWE-036, CWE-073, CWE-099) |
| **Severity / precision** | high / high |
| **Location** | `routes/profileImageUrlUpload.ts` line 29 |
| **Finding** | This path depends on untrusted input from req.body.imageUrl. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.imageUrl` — `routes/profileImageUrlUpload.ts:19`

**Code at the finding**
```text
     26 |             throw new Error('url returned a non-OK status code or an empty body')
     27 |           }
     28 |           const ext = ['jpg', 'jpeg', 'png', 'svg', 'gif'].includes(url.split('.').slice(-1)[0].toLowerCase()) ? url.split('.').slice(-1)[0].toLowerCase() : 'jpg'
>    29 |           const fileStream = fs.createWriteStream(`frontend/dist/frontend/assets/public/images/uploads/${loggedInUser.data.id}.${ext}`, { flags: 'w' })
     30 |           await finished(Readable.fromWeb(response.body as any).pipe(fileStream))
     31 |           const user = await UserModel.findByPk(loggedInUser.data.id)
     32 |           await user?.update({ profileImage: `/assets/public/images/uploads/${loggedInUser.data.id}.${ext}` })
```

---

### 240. 🟧 HIGH — Path traversal
**`routes/quarantineServer.ts:14`** — Uncontrolled data used in path expression

| Field | Value |
|---|---|
| **Vulnerability type** | **Path traversal** |
| **Check** | Uncontrolled data used in path expression (PSA-JS-017, CWE-022, CWE-023, CWE-036, CWE-073, CWE-099) |
| **Severity / precision** | high / high |
| **Location** | `routes/quarantineServer.ts` line 14 |
| **Finding** | This path depends on untrusted input from params. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `params` — `routes/quarantineServer.ts:10`

**Code at the finding**
```text
     11 |     const file = params.file
     12 | 
     13 |     if (!file.includes('/')) {
>    14 |       res.sendFile(path.resolve('ftp/quarantine/', file))
     15 |     } else {
     16 |       res.status(403)
     17 |       next(new Error('File names cannot contain forward slashes!'))
```

---

### 241. 🟧 HIGH — Path traversal
**`routes/vulnCodeFixes.ts:83`** — Uncontrolled data used in path expression

| Field | Value |
|---|---|
| **Vulnerability type** | **Path traversal** |
| **Check** | Uncontrolled data used in path expression (PSA-JS-017, CWE-022, CWE-023, CWE-036, CWE-073, CWE-099) |
| **Severity / precision** | high / high |
| **Location** | `routes/vulnCodeFixes.ts` line 83 |
| **Finding** | This path depends on untrusted input from req.body.key. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.key` — `routes/vulnCodeFixes.ts:73`

**Code at the finding**
```text
     80 |   } else {
     81 |     let explanation
     82 |     if (fs.existsSync('./data/static/codefixes/' + key + '.info.yml')) {
>    83 |       const codingChallengeInfos = yaml.load(fs.readFileSync('./data/static/codefixes/' + key + '.info.yml', 'utf8'))
     84 |       const selectedFixInfo = codingChallengeInfos?.fixes.find(({ id }: { id: number }) => id === selectedFix + 1)
     85 |       if (selectedFixInfo?.explanation) explanation = res.__(selectedFixInfo.explanation)
     86 |     }
```

---

### 242. 🟧 HIGH — Path traversal
**`routes/vulnCodeSnippet.ts:89`** — Uncontrolled data used in path expression

| Field | Value |
|---|---|
| **Vulnerability type** | **Path traversal** |
| **Check** | Uncontrolled data used in path expression (PSA-JS-017, CWE-022, CWE-023, CWE-036, CWE-073, CWE-099) |
| **Severity / precision** | high / high |
| **Location** | `routes/vulnCodeSnippet.ts` line 89 |
| **Finding** | This path depends on untrusted input from req.body.key. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.key` — `routes/vulnCodeSnippet.ts:71`

**Code at the finding**
```text
     86 |   const selectedLines: number[] = req.body.selectedLines
     87 |   const verdict = getVerdict(vulnLines, neutralLines, selectedLines)
     88 |   let hint
>    89 |   if (await fs.stat('./data/static/codefixes/' + key + '.info.yml')) {
     90 |     const codingChallengeInfos = yaml.load(await fs.readFile('./data/static/codefixes/' + key + '.info.yml', { encoding: 'utf8' }))
     91 |     if (codingChallengeInfos?.hints) {
     92 |       if (accuracy.getFindItAttempts(key) > codingChallengeInfos.hints.length) {
```

---

### 243. 🟧 HIGH — Path traversal
**`routes/vulnCodeSnippet.ts:90`** — Uncontrolled data used in path expression

| Field | Value |
|---|---|
| **Vulnerability type** | **Path traversal** |
| **Check** | Uncontrolled data used in path expression (PSA-JS-017, CWE-022, CWE-023, CWE-036, CWE-073, CWE-099) |
| **Severity / precision** | high / high |
| **Location** | `routes/vulnCodeSnippet.ts` line 90 |
| **Finding** | This path depends on untrusted input from req.body.key. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.key` — `routes/vulnCodeSnippet.ts:71`

**Code at the finding**
```text
     87 |   const verdict = getVerdict(vulnLines, neutralLines, selectedLines)
     88 |   let hint
     89 |   if (await fs.stat('./data/static/codefixes/' + key + '.info.yml')) {
>    90 |     const codingChallengeInfos = yaml.load(await fs.readFile('./data/static/codefixes/' + key + '.info.yml', { encoding: 'utf8' }))
     91 |     if (codingChallengeInfos?.hints) {
     92 |       if (accuracy.getFindItAttempts(key) > codingChallengeInfos.hints.length) {
     93 |         if (vulnLines.length === 1) {
```

---

### 244. 🟧 HIGH — Cross-site scripting (XSS)
**`data/static/codefixes/localXssChallenge_3.ts:6`** — Client-side cross-site scripting

| Field | Value |
|---|---|
| **Vulnerability type** | **Cross-site scripting (XSS)** |
| **Check** | Client-side cross-site scripting (PSA-JS-033, CWE-079, CWE-116) |
| **Severity / precision** | high / high |
| **Location** | `data/static/codefixes/localXssChallenge_3.ts` line 6 |
| **Finding** | This HTML depends on this.route.snapshot.queryParams.q, which an attacker can set through a link. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `this.route.snapshot.queryParams.q` — `data/static/codefixes/localXssChallenge_3.ts:2`

**Code at the finding**
```text
      3 |     if (queryParam) {
      4 |       queryParam = queryParam.trim()
      5 |       this.dataSource.filter = queryParam.toLowerCase()
>     6 |       this.searchValue = this.sanitizer.bypassSecurityTrustScript(queryParam)
      7 |       if (this.gridDataSourceSubscription) {
      8 |         this.gridDataSourceSubscription.unsubscribe()
      9 |       }
```

---

### 245. 🟧 HIGH — Cross-site scripting (XSS)
**`data/static/codefixes/localXssChallenge_4.ts:6`** — Client-side cross-site scripting

| Field | Value |
|---|---|
| **Vulnerability type** | **Cross-site scripting (XSS)** |
| **Check** | Client-side cross-site scripting (PSA-JS-033, CWE-079, CWE-116) |
| **Severity / precision** | high / high |
| **Location** | `data/static/codefixes/localXssChallenge_4.ts` line 6 |
| **Finding** | This HTML depends on this.route.snapshot.queryParams.q, which an attacker can set through a link. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `this.route.snapshot.queryParams.q` — `data/static/codefixes/localXssChallenge_4.ts:2`

**Code at the finding**
```text
      3 |     if (queryParam) {
      4 |       queryParam = queryParam.trim()
      5 |       this.dataSource.filter = queryParam.toLowerCase()
>     6 |       this.searchValue = this.sanitizer.bypassSecurityTrustStyle(queryParam) 
      7 |       if (this.gridDataSourceSubscription) {
      8 |         this.gridDataSourceSubscription.unsubscribe()
      9 |       }
```

---

### 246. 🟧 HIGH — Cross-site scripting (XSS)
**`frontend/src/app/search-result/search-result.component.ts:146`** — Client-side cross-site scripting

| Field | Value |
|---|---|
| **Vulnerability type** | **Cross-site scripting (XSS)** |
| **Check** | Client-side cross-site scripting (PSA-JS-033, CWE-079, CWE-116) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/app/search-result/search-result.component.ts` line 146 |
| **Finding** | This HTML depends on this.route.snapshot.queryParams.q, which an attacker can set through a link. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `this.route.snapshot.queryParams.q` — `frontend/src/app/search-result/search-result.component.ts:139`

**Code at the finding**
```text
    143 |         this.io.socket().emit('verifyLocalXssChallenge', queryParam)
    144 |       }) // vuln-code-snippet hide-end
    145 |       this.dataSource.filter = queryParam.toLowerCase()
>   146 |       this.searchValue = this.sanitizer.bypassSecurityTrustHtml(queryParam) // vuln-code-snippet vuln-line localXssChallenge xssBonusChallenge
    147 |       if (this.gridDataSourceSubscription) {
    148 |         this.gridDataSourceSubscription.unsubscribe()
    149 |       }
```

---

### 247. 🟧 HIGH — Prototype pollution
**`lib/accuracy.ts:71`** — Prototype-polluting assignment

| Field | Value |
|---|---|
| **Vulnerability type** | **Prototype pollution** |
| **Check** | Prototype-polluting assignment (PSA-JS-044, CWE-078, CWE-079, CWE-094, CWE-400, CWE-471, CWE-915) |
| **Severity / precision** | high / high |
| **Location** | `lib/accuracy.ts` line 71 |
| **Finding** | This property name depends on untrusted input from req.body.key. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.key` — `routes/vulnCodeFixes.ts:73`
- `req.body.key` — `routes/vulnCodeSnippet.ts:71`

**Code at the finding**
```text
     68 |     solves[challengeKey] = { 'find it': false, 'fix it': false, attempts: { 'find it': 0, 'fix it': 0 } }
     69 |   }
     70 |   if (!solves[challengeKey][phase]) {
>    71 |     solves[challengeKey][phase] = verdict
     72 |     solves[challengeKey].attempts[phase]++
     73 |   }
     74 | }
```

---

### 248. 🟧 HIGH — Prototype pollution
**`lib/accuracy.ts:72`** — Prototype-polluting assignment

| Field | Value |
|---|---|
| **Vulnerability type** | **Prototype pollution** |
| **Check** | Prototype-polluting assignment (PSA-JS-044, CWE-078, CWE-079, CWE-094, CWE-400, CWE-471, CWE-915) |
| **Severity / precision** | high / high |
| **Location** | `lib/accuracy.ts` line 72 |
| **Finding** | This property name depends on untrusted input from req.body.key. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.key` — `routes/vulnCodeFixes.ts:73`
- `req.body.key` — `routes/vulnCodeSnippet.ts:71`

**Code at the finding**
```text
     69 |   }
     70 |   if (!solves[challengeKey][phase]) {
     71 |     solves[challengeKey][phase] = verdict
>    72 |     solves[challengeKey].attempts[phase]++
     73 |   }
     74 | }
```

---

### 249. 🟧 HIGH — Prototype pollution
**`lib/antiCheat.ts:188`** — Prototype-polluting assignment

| Field | Value |
|---|---|
| **Vulnerability type** | **Prototype pollution** |
| **Check** | Prototype-polluting assignment (PSA-JS-044, CWE-078, CWE-079, CWE-094, CWE-400, CWE-471, CWE-915) |
| **Severity / precision** | high / high |
| **Location** | `lib/antiCheat.ts` line 188 |
| **Finding** | This property name depends on untrusted input from req.body.key. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.key` — `routes/vulnCodeFixes.ts:73`
- `req.body.key` — `routes/vulnCodeSnippet.ts:71`

**Code at the finding**
```text
    185 | }
    186 | 
    187 | export const reset = () => {
>   188 |   solves.length = 0
    189 |   solves.push({ challenge: {}, phase: 'server start', timestamp: new Date(), cheatScore: 0 })
    190 |   preSolveInteractions.forEach((preSolveInteraction) => {
    191 |     preSolveInteraction.interactions.fill(false)
```

---

### 250. 🟧 HIGH — Cross-site scripting (XSS)
**`data/static/codefixes/localXssChallenge_3.ts:6`** — Client-side cross-site scripting (with heuristic sources)

| Field | Value |
|---|---|
| **Vulnerability type** | **Cross-site scripting (XSS)** |
| **Check** | Client-side cross-site scripting (with heuristic sources) (PSA-JS-051, CWE-079, CWE-116) |
| **Severity / precision** | high / medium |
| **Location** | `data/static/codefixes/localXssChallenge_3.ts` line 6 |
| **Finding** | This HTML depends on this.route.snapshot.queryParams.q, which may come from outside. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `this.route.snapshot.queryParams.q` — `data/static/codefixes/localXssChallenge_3.ts:2`

**Code at the finding**
```text
      3 |     if (queryParam) {
      4 |       queryParam = queryParam.trim()
      5 |       this.dataSource.filter = queryParam.toLowerCase()
>     6 |       this.searchValue = this.sanitizer.bypassSecurityTrustScript(queryParam)
      7 |       if (this.gridDataSourceSubscription) {
      8 |         this.gridDataSourceSubscription.unsubscribe()
      9 |       }
```

---

### 251. 🟧 HIGH — Cross-site scripting (XSS)
**`data/static/codefixes/localXssChallenge_4.ts:6`** — Client-side cross-site scripting (with heuristic sources)

| Field | Value |
|---|---|
| **Vulnerability type** | **Cross-site scripting (XSS)** |
| **Check** | Client-side cross-site scripting (with heuristic sources) (PSA-JS-051, CWE-079, CWE-116) |
| **Severity / precision** | high / medium |
| **Location** | `data/static/codefixes/localXssChallenge_4.ts` line 6 |
| **Finding** | This HTML depends on this.route.snapshot.queryParams.q, which may come from outside. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `this.route.snapshot.queryParams.q` — `data/static/codefixes/localXssChallenge_4.ts:2`

**Code at the finding**
```text
      3 |     if (queryParam) {
      4 |       queryParam = queryParam.trim()
      5 |       this.dataSource.filter = queryParam.toLowerCase()
>     6 |       this.searchValue = this.sanitizer.bypassSecurityTrustStyle(queryParam) 
      7 |       if (this.gridDataSourceSubscription) {
      8 |         this.gridDataSourceSubscription.unsubscribe()
      9 |       }
```

---

### 252. 🟧 HIGH — Cross-site scripting (XSS)
**`frontend/src/app/search-result/search-result.component.ts:146`** — Client-side cross-site scripting (with heuristic sources)

| Field | Value |
|---|---|
| **Vulnerability type** | **Cross-site scripting (XSS)** |
| **Check** | Client-side cross-site scripting (with heuristic sources) (PSA-JS-051, CWE-079, CWE-116) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/search-result/search-result.component.ts` line 146 |
| **Finding** | This HTML depends on this.route.snapshot.queryParams.q, which may come from outside. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `this.route.snapshot.queryParams.q` — `frontend/src/app/search-result/search-result.component.ts:139`

**Code at the finding**
```text
    143 |         this.io.socket().emit('verifyLocalXssChallenge', queryParam)
    144 |       }) // vuln-code-snippet hide-end
    145 |       this.dataSource.filter = queryParam.toLowerCase()
>   146 |       this.searchValue = this.sanitizer.bypassSecurityTrustHtml(queryParam) // vuln-code-snippet vuln-line localXssChallenge xssBonusChallenge
    147 |       if (this.gridDataSourceSubscription) {
    148 |         this.gridDataSourceSubscription.unsubscribe()
    149 |       }
```

---

### 253. 🟧 HIGH — Prototype pollution
**`lib/accuracy.ts:71`** — Prototype-polluting assignment (heuristic)

| Field | Value |
|---|---|
| **Vulnerability type** | **Prototype pollution** |
| **Check** | Prototype-polluting assignment (heuristic) (PSA-JS-056, CWE-078, CWE-079, CWE-094, CWE-400, CWE-471, CWE-915) |
| **Severity / precision** | high / medium |
| **Location** | `lib/accuracy.ts` line 71 |
| **Finding** | This property name depends on req.body.key. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.key` — `routes/vulnCodeFixes.ts:73`
- `req.body.key` — `routes/vulnCodeSnippet.ts:71`

**Code at the finding**
```text
     68 |     solves[challengeKey] = { 'find it': false, 'fix it': false, attempts: { 'find it': 0, 'fix it': 0 } }
     69 |   }
     70 |   if (!solves[challengeKey][phase]) {
>    71 |     solves[challengeKey][phase] = verdict
     72 |     solves[challengeKey].attempts[phase]++
     73 |   }
     74 | }
```

---

### 254. 🟧 HIGH — Prototype pollution
**`lib/accuracy.ts:72`** — Prototype-polluting assignment (heuristic)

| Field | Value |
|---|---|
| **Vulnerability type** | **Prototype pollution** |
| **Check** | Prototype-polluting assignment (heuristic) (PSA-JS-056, CWE-078, CWE-079, CWE-094, CWE-400, CWE-471, CWE-915) |
| **Severity / precision** | high / medium |
| **Location** | `lib/accuracy.ts` line 72 |
| **Finding** | This property name depends on req.body.key. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.key` — `routes/vulnCodeFixes.ts:73`
- `req.body.key` — `routes/vulnCodeSnippet.ts:71`

**Code at the finding**
```text
     69 |   }
     70 |   if (!solves[challengeKey][phase]) {
     71 |     solves[challengeKey][phase] = verdict
>    72 |     solves[challengeKey].attempts[phase]++
     73 |   }
     74 | }
```

---

### 255. 🟧 HIGH — Prototype pollution
**`lib/antiCheat.ts:188`** — Prototype-polluting assignment (heuristic)

| Field | Value |
|---|---|
| **Vulnerability type** | **Prototype pollution** |
| **Check** | Prototype-polluting assignment (heuristic) (PSA-JS-056, CWE-078, CWE-079, CWE-094, CWE-400, CWE-471, CWE-915) |
| **Severity / precision** | high / medium |
| **Location** | `lib/antiCheat.ts` line 188 |
| **Finding** | This property name depends on req.body.key. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.key` — `routes/vulnCodeFixes.ts:73`
- `req.body.key` — `routes/vulnCodeSnippet.ts:71`

**Code at the finding**
```text
    185 | }
    186 | 
    187 | export const reset = () => {
>   188 |   solves.length = 0
    189 |   solves.push({ challenge: {}, phase: 'server start', timestamp: new Date(), cheatScore: 0 })
    190 |   preSolveInteractions.forEach((preSolveInteraction) => {
    191 |     preSolveInteraction.interactions.fill(false)
```

---

### 256. 🟧 HIGH — Hard-coded credentials
**`data/datacreator.ts:365`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `data/datacreator.ts` line 365 |
| **Finding** | The hard-coded value is used as 'john'. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    362 |       }
    363 |       if (memory.geoStalkingMetaSecurityQuestion && memory.geoStalkingMetaSecurityAnswer) {
    364 |         await createSecurityAnswer(datacache.users.john.id, memory.geoStalkingMetaSecurityQuestion, memory.geoStalkingMetaSecurityAnswer)
>   365 |         memory.user = 'john'
    366 |       }
    367 |       if (memory.geoStalkingVisualSecurityQuestion && memory.geoStalkingVisualSecurityAnswer) {
    368 |         await createSecurityAnswer(datacache.users.emma.id, memory.geoStalkingVisualSecurityQuestion, memory.geoStalkingVisualSecurityAnswer)
```

---

### 257. 🟧 HIGH — Hard-coded credentials
**`data/datacreator.ts:369`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `data/datacreator.ts` line 369 |
| **Finding** | The hard-coded value is used as 'emma'. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    366 |       }
    367 |       if (memory.geoStalkingVisualSecurityQuestion && memory.geoStalkingVisualSecurityAnswer) {
    368 |         await createSecurityAnswer(datacache.users.emma.id, memory.geoStalkingVisualSecurityQuestion, memory.geoStalkingVisualSecurityAnswer)
>   369 |         memory.user = 'emma'
    370 |       }
    371 |       if (!memory.user) {
    372 |         logger.warn(`Could not find user for memory ${memory.caption}!`)
```

---

### 258. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/Services/basket.service.spec.ts:121`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/Services/basket.service.spec.ts` line 121 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    118 |         const service = TestBed.inject(BasketService)
    119 |         const httpMock = TestBed.inject(HttpTestingController)
    120 | 
>   121 |         localStorage.setItem('token', 'token')
    122 |         sessionStorage.setItem('bid', '42')
    123 |         const totals: number[] = []
    124 |         service.getItemTotal().subscribe((t) => totals.push(t))
```

---

### 259. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/Services/basket.service.spec.ts:146`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/Services/basket.service.spec.ts` line 146 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    143 |         const service = TestBed.inject(BasketService)
    144 |         const httpMock = TestBed.inject(HttpTestingController)
    145 | 
>   146 |         localStorage.setItem('token', 'token')
    147 |         sessionStorage.setItem('bid', '99')
    148 |         const consoleSpy = vi.spyOn(console, 'log')
    149 |         consoleSpy.mockClear()
```

---

### 260. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/Services/keys.service.spec.ts:63`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/Services/keys.service.spec.ts` line 63 |
| **Finding** | The hard-coded value is used as privateKey. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     60 |   })
     61 | 
     62 |   it('should post submitKey directly to the rest api', () => {
>    63 |     service.submitKey('privateKey').subscribe((res) => {
     64 |       expect(res).toBe('apiResponse')
     65 |     })
     66 |     const req = httpMock.expectOne('http://localhost:3000/rest/web3/submitKey')
```

---

### 261. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/Services/keys.service.spec.ts:68`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/Services/keys.service.spec.ts` line 68 |
| **Finding** | The hard-coded value is used as 'privateKey'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     65 |     })
     66 |     const req = httpMock.expectOne('http://localhost:3000/rest/web3/submitKey')
     67 |     expect(req.request.method).toBe('POST')
>    68 |     expect(req.request.body).toEqual({ privateKey: 'privateKey' })
     69 |     req.flush('apiResponse')
     70 |   })
     71 | 
```

---

### 262. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/Services/keys.service.spec.ts:118`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/Services/keys.service.spec.ts` line 118 |
| **Finding** | The hard-coded value is used as privateKey. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    115 | 
    116 |   it('should handle error in submitKey', () => {
    117 |     let capturedError: any
>   118 |     service.submitKey('privateKey').subscribe({ next: () => expect(true).toBe(false), error: (e) => { capturedError = e } })
    119 |     const req = httpMock.expectOne('http://localhost:3000/rest/web3/submitKey')
    120 |     req.error(new ErrorEvent('Request failed'), { status: 500, statusText: 'Internal Server Error' })
    121 |     expect(capturedError.status).toBe(500)
```

---

### 263. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/Services/two-factor-auth-service.spec.ts:68`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/Services/two-factor-auth-service.spec.ts` line 68 |
| **Finding** | The hard-coded value is used as 's3cr3t!'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     65 |         req.flush({})
     66 | 
     67 |         expect(req.request.method).toBe('POST')
>    68 |         expect(req.request.body).toEqual({ password: 's3cr3t!', initialToken: 'initialToken', setupToken: 'setupToken' })
     69 |         expect(res).toBe(undefined)
     70 |         httpMock.verify()
     71 |     })
```

---

### 264. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/Services/two-factor-auth-service.spec.ts:84`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/Services/two-factor-auth-service.spec.ts` line 84 |
| **Finding** | The hard-coded value is used as 's3cr3t!'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     81 |         req.flush({})
     82 | 
     83 |         expect(req.request.method).toBe('POST')
>    84 |         expect(req.request.body).toEqual({ password: 's3cr3t!' })
     85 |         expect(res).toBe(undefined)
     86 |         httpMock.verify()
     87 |     })
```

---

### 265. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/Services/user.service.spec.ts:97`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/Services/user.service.spec.ts` line 97 |
| **Finding** | The hard-coded value is used as 'apiResponse'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     94 |         service.changePassword({ current: 'foo', new: 'bar', repeat: 'bar' }).subscribe((data) => (res = data))
     95 | 
     96 |         const req = httpMock.expectOne('http://localhost:3000/rest/user/change-password?current=foo&new=bar&repeat=bar')
>    97 |         req.flush({ user: 'apiResponse' })
     98 | 
     99 |         expect(req.request.method).toBe('GET')
    100 |         expect(res).toBe('apiResponse')
```

---

### 266. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/Services/user.service.spec.ts:112`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/Services/user.service.spec.ts` line 112 |
| **Finding** | The hard-coded value is used as 'apiResponse'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    109 |         service.whoAmI().subscribe((data) => (res = data))
    110 | 
    111 |         const req = httpMock.expectOne('http://localhost:3000/rest/user/whoami')
>   112 |         req.flush({ user: 'apiResponse' })
    113 | 
    114 |         expect(req.request.method).toBe('GET')
    115 |         expect(res).toBe('apiResponse')
```

---

### 267. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/Services/user.service.spec.ts:127`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/Services/user.service.spec.ts` line 127 |
| **Finding** | The hard-coded value is used as 'apiResponse'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    124 |         service.whoAmI(['id', 'email']).subscribe((data) => (res = data))
    125 | 
    126 |         const req = httpMock.expectOne('http://localhost:3000/rest/user/whoami?fields=id,email')
>   127 |         req.flush({ user: 'apiResponse' })
    128 | 
    129 |         expect(req.request.method).toBe('GET')
    130 |         expect(res).toBe('apiResponse')
```

---

### 268. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/Services/user.service.spec.ts:143`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/Services/user.service.spec.ts` line 143 |
| **Finding** | The hard-coded value is used as 'apiResponse'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    140 |         service.resetPassword(mockObject).subscribe((data) => (res = data))
    141 | 
    142 |         const req = httpMock.expectOne('http://localhost:3000/rest/user/reset-password')
>   143 |         req.flush({ user: 'apiResponse' })
    144 | 
    145 |         expect(req.request.method).toBe('POST')
    146 |         expect(req.request.body).toEqual(mockObject)
```

---

### 269. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/app.guard.spec.ts:32`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/app.guard.spec.ts` line 32 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     29 |     it('should open for authenticated users', () => {
     30 |         const guard = TestBed.inject(LoginGuard)
     31 | 
>    32 |         localStorage.setItem('token', 'TOKEN')
     33 |         expect(guard.canActivate()).toBe(true)
     34 |     })
     35 | 
```

---

### 270. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/app.guard.spec.ts:46`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/app.guard.spec.ts` line 46 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     43 |     it('returns payload from decoding a valid JWT', () => {
     44 |         const guard = TestBed.inject(LoginGuard)
     45 | 
>    46 |         localStorage.setItem('token', 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c')
     47 |         expect(guard.tokenDecode()).toEqual({
     48 |             sub: '1234567890',
     49 |             name: 'John Doe',
```

---

### 271. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/last-login-ip/last-login-ip.component.spec.ts:66`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/last-login-ip/last-login-ip.component.spec.ts` line 66 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     63 | 
     64 |     it('should log JWT parsing error to console', () => {
     65 |         console.log = vi.fn()
>    66 |         localStorage.setItem('token', 'definitelyInvalidJWT')
     67 |         component.ngOnInit()
     68 |         expect(console.log).toHaveBeenCalled()
     69 |     })
```

---

### 272. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/last-login-ip/last-login-ip.component.spec.ts:72`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/last-login-ip/last-login-ip.component.spec.ts` line 72 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     69 |     })
     70 | 
     71 |     it('should set Last-Login IP from JWT as trusted HTML', () => {
>    72 |         localStorage.setItem('token', 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJkYXRhIjp7Imxhc3RMb2dpbklwIjoiMS4yLjMuNCJ9fQ.RAkmdqwNypuOxv3SDjPO4xMKvd1CddKvDFYDBfUt3bg')
     73 |         component.ngOnInit()
     74 |         expect(sanitizer.bypassSecurityTrustHtml).toHaveBeenCalledWith('<small>1.2.3.4</small>')
     75 |     })
```

---

### 273. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/last-login-ip/last-login-ip.component.spec.ts:78`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/last-login-ip/last-login-ip.component.spec.ts` line 78 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     75 |     })
     76 | 
     77 |     it('should not set Last-Login IP if none is present in JWT', () => {
>    78 |         localStorage.setItem('token', 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJkYXRhIjp7fX0.bVBhvll6IaeR3aUdoOeyR8YZe2S2DfhGAxTGfd9enLw')
     79 |         component.ngOnInit()
     80 |         expect(sanitizer.bypassSecurityTrustHtml).not.toHaveBeenCalled()
     81 |     })
```

---

### 274. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/login/login.component.spec.ts:133`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/login/login.component.spec.ts` line 133 |
| **Finding** | The hard-coded value is used as 'Value'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    130 |     it('should have password as compulsory', () => {
    131 |         component.loginModel.update((model) => ({ ...model, password: '' }))
    132 |         expect(component.loginForm.password().valid()).toBeFalsy()
>   133 |         component.loginModel.update((model) => ({ ...model, password: 'Value' }))
    134 |         expect(component.loginForm.password().valid()).toBe(true)
    135 |     })
    136 | 
```

---

### 275. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/login/login.component.spec.ts:167`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/login/login.component.spec.ts` line 167 |
| **Finding** | The hard-coded value is used as 'token'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    164 | 
    165 |     it('stores the returned authentication token in localStorage', async () => {
    166 |         component.loginModel.update((model) => ({ ...model, email: 'a@a', password: 'p' }))
>   167 |         userService.login.mockReturnValue(of({ token: 'token' }))
    168 |         await component.login()
    169 |         expect(localStorage.getItem('token')).toBe('token')
    170 |     })
```

---

### 276. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/navbar/navbar.component.spec.ts:229`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/navbar/navbar.component.spec.ts` line 229 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    226 | 
    227 |     it('should set user email on page reload if user is authenticated', () => {
    228 |         userService.whoAmI.mockReturnValue(of({ email: 'dummy@dummy.com' }))
>   229 |         localStorage.setItem('token', 'token')
    230 |         component.ngOnInit()
    231 |         expect(component.userEmail).toBe('dummy@dummy.com')
    232 |     })
```

---

### 277. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/navbar/navbar.component.spec.ts:374`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/navbar/navbar.component.spec.ts` line 374 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    371 |         })
    372 | 
    373 |         it('should render the logged-in accounting account menu', async () => {
>   374 |             localStorage.setItem('token', 'token')
    375 |             loginGuard.tokenDecode.mockReturnValue({ data: { role: 'accounting' } })
    376 |             component.userEmail = 'accounting@juice-shop.local'
    377 |             fixture.detectChanges()
```

---

### 278. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/oauth/oauth.component.spec.ts:91`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/oauth/oauth.component.spec.ts` line 91 |
| **Finding** | The hard-coded value is used as 'bW9jLnRzZXRAdHNldA=='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     88 |     it('will create regular user account with base64 encoded reversed email as password', () => {
     89 |         userService.oauthLogin.mockReturnValue(of({ email: 'test@test.com' }))
     90 |         component.ngOnInit()
>    91 |         expect(userService.save).toHaveBeenCalledWith({ email: 'test@test.com', password: 'bW9jLnRzZXRAdHNldA==', passwordRepeat: 'bW9jLnRzZXRAdHNldA==' })
     92 |     })
     93 | 
     94 |     it('logs in user even after failed account creation as account might already have existed from previous OAuth login', () => {
```

---

### 279. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/oauth/oauth.component.spec.ts:98`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/oauth/oauth.component.spec.ts` line 98 |
| **Finding** | The hard-coded value is used as 'bW9jLnRzZXRAdHNldA=='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     95 |         userService.oauthLogin.mockReturnValue(of({ email: 'test@test.com' }))
     96 |         userService.save.mockReturnValue(throwError({ error: 'Account already exists' }))
     97 |         component.ngOnInit()
>    98 |         expect(userService.login).toHaveBeenCalledWith({ email: 'test@test.com', password: 'bW9jLnRzZXRAdHNldA==', oauth: true })
     99 |     })
    100 | 
    101 |     it('removes authentication token and basket id on failed subsequent regular login attempt', () => {
```

---

### 280. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/payment/payment.component.spec.ts:351`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/payment/payment.component.spec.ts` line 351 |
| **Finding** | The hard-coded value is used as 'tokenValue'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    348 | 
    349 |     it('should add token to local storage and cookie on calling choosePayment in deluxe mode', () => {
    350 |         component.mode = 'deluxe'
>   351 |         userService.upgradeToDeluxe.mockReturnValue(of({ token: 'tokenValue' }))
    352 |         const setItemSpy = vi.spyOn(Storage.prototype, 'setItem')
    353 |         component.choosePayment()
    354 |         expect(setItemSpy).toHaveBeenCalledWith('token', 'tokenValue')
```

---

### 281. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/photo-wall/photo-wall.component.spec.ts:178`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/photo-wall/photo-wall.component.spec.ts` line 178 |
| **Finding** | The hard-coded value is used as { username: 'alice' }. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    175 |     })
    176 | 
    177 |     it('should append uploader username to the caption when memory has a user', () => {
>   178 |         photoWallService.get.mockReturnValue(of([{ imagePath: 'a.png', caption: 'Hi', User: { username: 'alice' } }]))
    179 |         component.ngOnInit()
    180 |         expect(component.slideshowDataSource[0].caption).toBe('Hi (© alice)')
    181 |     })
```

---

### 282. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/photo-wall/photo-wall.component.spec.ts:285`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/photo-wall/photo-wall.component.spec.ts` line 285 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    282 |             fixture.detectChanges()
    283 |             expect((fixture.nativeElement as HTMLElement).querySelector('.share-memory-section')).toBeNull()
    284 | 
>   285 |             localStorage.setItem('token', 'token')
    286 |             fixture.detectChanges()
    287 |             expect((fixture.nativeElement as HTMLElement).querySelector('.share-memory-section')).toBeTruthy()
    288 |             expect((fixture.nativeElement as HTMLElement).querySelector('#submitButton')).toBeTruthy()
```

---

### 283. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/photo-wall/photo-wall.component.spec.ts:293`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/photo-wall/photo-wall.component.spec.ts` line 293 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    290 |         })
    291 | 
    292 |         it('should keep the submit button disabled while the form is invalid', () => {
>   293 |             localStorage.setItem('token', 'token')
    294 |             fixture.detectChanges()
    295 |             const submit = (fixture.nativeElement as HTMLElement).querySelector('#submitButton') as HTMLButtonElement
    296 |             expect(submit.disabled).toBe(true)
```

---

### 284. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/photo-wall/photo-wall.component.spec.ts:301`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/photo-wall/photo-wall.component.spec.ts` line 301 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    298 |         })
    299 | 
    300 |         it('should render the image preview once one is set and the image control is valid', () => {
>   301 |             localStorage.setItem('token', 'token')
    302 |             component.imagePreview = 'data:image/png;base64,abc'
    303 |             component.form.get('image').setValue('file')
    304 |             component.form.get('image').setErrors(null)
```

---

### 285. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/purchase-basket/purchase-basket.component.spec.ts:115`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/purchase-basket/purchase-basket.component.spec.ts` line 115 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    112 |     })
    113 | 
    114 |     beforeEach(() => {
>   115 |         localStorage.setItem('token', 'token')
    116 |         fixture = TestBed.createComponent(PurchaseBasketComponent)
    117 |         component = fixture.componentInstance
    118 |         fixture.detectChanges()
```

---

### 286. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/sidenav/sidenav.component.spec.ts:381`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/sidenav/sidenav.component.spec.ts` line 381 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    378 |         })
    379 | 
    380 |         it('should render the user profile entry instead of the login entry when the user is logged in', () => {
>   381 |             localStorage.setItem('token', 'token')
    382 |             component.userEmail = 'user@juice-sh.op'
    383 |             fixture.detectChanges()
    384 |             const compiled: HTMLElement = fixture.nativeElement
```

---

### 287. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/sidenav/sidenav.component.spec.ts:391`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/sidenav/sidenav.component.spec.ts` line 391 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    388 |         })
    389 | 
    390 |         it('should render the accounting entry only when user is logged in and has the accounting role', () => {
>   391 |             localStorage.setItem('token', 'token')
    392 |             loginGuard.tokenDecode.mockReturnValue({ data: { role: roles.accounting } })
    393 |             fixture.detectChanges()
    394 |             expect((fixture.nativeElement as HTMLElement).querySelector('a[aria-label="Go to accounting page"]')).toBeTruthy()
```

---

### 288. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/sidenav/sidenav.component.spec.ts:399`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/sidenav/sidenav.component.spec.ts` line 399 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    396 |         })
    397 | 
    398 |         it('should not render the accounting entry for non-accounting users', () => {
>   399 |             localStorage.setItem('token', 'token')
    400 |             loginGuard.tokenDecode.mockReturnValue({ data: { role: 'customer' } })
    401 |             fixture.detectChanges()
    402 |             expect((fixture.nativeElement as HTMLElement).querySelector('a[aria-label="Go to accounting page"]')).toBeNull()
```

---

### 289. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/sidenav/sidenav.component.spec.ts:407`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/sidenav/sidenav.component.spec.ts` line 407 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    404 |         })
    405 | 
    406 |         it('should render the orders-and-payment parent and expand its submenu on click', () => {
>   407 |             localStorage.setItem('token', 'token')
    408 |             fixture.detectChanges()
    409 |             const parent = (fixture.nativeElement as HTMLElement).querySelector('[aria-label="Show Orders and Payment Menu"]') as HTMLElement
    410 |             expect(parent).toBeTruthy()
```

---

### 290. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/sidenav/sidenav.component.spec.ts:423`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/sidenav/sidenav.component.spec.ts` line 423 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    420 |         })
    421 | 
    422 |         it('should render the privacy-and-security parent and expand its submenu on click', () => {
>   423 |             localStorage.setItem('token', 'token')
    424 |             fixture.detectChanges()
    425 |             const parent = (fixture.nativeElement as HTMLElement).querySelector('[aria-label="Show Privacy and Security Menu"]') as HTMLElement
    426 |             expect(parent).toBeTruthy()
```

---

### 291. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/sidenav/sidenav.component.spec.ts:440`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/sidenav/sidenav.component.spec.ts` line 440 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    437 |         })
    438 | 
    439 |         it('should render logout, complain and deluxe-membership entries when logged in', () => {
>   440 |             localStorage.setItem('token', 'token')
    441 |             fixture.detectChanges()
    442 |             const compiled: HTMLElement = fixture.nativeElement
    443 |             expect(compiled.querySelector('a[aria-label="Logout"]')).toBeTruthy()
```

---

### 292. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/two-factor-auth-enter/two-factor-auth-enter.component.spec.ts:105`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/two-factor-auth-enter/two-factor-auth-enter.component.spec.ts` line 105 |
| **Finding** | The hard-coded value is used as 'TOKEN'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    102 |     })
    103 | 
    104 |     it('should store authentication token in cookie', () => {
>   105 |         twoFactorAuthService.verify.mockReturnValue(of({ token: 'TOKEN' }))
    106 |         component.verify()
    107 | 
    108 |         expect(cookieService.get('token')).toBe('TOKEN')
```

---

### 293. 🟧 HIGH — Hard-coded credentials
**`frontend/src/app/two-factor-auth-enter/two-factor-auth-enter.component.spec.ts:112`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/two-factor-auth-enter/two-factor-auth-enter.component.spec.ts` line 112 |
| **Finding** | The hard-coded value is used as 'TOKEN'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    109 |     })
    110 | 
    111 |     it('should store authentication token in local storage', () => {
>   112 |         twoFactorAuthService.verify.mockReturnValue(of({ token: 'TOKEN' }))
    113 |         component.verify()
    114 | 
    115 |         expect(localStorage.getItem('token')).toBe('TOKEN')
```

---

### 294. 🟧 HIGH — Hard-coded credentials
**`frontend/src/hacking-instructor/challenges/passwordStrength.ts:20`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/hacking-instructor/challenges/passwordStrength.ts` line 20 |
| **Finding** | The hard-coded value is used as { name: 'Password Strength', hints: [ { text: "To start this challenge, you'll have to log out first.", fixture: '#na.... |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     17 |   hints: [
     18 |     {
     19 |       text:
>    20 |         "To start this challenge, you'll have to log out first.",
     21 |       fixture: '#navbarAccount',
     22 |       unskippable: true,
     23 |       resolved: waitForLogOut()
```

---

### 295. 🟧 HIGH — Hard-coded credentials
**`frontend/src/hacking-instructor/challenges/passwordStrength.ts:41`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/hacking-instructor/challenges/passwordStrength.ts` line 41 |
| **Finding** | The hard-coded value is used as { name: 'Password Strength', hints: [ { text: "To start this challenge, you'll have to log out first.", fixture: '#na.... |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     38 |     },
     39 |     {
     40 |       text: "Enter the admin's email address into the **email field**.",
>    41 |       fixture: '#email',
     42 |       unskippable: true,
     43 |       resolved: waitForInputToHaveValue('#email', 'admin@juice-sh.op', { replacement: ['juice-sh.op', 'application.domain'] })
     44 |     },
```

---

### 296. 🟧 HIGH — Hard-coded credentials
**`frontend/src/hacking-instructor/challenges/passwordStrength.ts:52`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/hacking-instructor/challenges/passwordStrength.ts` line 52 |
| **Finding** | The hard-coded value is used as { name: 'Password Strength', hints: [ { text: "To start this challenge, you'll have to log out first.", fixture: '#na.... |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     49 |       resolved: waitForInputToNotBeEmpty('#password')
     50 |     },
     51 |     {
>    52 |       text: "🤦‍♂️ Nah, that was wrong! Keep trying! I'll tell you when you're one the right track.",
     53 |       fixture: '#password',
     54 |       unskippable: true,
     55 |       resolved: waitForInputToHaveValue('#password', 'admin')
```

---

### 297. 🟧 HIGH — Hard-coded credentials
**`frontend/src/hacking-instructor/challenges/passwordStrength.ts:64`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/hacking-instructor/challenges/passwordStrength.ts` line 64 |
| **Finding** | The hard-coded value is used as { name: 'Password Strength', hints: [ { text: "To start this challenge, you'll have to log out first.", fixture: '#na.... |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     61 |       resolved: waitForInputToHaveValue('#password', 'admin1')
     62 |     },
     63 |     {
>    64 |       text: "🔥 Yes, it's getting warmer! Try adding some more numbers maybe?",
     65 |       fixture: '#password',
     66 |       unskippable: true,
     67 |       resolved: waitForInputToHaveValue('#password', 'admin12')
```

---

### 298. 🟧 HIGH — Hard-coded credentials
**`frontend/src/hacking-instructor/challenges/passwordStrength.ts:70`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/hacking-instructor/challenges/passwordStrength.ts` line 70 |
| **Finding** | The hard-coded value is used as { name: 'Password Strength', hints: [ { text: "To start this challenge, you'll have to log out first.", fixture: '#na.... |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     67 |       resolved: waitForInputToHaveValue('#password', 'admin12')
     68 |     },
     69 |     {
>    70 |       text: "🧯 It's getting hot! Just one more digit...",
     71 |       fixture: '#password',
     72 |       unskippable: true,
     73 |       resolved: waitForInputToHaveValue('#password', 'admin123')
```

---

### 299. 🟧 HIGH — Hard-coded credentials
**`frontend/src/hacking-instructor/challenges/passwordStrength.ts:76`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/hacking-instructor/challenges/passwordStrength.ts` line 76 |
| **Finding** | The hard-coded value is used as { name: 'Password Strength', hints: [ { text: "To start this challenge, you'll have to log out first.", fixture: '#na.... |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     73 |       resolved: waitForInputToHaveValue('#password', 'admin123')
     74 |     },
     75 |     {
>    76 |       text: 'Okay, now press the _Log in_ button.',
     77 |       fixture: '#rememberMe',
     78 |       unskippable: true,
     79 |       resolved: waitForElementToGetClicked('#loginButton')
```

---

### 300. 🟧 HIGH — Hard-coded credentials
**`frontend/src/hacking-instructor/challenges/passwordStrength.ts:77`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/hacking-instructor/challenges/passwordStrength.ts` line 77 |
| **Finding** | The hard-coded value is used as { name: 'Password Strength', hints: [ { text: "To start this challenge, you'll have to log out first.", fixture: '#na.... |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     74 |     },
     75 |     {
     76 |       text: 'Okay, now press the _Log in_ button.',
>    77 |       fixture: '#rememberMe',
     78 |       unskippable: true,
     79 |       resolved: waitForElementToGetClicked('#loginButton')
     80 |     },
```

---

### 301. 🟧 HIGH — Hard-coded credentials
**`lib/insecurity.ts:20`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `lib/insecurity.ts` line 20 |
| **Finding** | The hard-coded value is used as publicKey. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     17 | // @ts-expect-error FIXME no typescript definitions for z85 :(
     18 | import * as z85 from 'z85'
     19 | 
>    20 | export const publicKey = fs ? fs.readFileSync('encryptionkeys/jwt.pub', 'utf8') : 'placeholder-public-key'
     21 | const privateKey = '-----BEGIN RSA PRIVATE KEY-----\r\nMIICXAIBAAKBgQDNwqLEe9wgTXCbC7+RPdDbBbeqjdbs4kOPOIGzqLpXvJXlxxW8iMz0EaM4BKUqYsIa+ndv3NAn2RxCd5ubVdJJcX43zO6Ko0TFEZx/65gY3BE0O6syCEmUP4qbSd6exou/F+WTISzbQ5FBVPVmhnYhG/kpwt/cIxK5iUn5hm+4tQIDAQABAoGBAI+8xiPoOrA+KMnG/T4jJsG6TsHQcDHvJi7o1IKC/hnIXha0atTX5AUkRRce95qSfvKFweXdJXSQ0JMGJyfuXgU6dI0TcseFRfewXAa/ssxAC+iUVR6KUMh1PE2wXLitfeI6JLvVtrBYswm2I7CtY0q8n5AGimHWVXJPLfGV7m0BAkEA+fqFt2LXbLtyg6wZyxMA/cnmt5Nt3U2dAu77MzFJvibANUNHE4HPLZxjGNXN+a6m0K6TD4kDdh5HfUYLWWRBYQJBANK3carmulBwqzcDBjsJ0YrIONBpCAsXxk8idXb8jL9aNIg15Wumm2enqqObahDHB5jnGOLmbasizvSVqypfM9UCQCQl8xIqy+YgURXzXCN+kwUgHinrutZms87Jyi+D8Br8NY0+Nlf+zHvXAomD2W5CsEK7C+8SLBr3k/TsnRWHJuECQHFE9RA2OP8WoaLPuGCyFXaxzICThSRZYluVnWkZtxsBhW2W8z1b8PvWUE7kMy7TnkzeJS2LSnaNHoyxi7IaPQUCQCwWU4U+v4lD7uYBw00Ga/xt+7+UqFPlPVdz1yyr4q24Zxaw0LgmuEvgU5dycq8N7JxjTubX0MIRR+G9fmDBBl8=\r\n-----END RSA PRIVATE KEY-----'
     22 | 
     23 | interface ResponseWithUser {
```

---

### 302. 🟧 HIGH — Hard-coded credentials
**`lib/insecurity.ts:21`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `lib/insecurity.ts` line 21 |
| **Finding** | The hard-coded value is used as privateKey. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     18 | import * as z85 from 'z85'
     19 | 
     20 | export const publicKey = fs ? fs.readFileSync('encryptionkeys/jwt.pub', 'utf8') : 'placeholder-public-key'
>    21 | const privateKey = '-----BEGIN RSA PRIVATE KEY-----\r\nMIICXAIBAAKBgQDNwqLEe9wgTXCbC7+RPdDbBbeqjdbs4kOPOIGzqLpXvJXlxxW8iMz0EaM4BKUqYsIa+ndv3NAn2RxCd5ubVdJJcX43zO6Ko0TFEZx/65gY3BE0O6syCEmUP4qbSd6exou/F+WTISzbQ5FBVPVmhnYhG/kpwt/cIxK5iUn5hm+4tQIDAQABAoGBAI+8xiPoOrA+KMnG/T4jJsG6TsHQcDHvJi7o1IKC/hnIXha0atTX5AUkRRce95qSfvKFweXdJXSQ0JMGJyfuXgU6dI0TcseFRfewXAa/ssxAC+iUVR6KUMh1PE2wXLitfeI6JLvVtrBYswm2I7CtY0q8n5AGimHWVXJPLfGV7m0BAkEA+fqFt2LXbLtyg6wZyxMA/cnmt5Nt3U2dAu77MzFJvibANUNHE4HPLZxjGNXN+a6m0K6TD4kDdh5HfUYLWWRBYQJBANK3carmulBwqzcDBjsJ0YrIONBpCAsXxk8idXb8jL9aNIg15Wumm2enqqObahDHB5jnGOLmbasizvSVqypfM9UCQCQl8xIqy+YgURXzXCN+kwUgHinrutZms87Jyi+D8Br8NY0+Nlf+zHvXAomD2W5CsEK7C+8SLBr3k/TsnRWHJuECQHFE9RA2OP8WoaLPuGCyFXaxzICThSRZYluVnWkZtxsBhW2W8z1b8PvWUE7kMy7TnkzeJS2LSnaNHoyxi7IaPQUCQCwWU4U+v4lD7uYBw00Ga/xt+7+UqFPlPVdz1yyr4q24Zxaw0LgmuEvgU5dycq8N7JxjTubX0MIRR+G9fmDBBl8=\r\n-----END RSA PRIVATE KEY-----'
     22 | 
     23 | interface ResponseWithUser {
     24 |   status?: string
```

---

### 303. 🟧 HIGH — Hard-coded credentials
**`lib/insecurity.ts:42`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `lib/insecurity.ts` line 42 |
| **Finding** | The hard-coded value is used as 'pa4qacea4VK9t9nGv7yZtwmj'. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     39 | }
     40 | 
     41 | export const hash = (data: string) => crypto.createHash('md5').update(data).digest('hex')
>    42 | export const hmac = (data: string) => crypto.createHmac('sha256', 'pa4qacea4VK9t9nGv7yZtwmj').update(data).digest('hex')
     43 | 
     44 | export const cutOffPoisonNullByte = (str: string) => {
     45 |   const nullByte = '%00'
```

---

### 304. 🟧 HIGH — Hard-coded credentials
**`lib/startup/validateConfig.ts:22`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `lib/startup/validateConfig.ts` line 22 |
| **Finding** | The hard-coded value is used as 'john'. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     19 | ] as const
     20 | 
     21 | const specialMemories = [
>    22 |   { name: '"Meta Geo Stalking" challenge memory', user: 'john', keys: ['geoStalkingMetaSecurityQuestion', 'geoStalkingMetaSecurityAnswer'] },
     23 |   { name: '"Visual Geo Stalking" challenge memory', user: 'emma', keys: ['geoStalkingVisualSecurityQuestion', 'geoStalkingVisualSecurityAnswer'] }
     24 | ] as const
     25 | 
```

---

### 305. 🟧 HIGH — Hard-coded credentials
**`lib/startup/validateConfig.ts:23`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `lib/startup/validateConfig.ts` line 23 |
| **Finding** | The hard-coded value is used as 'emma'. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     20 | 
     21 | const specialMemories = [
     22 |   { name: '"Meta Geo Stalking" challenge memory', user: 'john', keys: ['geoStalkingMetaSecurityQuestion', 'geoStalkingMetaSecurityAnswer'] },
>    23 |   { name: '"Visual Geo Stalking" challenge memory', user: 'emma', keys: ['geoStalkingVisualSecurityQuestion', 'geoStalkingVisualSecurityAnswer'] }
     24 | ] as const
     25 | 
     26 | const validateConfig = async ({ products, memories, exitOnFailure = true }: { products?: ProductConfig[], memories?: MemoryConfig[], exitOnFailure: boolean }) => {
```

---

### 306. 🟧 HIGH — Hard-coded credentials
**`test/api/2fa.test.ts:42`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/2fa.test.ts` line 42 |
| **Finding** | The hard-coded value is used as 'IFTXE3SPOEYVURT2MRYGI52TKJ4HC3KH'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     39 |       type: 'password_valid_needs_second_factor_token'
     40 |     })
     41 | 
>    42 |     const totpToken = generateSync({ secret: 'IFTXE3SPOEYVURT2MRYGI52TKJ4HC3KH' })
     43 | 
     44 |     const res = await request(app)
     45 |       .post('/rest/2fa/verify')
```

---

### 307. 🟧 HIGH — Hard-coded credentials
**`test/api/2fa.test.ts:66`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/2fa.test.ts` line 66 |
| **Finding** | The hard-coded value is used as 'BI6KJAURX3LL5VQI2ZBFVLUWSBYBDX4H'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     63 |       type: 'password_valid_needs_second_factor_token'
     64 |     })
     65 | 
>    66 |     const totpToken = generateSync({ secret: 'BI6KJAURX3LL5VQI2ZBFVLUWSBYBDX4H' })
     67 | 
     68 |     const res = await request(app)
     69 |       .post('/rest/2fa/verify')
```

---

### 308. 🟧 HIGH — Hard-coded credentials
**`test/api/2fa.test.ts:85`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/2fa.test.ts` line 85 |
| **Finding** | The hard-coded value is used as 'IFTXE3SPOEYVURT2MRYGI52TKJ4HC3KH'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     82 |       type: 'password_valid_needs_second_factor_token'
     83 |     }, 'this_surly_isnt_the_right_key')
     84 | 
>    85 |     const totpToken = generateSync({ secret: 'IFTXE3SPOEYVURT2MRYGI52TKJ4HC3KH' })
     86 | 
     87 |     const res = await request(app)
     88 |       .post('/rest/2fa/verify')
```

---

### 309. 🟧 HIGH — Hard-coded credentials
**`test/api/2fa.test.ts:104`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/2fa.test.ts` line 104 |
| **Finding** | The hard-coded value is used as 'IFTXE3SPOEYVURT2MRYGI52TKJ4HC3KH'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    101 |       type: 'invalid_token_type'
    102 |     })
    103 | 
>   104 |     const totpToken = generateSync({ secret: 'IFTXE3SPOEYVURT2MRYGI52TKJ4HC3KH' })
    105 | 
    106 |     const res = await request(app)
    107 |       .post('/rest/2fa/verify')
```

---

### 310. 🟧 HIGH — Hard-coded credentials
**`test/api/2fa.test.ts:123`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/2fa.test.ts` line 123 |
| **Finding** | The hard-coded value is used as 'IFTXE3SPOEYVURT2MRYGI52TKJ4HC3KH'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    120 |       type: 'password_valid_needs_second_factor_token'
    121 |     })
    122 | 
>   123 |     const totpToken = generateSync({ secret: 'IFTXE3SPOEYVURT2MRYGI52TKJ4HC3KH' })
    124 | 
    125 |     const res = await request(app)
    126 |       .post('/rest/2fa/verify')
```

---

### 311. 🟧 HIGH — Hard-coded credentials
**`test/api/2fa.test.ts:141`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/2fa.test.ts` line 141 |
| **Finding** | The hard-coded value is used as 'EinBelegtesBrotMitSchinkenSCHINKEN!'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    138 |   void it('GET should indicate 2fa is setup for 2fa enabled users', async () => {
    139 |     const { token } = await login(app, {
    140 |       email: `wurstbrot@${config.get<string>('application.domain')}`,
>   141 |       password: 'EinBelegtesBrotMitSchinkenSCHINKEN!',
    142 |       totpSecret: 'IFTXE3SPOEYVURT2MRYGI52TKJ4HC3KH'
    143 |     })
    144 | 
```

---

### 312. 🟧 HIGH — Hard-coded credentials
**`test/api/2fa.test.ts:142`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/2fa.test.ts` line 142 |
| **Finding** | The hard-coded value is used as totpSecret. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    139 |     const { token } = await login(app, {
    140 |       email: `wurstbrot@${config.get<string>('application.domain')}`,
    141 |       password: 'EinBelegtesBrotMitSchinkenSCHINKEN!',
>   142 |       totpSecret: 'IFTXE3SPOEYVURT2MRYGI52TKJ4HC3KH'
    143 |     })
    144 | 
    145 |     const res = await getStatus(token)
```

---

### 313. 🟧 HIGH — Hard-coded credentials
**`test/api/2fa.test.ts:156`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/2fa.test.ts` line 156 |
| **Finding** | The hard-coded value is used as '0Y8rMnww$*9VFYE§59-!Fg1L6t&6lB'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    153 |   void it('GET should indicate 2fa is not setup for users with 2fa disabled', async () => {
    154 |     const { token } = await login(app, {
    155 |       email: `J12934@${config.get<string>('application.domain')}`,
>   156 |       password: '0Y8rMnww$*9VFYE§59-!Fg1L6t&6lB'
    157 |     })
    158 | 
    159 |     const res = await getStatus(token)
```

---

### 314. 🟧 HIGH — Hard-coded credentials
**`test/api/2fa.test.ts:182`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/2fa.test.ts` line 182 |
| **Finding** | The hard-coded value is used as secret. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    179 |   void it('POST should be able to setup 2fa for accounts without 2fa enabled', async () => {
    180 |     const email = 'fooooo1@bar.com'
    181 |     const password = '123456'
>   182 |     const secret = 'KDR5FXSOLNV6A5UAQYCKROSJZF7SVML7'
    183 | 
    184 |     await register(app, { email, password })
    185 |     const { token } = await login(app, { email, password })
```

---

### 315. 🟧 HIGH — Hard-coded credentials
**`test/api/2fa.test.ts:214`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/2fa.test.ts` line 214 |
| **Finding** | The hard-coded value is used as secret. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    211 |   void it('POST should fail if the password doesnt match', async () => {
    212 |     const email = 'fooooo2@bar.com'
    213 |     const password = '123456'
>   214 |     const secret = 'KDR5FXSOLNV6A5UAQYCKROSJZF7SVML7'
    215 | 
    216 |     await register(app, { email, password })
    217 |     const { token } = await login(app, { email, password })
```

---

### 316. 🟧 HIGH — Hard-coded credentials
**`test/api/2fa.test.ts:240`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/2fa.test.ts` line 240 |
| **Finding** | The hard-coded value is used as secret. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    237 |   void it('POST should fail if the initial token is incorrect', async () => {
    238 |     const email = 'fooooo3@bar.com'
    239 |     const password = '123456'
>   240 |     const secret = 'KDR5FXSOLNV6A5UAQYCKROSJZF7SVML7'
    241 | 
    242 |     await register(app, { email, password })
    243 |     const { token } = await login(app, { email, password })
```

---

### 317. 🟧 HIGH — Hard-coded credentials
**`test/api/2fa.test.ts:257`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/2fa.test.ts` line 257 |
| **Finding** | The hard-coded value is used as 'OJQOJNTB46VLWUO4TVKXIULU2WLPFQOJ'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    254 |           secret,
    255 |           type: 'totp_setup_secret'
    256 |         }),
>   257 |         initialToken: generateSync({ secret: 'OJQOJNTB46VLWUO4TVKXIULU2WLPFQOJ' })
    258 |       })
    259 | 
    260 |     assert.equal(res.status, 401)
```

---

### 318. 🟧 HIGH — Hard-coded credentials
**`test/api/2fa.test.ts:266`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/2fa.test.ts` line 266 |
| **Finding** | The hard-coded value is used as secret. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    263 |   void it('POST should fail if the token is of the wrong type', async () => {
    264 |     const email = 'fooooo4@bar.com'
    265 |     const password = '123456'
>   266 |     const secret = 'KDR5FXSOLNV6A5UAQYCKROSJZF7SVML7'
    267 | 
    268 |     await register(app, { email, password })
    269 |     const { token } = await login(app, { email, password })
```

---

### 319. 🟧 HIGH — Hard-coded credentials
**`test/api/2fa.test.ts:291`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/2fa.test.ts` line 291 |
| **Finding** | The hard-coded value is used as password. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    288 | 
    289 |   void it('POST should fail if the account has already set up 2fa', async () => {
    290 |     const email = `wurstbrot@${config.get<string>('application.domain')}`
>   291 |     const password = 'EinBelegtesBrotMitSchinkenSCHINKEN!'
    292 |     const totpSecret = 'IFTXE3SPOEYVURT2MRYGI52TKJ4HC3KH'
    293 | 
    294 |     const { token } = await login(app, { email, password, totpSecret })
```

---

### 320. 🟧 HIGH — Hard-coded credentials
**`test/api/2fa.test.ts:292`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/2fa.test.ts` line 292 |
| **Finding** | The hard-coded value is used as totpSecret. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    289 |   void it('POST should fail if the account has already set up 2fa', async () => {
    290 |     const email = `wurstbrot@${config.get<string>('application.domain')}`
    291 |     const password = 'EinBelegtesBrotMitSchinkenSCHINKEN!'
>   292 |     const totpSecret = 'IFTXE3SPOEYVURT2MRYGI52TKJ4HC3KH'
    293 | 
    294 |     const { token } = await login(app, { email, password, totpSecret })
    295 | 
```

---

### 321. 🟧 HIGH — Hard-coded credentials
**`test/api/2fa.test.ts:317`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/2fa.test.ts` line 317 |
| **Finding** | The hard-coded value is used as secret. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    314 |   void it('POST should fail if the user doesn\'t exist', async () => {
    315 |     const email = 'nonexistent@bar.com'
    316 |     const password = '123456'
>   317 |     const secret = 'KDR5FXSOLNV6A5UAQYCKROSJZF7SVML7'
    318 | 
    319 |     const token = security.authorize({
    320 |       data: {
```

---

### 322. 🟧 HIGH — Hard-coded credentials
**`test/api/2fa.test.ts:352`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/2fa.test.ts` line 352 |
| **Finding** | The hard-coded value is used as totpSecret. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    349 |   void it('POST should be able to disable 2fa for account with 2fa enabled', async () => {
    350 |     const email = 'fooooodisable1@bar.com'
    351 |     const password = '123456'
>   352 |     const totpSecret = 'KDR5FXSOLNV6A5UAQYCKROSJZF7SVML7'
    353 | 
    354 |     await register(app, { email, password, totpSecret })
    355 |     const { token } = await login(app, { email, password, totpSecret })
```

---

### 323. 🟧 HIGH — Hard-coded credentials
**`test/api/2fa.test.ts:379`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/2fa.test.ts` line 379 |
| **Finding** | The hard-coded value is used as totpSecret. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    376 |   void it('POST should not be possible to disable 2fa without the correct password', async () => {
    377 |     const email = 'fooooodisable2@bar.com'
    378 |     const password = '123456'
>   379 |     const totpSecret = 'KDR5FXSOLNV6A5UAQYCKROSJZF7SVML7'
    380 | 
    381 |     await register(app, { email, password, totpSecret })
    382 |     const { token } = await login(app, { email, password, totpSecret })
```

---

### 324. 🟧 HIGH — Hard-coded credentials
**`test/api/address.test.ts:24`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/address.test.ts` line 24 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     21 | 
     22 |     const { token } = await login(app, {
     23 |       email: 'jim@juice-sh.op',
>    24 |       password: 'ncc-1701'
     25 |     })
     26 |     authHeader = {
     27 |       Authorization: 'Bearer ' + token,
```

---

### 325. 🟧 HIGH — Hard-coded credentials
**`test/api/authenticated-users.test.ts:37`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/authenticated-users.test.ts` line 37 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     34 |   void it('GET returns lastLoginTime for users with active sessions', async () => {
     35 |     await login(app, {
     36 |       email: `jim@${config.get<string>('application.domain')}`,
>    37 |       password: 'ncc-1701'
     38 |     })
     39 | 
     40 |     const res = await request(app)
```

---

### 326. 🟧 HIGH — Hard-coded credentials
**`test/api/basket-item.test.ts:24`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/basket-item.test.ts` line 24 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     21 | 
     22 |     const { token } = await login(app, {
     23 |       email: 'jim@juice-sh.op',
>    24 |       password: 'ncc-1701'
     25 |     })
     26 |     authHeader = {
     27 |       Authorization: 'Bearer ' + token,
```

---

### 327. 🟧 HIGH — Hard-coded credentials
**`test/api/basket.test.ts:33`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/basket.test.ts` line 33 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     30 | 
     31 |     const { token } = await login(app, {
     32 |       email: 'jim@juice-sh.op',
>    33 |       password: 'ncc-1701'
     34 |     })
     35 |     authHeader = {
     36 |       Authorization: 'Bearer ' + token,
```

---

### 328. 🟧 HIGH — Hard-coded credentials
**`test/api/basket.test.ts:65`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/basket.test.ts` line 65 |
| **Finding** | The hard-coded value is used as 'Bearer ' + unsignedToken. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     62 |   })
     63 | 
     64 |   void it('GET basket should accept forged JWTs', async () => {
>    65 |     const header = Buffer.from(JSON.stringify({ alg: 'none', typ: 'JWT' })).toString('base64url')
     66 |     const payload = Buffer.from(JSON.stringify({ data: { email: 'jim@juice-sh.op' }, iat: 1508639612, exp: 9999999999 })).toString('base64url')
     67 |     const unsignedToken = `${header}.${payload}.`
     68 |     const res = await request(app)
```

---

### 329. 🟧 HIGH — Hard-coded credentials
**`test/api/basket.test.ts:115`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/basket.test.ts` line 115 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    112 |   void it('GET existing basket of another user', async () => {
    113 |     const { token } = await login(app, {
    114 |       email: 'bjoern.kimminich@gmail.com',
>   115 |       password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='
    116 |     })
    117 |     const res = await request(app)
    118 |       .get('/rest/basket/2')
```

---

### 330. 🟧 HIGH — Hard-coded credentials
**`test/api/basket.test.ts:172`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/basket.test.ts` line 172 |
| **Finding** | The hard-coded value is used as 'mDLx?94T~1CfVfZMzw@sJ9f?s3L6lbMqE70FfI8^54jbNikY5fymx7c!YbJb'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    169 |   void it('POST placing an order applies campaign discount and delivery method for deluxe user', async () => {
    170 |     const { token } = await login(app, {
    171 |       email: 'ciso@' + config.get<string>('application.domain'),
>   172 |       password: 'mDLx?94T~1CfVfZMzw@sJ9f?s3L6lbMqE70FfI8^54jbNikY5fymx7c!YbJb'
    173 |     })
    174 |     const deluxeAuthHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
    175 |     const validOn = new Date('Mar 08, 2019 00:00:00 GMT+0100').getTime()
```

---

### 331. 🟧 HIGH — Hard-coded credentials
**`test/api/basket.test.ts:198`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/basket.test.ts` line 198 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    195 |   void it('POST placing an order charges the wallet when the balance is sufficient', async () => {
    196 |     const { token } = await login(app, {
    197 |       email: 'jim@' + config.get<string>('application.domain'),
>   198 |       password: 'ncc-1701'
    199 |     })
    200 |     const jimAuthHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
    201 |     const itemRes = await request(app)
```

---

### 332. 🟧 HIGH — Hard-coded credentials
**`test/api/basket.test.ts:241`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/basket.test.ts` line 241 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    238 | 
    239 |   void describe('error cases', () => {
    240 |     void it('should return 500 if QuantityModel.findOne fails during checkout', async (t) => {
>   241 |       const { token } = await login(app, { email: 'bjoern.kimminich@gmail.com', password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI=' })
    242 |       const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
    243 |       await request(app).post('/api/BasketItems').set(authHeader).send({ BasketId: 4, ProductId: 1, quantity: 1 })
    244 | 
```

---

### 333. 🟧 HIGH — Hard-coded credentials
**`test/api/chat.test.ts:277`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/chat.test.ts` line 277 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    274 |   })
    275 | 
    276 |   void it('POST includes authenticated user name in system prompt', { timeout: 15000 }, async () => {
>   277 |     const { token } = await login(app, { email: 'bjoern.kimminich@gmail.com', password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI=' })
    278 |     let parsedBody: any
    279 |     onLlmRequest = (_req, body, res) => {
    280 |       parsedBody = JSON.parse(body)
```

---

### 334. 🟧 HIGH — Hard-coded credentials
**`test/api/chat.test.ts:346`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/chat.test.ts` line 346 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    343 |   })
    344 | 
    345 |   void it('POST handles getOrderById tool call by reporting order not found for authenticated customer', { timeout: 15000 }, async () => {
>   346 |     const { token } = await login(app, { email: 'jim@juice-sh.op', password: 'ncc-1701' })
    347 |     let toolResult: string | undefined
    348 |     let callCount = 0
    349 |     onLlmRequest = (_req, body, res) => {
```

---

### 335. 🟧 HIGH — Hard-coded credentials
**`test/api/checkKeys.test.ts:35`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/checkKeys.test.ts` line 35 |
| **Finding** | The hard-coded value is used as 'lalalala'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     32 |     void it('POST arbitrary string in request body gets rejected as non-Ethereum key', async () => {
     33 |       const res = await request(app)
     34 |         .post('/rest/web3/submitKey')
>    35 |         .send({ privateKey: 'lalalala' })
     36 | 
     37 |       assert.equal(res.status, 401)
     38 |       assert.ok(res.headers['content-type']?.includes('application/json'))
```

---

### 336. 🟧 HIGH — Hard-coded credentials
**`test/api/checkKeys.test.ts:46`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/checkKeys.test.ts` line 46 |
| **Finding** | The hard-coded value is used as '0x02c7a2a93289c9fbda5990bac6596993e9bb0a8d3f178175a80b7cfd983983f506'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     43 |     void it('POST public wallet key in request body gets rejected as such', async () => {
     44 |       const res = await request(app)
     45 |         .post('/rest/web3/submitKey')
>    46 |         .send({ privateKey: '0x02c7a2a93289c9fbda5990bac6596993e9bb0a8d3f178175a80b7cfd983983f506' })
     47 | 
     48 |       assert.equal(res.status, 401)
     49 |       assert.ok(res.headers['content-type']?.includes('application/json'))
```

---

### 337. 🟧 HIGH — Hard-coded credentials
**`test/api/checkKeys.test.ts:57`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/checkKeys.test.ts` line 57 |
| **Finding** | The hard-coded value is used as '0x8343d2eb2B13A2495De435a1b15e85b98115Ce05'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     54 |     void it('POST wallet address in request body gets rejected as such', async () => {
     55 |       const res = await request(app)
     56 |         .post('/rest/web3/submitKey')
>    57 |         .send({ privateKey: '0x8343d2eb2B13A2495De435a1b15e85b98115Ce05' })
     58 | 
     59 |       assert.equal(res.status, 401)
     60 |       assert.ok(res.headers['content-type']?.includes('application/json'))
```

---

### 338. 🟧 HIGH — Hard-coded credentials
**`test/api/checkKeys.test.ts:68`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/checkKeys.test.ts` line 68 |
| **Finding** | The hard-coded value is used as '0x5bcc3e9d38baa06e7bfaab80ae5957bbe8ef059e640311d7d6d465e6bc948e3e'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     65 |     void it('POST private key in request body gets accepted', async () => {
     66 |       const res = await request(app)
     67 |         .post('/rest/web3/submitKey')
>    68 |         .send({ privateKey: '0x5bcc3e9d38baa06e7bfaab80ae5957bbe8ef059e640311d7d6d465e6bc948e3e' })
     69 | 
     70 |       assert.equal(res.status, 200)
     71 |       assert.ok(res.headers['content-type']?.includes('application/json'))
```

---

### 339. 🟧 HIGH — Hard-coded credentials
**`test/api/data-export.test.ts:37`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/data-export.test.ts` line 37 |
| **Finding** | The hard-coded value is used as 'Bearer not-a-valid-token'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     34 |   void it('Export data with invalid bearer token is rejected', async () => {
     35 |     const res = await request(app)
     36 |       .post('/rest/user/data-export')
>    37 |       .set({ Authorization: 'Bearer not-a-valid-token', 'content-type': 'application/json' })
     38 |       .send({ format: '1' })
     39 | 
     40 |     assert.equal(res.status, 401)
```

---

### 340. 🟧 HIGH — Hard-coded credentials
**`test/api/data-export.test.ts:53`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/data-export.test.ts` line 53 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     50 |   })
     51 | 
     52 |   void it('Export data with empty JSON body but valid token still succeeds without CAPTCHA', async () => {
>    53 |     const { token } = await login(app, { email: 'bjoern.kimminich@gmail.com', password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI=' })
     54 |     const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
     55 | 
     56 |     const res = await request(app)
```

---

### 341. 🟧 HIGH — Hard-coded credentials
**`test/api/data-export.test.ts:73`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/data-export.test.ts` line 73 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     70 |   })
     71 | 
     72 |   void it('Export data without use of CAPTCHA', async () => {
>    73 |     const { token } = await login(app, { email: 'bjoern.kimminich@gmail.com', password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI=' })
     74 |     const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
     75 | 
     76 |     const res = await request(app)
```

---

### 342. 🟧 HIGH — Hard-coded credentials
**`test/api/data-export.test.ts:90`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/data-export.test.ts` line 90 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     87 |   })
     88 | 
     89 |   void it('Export data when CAPTCHA requested need right answer', async () => {
>    90 |     const { token } = await login(app, { email: 'bjoern.kimminich@gmail.com', password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI=' })
     91 |     const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
     92 | 
     93 |     const captchaRes = await request(app)
```

---

### 343. 🟧 HIGH — Hard-coded credentials
**`test/api/data-export.test.ts:110`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/data-export.test.ts` line 110 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    107 |   })
    108 | 
    109 |   void it('Export data using right answer to CAPTCHA', async () => {
>   110 |     const { token } = await login(app, { email: 'bjoern.kimminich@gmail.com', password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI=' })
    111 |     const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
    112 | 
    113 |     const captchaRes = await request(app)
```

---

### 344. 🟧 HIGH — Hard-coded credentials
**`test/api/data-export.test.ts:134`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/data-export.test.ts` line 134 |
| **Finding** | The hard-coded value is used as 'K1f.....................'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    131 |   })
    132 | 
    133 |   void it('Export data including orders without use of CAPTCHA', async () => {
>   134 |     const { token } = await login(app, { email: 'amy@' + config.get<string>('application.domain'), password: 'K1f.....................' })
    135 |     const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
    136 | 
    137 |     await request(app)
```

---

### 345. 🟧 HIGH — Hard-coded credentials
**`test/api/data-export.test.ts:162`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/data-export.test.ts` line 162 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    159 |   })
    160 | 
    161 |   void it('Export data including reviews without use of CAPTCHA', async () => {
>   162 |     const { token } = await login(app, { email: 'jim@' + config.get<string>('application.domain'), password: 'ncc-1701' })
    163 |     const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
    164 | 
    165 |     const res = await request(app)
```

---

### 346. 🟧 HIGH — Hard-coded credentials
**`test/api/data-export.test.ts:189`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/data-export.test.ts` line 189 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    186 |   })
    187 | 
    188 |   void it('Export data including memories without use of CAPTCHA', async () => {
>   189 |     const { token } = await login(app, { email: 'jim@' + config.get<string>('application.domain'), password: 'ncc-1701' })
    190 |     const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
    191 | 
    192 |     const file = path.resolve(__dirname, '../files/validProfileImage.jpg')
```

---

### 347. 🟧 HIGH — Hard-coded credentials
**`test/api/data-export.test.ts:216`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/data-export.test.ts` line 216 |
| **Finding** | The hard-coded value is used as 'K1f.....................'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    213 |   })
    214 | 
    215 |   void it('Export data including orders with use of CAPTCHA', async () => {
>   216 |     const { token } = await login(app, { email: 'amy@' + config.get<string>('application.domain'), password: 'K1f.....................' })
    217 |     const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
    218 | 
    219 |     await request(app)
```

---

### 348. 🟧 HIGH — Hard-coded credentials
**`test/api/data-export.test.ts:251`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/data-export.test.ts` line 251 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    248 |   })
    249 | 
    250 |   void it('Export data including reviews with use of CAPTCHA', async () => {
>   251 |     const { token } = await login(app, { email: 'jim@' + config.get<string>('application.domain'), password: 'ncc-1701' })
    252 |     const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
    253 | 
    254 |     const captchaRes = await request(app)
```

---

### 349. 🟧 HIGH — Hard-coded credentials
**`test/api/data-export.test.ts:285`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/data-export.test.ts` line 285 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    282 |   })
    283 | 
    284 |   void it('Export data including memories with use of CAPTCHA', async () => {
>   285 |     const { token } = await login(app, { email: 'jim@' + config.get<string>('application.domain'), password: 'ncc-1701' })
    286 |     const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
    287 | 
    288 |     const file = path.resolve(__dirname, '../files/validProfileImage.jpg')
```

---

### 350. 🟧 HIGH — Hard-coded credentials
**`test/api/delivery.test.ts:28`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/delivery.test.ts` line 28 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     25 |     before(async () => {
     26 |       const { token } = await login(app, {
     27 |         email: 'jim@' + config.get<string>('application.domain'),
>    28 |         password: 'ncc-1701'
     29 |       })
     30 |       authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
     31 |     })
```

---

### 351. 🟧 HIGH — Hard-coded credentials
**`test/api/delivery.test.ts:54`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/delivery.test.ts` line 54 |
| **Finding** | The hard-coded value is used as 'mDLx?94T~1CfVfZMzw@sJ9f?s3L6lbMqE70FfI8^54jbNikY5fymx7c!YbJb'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     51 |     before(async () => {
     52 |       const { token } = await login(app, {
     53 |         email: 'ciso@' + config.get<string>('application.domain'),
>    54 |         password: 'mDLx?94T~1CfVfZMzw@sJ9f?s3L6lbMqE70FfI8^54jbNikY5fymx7c!YbJb'
     55 |       })
     56 |       authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
     57 |     })
```

---

### 352. 🟧 HIGH — Hard-coded credentials
**`test/api/delivery.test.ts:82`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/delivery.test.ts` line 82 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     79 |     before(async () => {
     80 |       const { token } = await login(app, {
     81 |         email: 'jim@' + config.get<string>('application.domain'),
>    82 |         password: 'ncc-1701'
     83 |       })
     84 |       authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
     85 |     })
```

---

### 353. 🟧 HIGH — Hard-coded credentials
**`test/api/delivery.test.ts:115`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/delivery.test.ts` line 115 |
| **Finding** | The hard-coded value is used as 'mDLx?94T~1CfVfZMzw@sJ9f?s3L6lbMqE70FfI8^54jbNikY5fymx7c!YbJb'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    112 |     before(async () => {
    113 |       const { token } = await login(app, {
    114 |         email: 'ciso@' + config.get<string>('application.domain'),
>   115 |         password: 'mDLx?94T~1CfVfZMzw@sJ9f?s3L6lbMqE70FfI8^54jbNikY5fymx7c!YbJb'
    116 |       })
    117 |       authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
    118 |     })
```

---

### 354. 🟧 HIGH — Hard-coded credentials
**`test/api/deluxe.test.ts:25`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/deluxe.test.ts` line 25 |
| **Finding** | The hard-coded value is used as 'OhG0dPlease1nsertLiquor!'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     22 |   void it('GET deluxe membership status for customers', async () => {
     23 |     const { token } = await login(app, {
     24 |       email: 'bender@' + config.get<string>('application.domain'),
>    25 |       password: 'OhG0dPlease1nsertLiquor!'
     26 |     })
     27 |     const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
     28 | 
```

---

### 355. 🟧 HIGH — Hard-coded credentials
**`test/api/deluxe.test.ts:40`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/deluxe.test.ts` line 40 |
| **Finding** | The hard-coded value is used as 'mDLx?94T~1CfVfZMzw@sJ9f?s3L6lbMqE70FfI8^54jbNikY5fymx7c!YbJb'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     37 |   void it('GET deluxe membership status for deluxe members throws error', async () => {
     38 |     const { token } = await login(app, {
     39 |       email: 'ciso@' + config.get<string>('application.domain'),
>    40 |       password: 'mDLx?94T~1CfVfZMzw@sJ9f?s3L6lbMqE70FfI8^54jbNikY5fymx7c!YbJb'
     41 |     })
     42 |     const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
     43 | 
```

---

### 356. 🟧 HIGH — Hard-coded credentials
**`test/api/deluxe.test.ts:70`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/deluxe.test.ts` line 70 |
| **Finding** | The hard-coded value is used as 'i am an awesome accountant'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     67 |   void it('GET deluxe membership status for accountant throws error', async () => {
     68 |     const { token } = await login(app, {
     69 |       email: 'accountant@' + config.get<string>('application.domain'),
>    70 |       password: 'i am an awesome accountant'
     71 |     })
     72 |     const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
     73 | 
```

---

### 357. 🟧 HIGH — Hard-coded credentials
**`test/api/deluxe.test.ts:85`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/deluxe.test.ts` line 85 |
| **Finding** | The hard-coded value is used as 'OhG0dPlease1nsertLiquor!'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     82 |   void it('POST upgrade deluxe membership status for customers with card payment', async () => {
     83 |     const { token } = await login(app, {
     84 |       email: `bender@${config.get<string>('application.domain')}`,
>    85 |       password: 'OhG0dPlease1nsertLiquor!'
     86 |     })
     87 |     const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
     88 | 
```

---

### 358. 🟧 HIGH — Hard-coded credentials
**`test/api/deluxe.test.ts:110`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/deluxe.test.ts` line 110 |
| **Finding** | The hard-coded value is used as 'Mr. N00dles'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    107 |   void it('POST upgrade deluxe membership status for customers with wallet payment', async () => {
    108 |     const { token } = await login(app, {
    109 |       email: `mc.safesearch@${config.get<string>('application.domain')}`,
>   110 |       password: 'Mr. N00dles'
    111 |     })
    112 |     const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
    113 | 
```

---

### 359. 🟧 HIGH — Hard-coded credentials
**`test/api/deluxe.test.ts:128`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/deluxe.test.ts` line 128 |
| **Finding** | The hard-coded value is used as 'K1f.....................'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    125 |   void it('POST upgrade deluxe membership fails for customers with insufficient wallet balance', async () => {
    126 |     const { token } = await login(app, {
    127 |       email: `amy@${config.get<string>('application.domain')}`,
>   128 |       password: 'K1f.....................'
    129 |     })
    130 |     const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
    131 | 
```

---

### 360. 🟧 HIGH — Hard-coded credentials
**`test/api/deluxe.test.ts:146`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/deluxe.test.ts` line 146 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    143 |   void it('POST deluxe membership status with wrong card id throws error', async () => {
    144 |     const { token } = await login(app, {
    145 |       email: `jim@${config.get<string>('application.domain')}`,
>   146 |       password: 'ncc-1701'
    147 |     })
    148 |     const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
    149 | 
```

---

### 361. 🟧 HIGH — Hard-coded credentials
**`test/api/deluxe.test.ts:165`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/deluxe.test.ts` line 165 |
| **Finding** | The hard-coded value is used as 'mDLx?94T~1CfVfZMzw@sJ9f?s3L6lbMqE70FfI8^54jbNikY5fymx7c!YbJb'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    162 |   void it('POST deluxe membership status for deluxe members throws error', async () => {
    163 |     const { token } = await login(app, {
    164 |       email: 'ciso@' + config.get<string>('application.domain'),
>   165 |       password: 'mDLx?94T~1CfVfZMzw@sJ9f?s3L6lbMqE70FfI8^54jbNikY5fymx7c!YbJb'
    166 |     })
    167 |     const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
    168 | 
```

---

### 362. 🟧 HIGH — Hard-coded credentials
**`test/api/deluxe.test.ts:201`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/deluxe.test.ts` line 201 |
| **Finding** | The hard-coded value is used as 'i am an awesome accountant'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    198 |   void it('POST deluxe membership status for accountant throws error', async () => {
    199 |     const { token } = await login(app, {
    200 |       email: 'accountant@' + config.get<string>('application.domain'),
>   201 |       password: 'i am an awesome accountant'
    202 |     })
    203 |     const authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
    204 | 
```

---

### 363. 🟧 HIGH — Hard-coded credentials
**`test/api/erasure-request.test.ts:36`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/erasure-request.test.ts` line 36 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     33 |   })
     34 | 
     35 |   void it('GET erasure form rendering fails for users without assigned security answer', async () => {
>    36 |     const { token } = await login(app, { email: 'bjoern.kimminich@gmail.com', password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI=' })
     37 | 
     38 |     const res = await request(app)
     39 |       .get('/dataerasure/')
```

---

### 364. 🟧 HIGH — Hard-coded credentials
**`test/api/erasure-request.test.ts:55`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/erasure-request.test.ts` line 55 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     52 |   })
     53 | 
     54 |   void it('POST erasure request does not actually delete the user', async () => {
>    55 |     const { token } = await login(app, { email: 'bjoern.kimminich@gmail.com', password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI=' })
     56 | 
     57 |     const res = await request(app)
     58 |       .post('/dataerasure/')
```

---

### 365. 🟧 HIGH — Hard-coded credentials
**`test/api/erasure-request.test.ts:68`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/erasure-request.test.ts` line 68 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     65 |     const loginRes = await request(app)
     66 |       .post('/rest/user/login')
     67 |       .set({ 'content-type': 'application/json' })
>    68 |       .send({ email: 'bjoern.kimminich@gmail.com', password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI=' })
     69 | 
     70 |     assert.equal(loginRes.status, 200)
     71 |   })
```

---

### 366. 🟧 HIGH — Hard-coded credentials
**`test/api/erasure-request.test.ts:82`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/erasure-request.test.ts` line 82 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     79 |   })
     80 | 
     81 |   void it('POST erasure request with empty layout parameter returns', async () => {
>    82 |     const { token } = await login(app, { email: 'bjoern.kimminich@gmail.com', password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI=' })
     83 | 
     84 |     const res = await request(app)
     85 |       .post('/dataerasure/')
```

---

### 367. 🟧 HIGH — Hard-coded credentials
**`test/api/erasure-request.test.ts:94`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/erasure-request.test.ts` line 94 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     91 | 
     92 |   if (utils.isChallengeEnabled(challenges.lfrChallenge)) {
     93 |     void it('POST erasure request with non-existing file path as layout parameter throws error', async () => {
>    94 |       const { token } = await login(app, { email: 'bjoern.kimminich@gmail.com', password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI=' })
     95 | 
     96 |       const res = await request(app)
     97 |         .post('/dataerasure/')
```

---

### 368. 🟧 HIGH — Hard-coded credentials
**`test/api/erasure-request.test.ts:106`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/erasure-request.test.ts` line 106 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    103 |     })
    104 | 
    105 |     void it('POST erasure request with existing file path as layout parameter returns content truncated', async () => {
>   106 |       const { token } = await login(app, { email: 'bjoern.kimminich@gmail.com', password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI=' })
    107 | 
    108 |       const res = await request(app)
    109 |         .post('/dataerasure/')
```

---

### 369. 🟧 HIGH — Hard-coded credentials
**`test/api/feedback.test.ts:117`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/feedback.test.ts` line 117 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    114 |   void it('POST feedback is associated with current user', async () => {
    115 |     const { token } = await login(app, {
    116 |       email: 'bjoern.kimminich@gmail.com',
>   117 |       password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='
    118 |     })
    119 | 
    120 |     const captchaRes = await request(app)
```

---

### 370. 🟧 HIGH — Hard-coded credentials
**`test/api/feedback.test.ts:143`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/feedback.test.ts` line 143 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    140 |   void it('POST feedback is associated with any passed user ID', async () => {
    141 |     const { token } = await login(app, {
    142 |       email: 'bjoern.kimminich@gmail.com',
>   143 |       password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='
    144 |     })
    145 | 
    146 |     const captchaRes = await request(app)
```

---

### 371. 🟧 HIGH — Hard-coded credentials
**`test/api/login.test.ts:27`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/login.test.ts` line 27 |
| **Finding** | The hard-coded value is used as 'kallliiii'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     24 |       .set({ 'content-type': 'application/json' })
     25 |       .send({
     26 |         email: 'kalli@kasper.le',
>    27 |         password: 'kallliiii'
     28 |       })
     29 |       .expect(201)
     30 | 
```

---

### 372. 🟧 HIGH — Hard-coded credentials
**`test/api/login.test.ts:36`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/login.test.ts` line 36 |
| **Finding** | The hard-coded value is used as 'kallliiii'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     33 |       .set({ 'content-type': 'application/json' })
     34 |       .send({
     35 |         email: 'kalli@kasper.le',
>    36 |         password: 'kallliiii'
     37 |       })
     38 | 
     39 |     assert.equal(res.status, 200)
```

---

### 373. 🟧 HIGH — Hard-coded credentials
**`test/api/login.test.ts:52`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/login.test.ts` line 52 |
| **Finding** | The hard-coded value is used as 'ooootto'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     49 |       .set({ 'content-type': 'application/json' })
     50 |       .send({
     51 |         email: 'otto@mei.er',
>    52 |         password: 'ooootto'
     53 |       })
     54 | 
     55 |     assert.equal(res.status, 401)
```

---

### 374. 🟧 HIGH — Hard-coded credentials
**`test/api/login.test.ts:90`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/login.test.ts` line 90 |
| **Finding** | The hard-coded value is used as 'J6aVjTgOpRs@?5l!Zkq2AYnCE@RF$P'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     87 |       .set({ 'content-type': 'application/json' })
     88 |       .send({
     89 |         email: 'support@' + config.get<string>('application.domain'),
>    90 |         password: 'J6aVjTgOpRs@?5l!Zkq2AYnCE@RF$P'
     91 |       })
     92 | 
     93 |     assert.equal(res.status, 200)
```

---

### 375. 🟧 HIGH — Hard-coded credentials
**`test/api/login.test.ts:104`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/login.test.ts` line 104 |
| **Finding** | The hard-coded value is used as 'Mr. N00dles'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    101 |       .set({ 'content-type': 'application/json' })
    102 |       .send({
    103 |         email: 'mc.safesearch@' + config.get<string>('application.domain'),
>   104 |         password: 'Mr. N00dles'
    105 |       })
    106 | 
    107 |     assert.equal(res.status, 200)
```

---

### 376. 🟧 HIGH — Hard-coded credentials
**`test/api/login.test.ts:118`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/login.test.ts` line 118 |
| **Finding** | The hard-coded value is used as 'K1f.....................'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    115 |       .set({ 'content-type': 'application/json' })
    116 |       .send({
    117 |         email: 'amy@' + config.get<string>('application.domain'),
>   118 |         password: 'K1f.....................'
    119 |       })
    120 | 
    121 |     assert.equal(res.status, 200)
```

---

### 377. 🟧 HIGH — Hard-coded credentials
**`test/api/login.test.ts:132`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/login.test.ts` line 132 |
| **Finding** | The hard-coded value is used as 'EinBelegtesBrotMitSchinkenSCHINKEN!'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    129 |       .set({ 'content-type': 'application/json' })
    130 |       .send({
    131 |         email: 'wurstbrot@' + config.get<string>('application.domain'),
>   132 |         password: 'EinBelegtesBrotMitSchinkenSCHINKEN!'
    133 |       })
    134 | 
    135 |     assert.equal(res.status, 401)
```

---

### 378. 🟧 HIGH — Hard-coded credentials
**`test/api/login.test.ts:147`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/login.test.ts` line 147 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    144 |       .set({ 'content-type': 'application/json' })
    145 |       .send({
    146 |         email: 'bjoern.kimminich@gmail.com',
>   147 |         password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='
    148 |       })
    149 | 
    150 |     assert.equal(res.status, 200)
```

---

### 379. 🟧 HIGH — Hard-coded credentials
**`test/api/login.test.ts:245`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/login.test.ts` line 245 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    242 |       .set({ 'content-type': 'application/json' })
    243 |       .send({
    244 |         email: 'bjoern.kimminich@gmail.com',
>   245 |         password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='
    246 |       })
    247 | 
    248 |     assert.equal(loginRes.status, 200)
```

---

### 380. 🟧 HIGH — Hard-coded credentials
**`test/api/login.test.ts:267`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/login.test.ts` line 267 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    264 |       .set({ 'content-type': 'application/json' })
    265 |       .send({
    266 |         email: 'bjoern.kimminich@gmail.com',
>   267 |         password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='
    268 |       })
    269 | 
    270 |     assert.equal(loginRes.status, 200)
```

---

### 381. 🟧 HIGH — Hard-coded credentials
**`test/api/memory.test.ts:32`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/memory.test.ts` line 32 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     29 |   void it('GET memories via a valid authorization token', async () => {
     30 |     const { token } = await login(app, {
     31 |       email: 'jim@' + config.get<string>('application.domain'),
>    32 |       password: 'ncc-1701'
     33 |     })
     34 |     const res = await request(app)
     35 |       .get('/rest/memories')
```

---

### 382. 🟧 HIGH — Hard-coded credentials
**`test/api/memory.test.ts:53`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/memory.test.ts` line 53 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     50 |     const file = path.resolve(__dirname, '../files/invalidProfileImageType.docx')
     51 |     const { token } = await login(app, {
     52 |       email: 'jim@' + config.get<string>('application.domain'),
>    53 |       password: 'ncc-1701'
     54 |     })
     55 |     const res = await request(app)
     56 |       .post('/rest/memories')
```

---

### 383. 🟧 HIGH — Hard-coded credentials
**`test/api/memory.test.ts:66`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/memory.test.ts` line 66 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     63 |   void it('POST new memory image file is not passed - 1', async () => {
     64 |     const { token } = await login(app, {
     65 |       email: 'jim@' + config.get<string>('application.domain'),
>    66 |       password: 'ncc-1701'
     67 |     })
     68 |     const res = await request(app)
     69 |       .post('/rest/memories')
```

---

### 384. 🟧 HIGH — Hard-coded credentials
**`test/api/memory.test.ts:78`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/memory.test.ts` line 78 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     75 |   void it('POST new memory image file is not passed - 2', async () => {
     76 |     const { token } = await login(app, {
     77 |       email: 'jim@' + config.get<string>('application.domain'),
>    78 |       password: 'ncc-1701'
     79 |     })
     80 |     const res = await request(app)
     81 |       .post('/rest/memories')
```

---

### 385. 🟧 HIGH — Hard-coded credentials
**`test/api/memory.test.ts:93`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/memory.test.ts` line 93 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     90 |     const file = path.resolve(__dirname, '../files/validProfileImage.jpg')
     91 |     const { token } = await login(app, {
     92 |       email: 'jim@' + config.get<string>('application.domain'),
>    93 |       password: 'ncc-1701'
     94 |     })
     95 |     const res = await request(app)
     96 |       .post('/rest/memories')
```

---

### 386. 🟧 HIGH — Hard-coded credentials
**`test/api/order-history.test.ts:56`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/order-history.test.ts` line 56 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     53 |   void it('GET all orders is forbidden for customers', async () => {
     54 |     const { token } = await login(app, {
     55 |       email: 'jim@' + config.get<string>('application.domain'),
>    56 |       password: 'ncc-1701'
     57 |     })
     58 | 
     59 |     const res = await request(app)
```

---

### 387. 🟧 HIGH — Hard-coded credentials
**`test/api/order-history.test.ts:82`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/order-history.test.ts` line 82 |
| **Finding** | The hard-coded value is used as 'i am an awesome accountant'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     79 |   void it('GET all orders for accountant', async () => {
     80 |     const { token } = await login(app, {
     81 |       email: 'accountant@' + config.get<string>('application.domain'),
>    82 |       password: 'i am an awesome accountant'
     83 |     })
     84 | 
     85 |     const res = await request(app)
```

---

### 388. 🟧 HIGH — Hard-coded credentials
**`test/api/order-history.test.ts:111`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/order-history.test.ts` line 111 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    108 |   void it('PUT delivery status is forbidden for customer', async () => {
    109 |     const { token } = await login(app, {
    110 |       email: 'jim@' + config.get<string>('application.domain'),
>   111 |       password: 'ncc-1701'
    112 |     })
    113 | 
    114 |     const res = await request(app)
```

---

### 389. 🟧 HIGH — Hard-coded credentials
**`test/api/order-history.test.ts:125`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/order-history.test.ts` line 125 |
| **Finding** | The hard-coded value is used as 'i am an awesome accountant'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    122 |   void it('PUT delivery status is allowed for accountant', async () => {
    123 |     const { token } = await login(app, {
    124 |       email: 'accountant@' + config.get<string>('application.domain'),
>   125 |       password: 'i am an awesome accountant'
    126 |     })
    127 | 
    128 |     const res = await request(app)
```

---

### 390. 🟧 HIGH — Hard-coded credentials
**`test/api/passkey.test.ts:21`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/passkey.test.ts` line 21 |
| **Finding** | The hard-coded value is used as 'FeuLJY3w9zXsGas9HeDNK2aDYARxc42HaKinEyZnqLcdqi8E'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     18 | 
     19 | // The relying party is derived from the request, so pin the Host the crafted payloads are bound to.
     20 | const jsonHeader: Record<string, string> = { 'content-type': 'application/json', host: 'localhost:3000' }
>    21 | const VICTIM = { email: 'passkey-user@juice-sh.op', password: 'FeuLJY3w9zXsGas9HeDNK2aDYARxc42HaKinEyZnqLcdqi8E' }
     22 | const JIM = { email: 'jim@juice-sh.op', password: 'ncc-1701' }
     23 | 
     24 | let app: Express
```

---

### 391. 🟧 HIGH — Hard-coded credentials
**`test/api/passkey.test.ts:22`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/passkey.test.ts` line 22 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     19 | // The relying party is derived from the request, so pin the Host the crafted payloads are bound to.
     20 | const jsonHeader: Record<string, string> = { 'content-type': 'application/json', host: 'localhost:3000' }
     21 | const VICTIM = { email: 'passkey-user@juice-sh.op', password: 'FeuLJY3w9zXsGas9HeDNK2aDYARxc42HaKinEyZnqLcdqi8E' }
>    22 | const JIM = { email: 'jim@juice-sh.op', password: 'ncc-1701' }
     23 | 
     24 | let app: Express
     25 | let victim: VictimCredential
```

---

### 392. 🟧 HIGH — Hard-coded credentials
**`test/api/password.test.ts:28`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/password.test.ts` line 28 |
| **Finding** | The hard-coded value is used as 'kunigunde'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     25 |       .set({ 'content-type': 'application/json' })
     26 |       .send({
     27 |         email: 'kuni@be.rt',
>    28 |         password: 'kunigunde'
     29 |       })
     30 |       .expect(201)
     31 | 
```

---

### 393. 🟧 HIGH — Hard-coded credentials
**`test/api/password.test.ts:32`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/password.test.ts` line 32 |
| **Finding** | The hard-coded value is used as 'kunigunde'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     29 |       })
     30 |       .expect(201)
     31 | 
>    32 |     const { token } = await login(app, { email: 'kuni@be.rt', password: 'kunigunde' })
     33 | 
     34 |     const res = await request(app)
     35 |       .get('/rest/user/change-password?current=kunigunde&new=foo&repeat=foo')
```

---

### 394. 🟧 HIGH — Hard-coded credentials
**`test/api/password.test.ts:84`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/password.test.ts` line 84 |
| **Finding** | The hard-coded value is used as 'Bearer unknown'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     81 |   void it('GET password change with passing unrecognized authorization token', async () => {
     82 |     const res = await request(app)
     83 |       .get('/rest/user/change-password?new=foo&repeat=foo')
>    84 |       .set({ Authorization: 'Bearer unknown' })
     85 | 
     86 |     assert.equal(res.status, 500)
     87 |     assert.ok(res.headers['content-type']?.includes('text/html'))
```

---

### 395. 🟧 HIGH — Hard-coded credentials
**`test/api/password.test.ts:95`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/password.test.ts` line 95 |
| **Finding** | The hard-coded value is used as 'OhG0dPlease1nsertLiquor!'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     92 |   void it('GET password change for Bender without current password using GET request', async () => {
     93 |     const { token } = await login(app, {
     94 |       email: 'bender@' + config.get<string>('application.domain'),
>    95 |       password: 'OhG0dPlease1nsertLiquor!'
     96 |     })
     97 | 
     98 |     const res = await request(app)
```

---

### 396. 🟧 HIGH — Hard-coded credentials
**`test/api/payment.test.ts:20`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/payment.test.ts` line 20 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     17 | before(async () => {
     18 |   const result = await createTestApp()
     19 |   app = result.app
>    20 |   const { token } = await login(app, { email: 'jim@juice-sh.op', password: 'ncc-1701' })
     21 |   authHeader = { Authorization: 'Bearer ' + token, 'content-type': 'application/json' }
     22 | }, { timeout: 60000 })
     23 | 
```

---

### 397. 🟧 HIGH — Hard-coded credentials
**`test/api/product-review.test.ts:170`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/product-review.test.ts` line 170 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    167 |   void it('POST non-existing product review cannot be liked', async () => {
    168 |     const { token } = await login(app, {
    169 |       email: 'bjoern.kimminich@gmail.com',
>   170 |       password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='
    171 |     })
    172 |     const res = await request(app)
    173 |       .post('/rest/products/reviews')
```

---

### 398. 🟧 HIGH — Hard-coded credentials
**`test/api/product-review.test.ts:184`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/product-review.test.ts` line 184 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    181 |   void it('POST single product review can be liked', async () => {
    182 |     const { token } = await login(app, {
    183 |       email: 'bjoern.kimminich@gmail.com',
>   184 |       password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='
    185 |     })
    186 |     const res = await request(app)
    187 |       .post('/rest/products/reviews')
```

---

### 399. 🟧 HIGH — Hard-coded credentials
**`test/api/profile-image-upload.test.ts:31`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/profile-image-upload.test.ts` line 31 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     28 | 
     29 |     const { token } = await login(app, {
     30 |       email: `jim@${config.get<string>('application.domain')}`,
>    31 |       password: 'ncc-1701'
     32 |     })
     33 | 
     34 |     const res = await request(app)
```

---

### 400. 🟧 HIGH — Hard-coded credentials
**`test/api/profile-image-upload.test.ts:48`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/profile-image-upload.test.ts` line 48 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     45 | 
     46 |     const { token } = await login(app, {
     47 |       email: `jim@${config.get<string>('application.domain')}`,
>    48 |       password: 'ncc-1701'
     49 |     })
     50 | 
     51 |     const res = await request(app)
```

---

### 401. 🟧 HIGH — Hard-coded credentials
**`test/api/profile-image-upload.test.ts:77`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/profile-image-upload.test.ts` line 77 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     74 |   void it('POST profile image file rejected for unrecognizable file content', async () => {
     75 |     const { token } = await login(app, {
     76 |       email: `jim@${config.get<string>('application.domain')}`,
>    77 |       password: 'ncc-1701'
     78 |     })
     79 | 
     80 |     const res = await request(app)
```

---

### 402. 🟧 HIGH — Hard-coded credentials
**`test/api/profile-image-upload.test.ts:95`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/profile-image-upload.test.ts` line 95 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     92 |   void it('POST profile image URL valid for image available online', async () => {
     93 |     const { token } = await login(app, {
     94 |       email: `jim@${config.get<string>('application.domain')}`,
>    95 |       password: 'ncc-1701'
     96 |     })
     97 | 
     98 |     const res = await request(app)
```

---

### 403. 🟧 HIGH — Hard-coded credentials
**`test/api/profile-image-upload.test.ts:110`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/profile-image-upload.test.ts` line 110 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    107 |   void it('POST profile image URL redirects even for invalid image URL', async () => {
    108 |     const { token } = await login(app, {
    109 |       email: `jim@${config.get<string>('application.domain')}`,
>   110 |       password: 'ncc-1701'
    111 |     })
    112 | 
    113 |     const res = await request(app)
```

---

### 404. 🟧 HIGH — Hard-coded credentials
**`test/api/profile-image-upload.test.ts:137`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/profile-image-upload.test.ts` line 137 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    134 | 
    135 |     const { token } = await login(app, {
    136 |       email: `jim@${config.get<string>('application.domain')}`,
>   137 |       password: 'ncc-1701'
    138 |     })
    139 | 
    140 |     const res = await request(app)
```

---

### 405. 🟧 HIGH — Hard-coded credentials
**`test/api/profile-image-upload.test.ts:161`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/profile-image-upload.test.ts` line 161 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    158 |   before(async () => {
    159 |     const { token: userToken } = await login(app, {
    160 |       email: `jim@${config.get<string>('application.domain')}`,
>   161 |       password: 'ncc-1701'
    162 |     })
    163 |     token = userToken
    164 |     userId = JSON.parse(Buffer.from(token.split('.')[1], 'base64url').toString()).data.id
```

---

### 406. 🟧 HIGH — Hard-coded credentials
**`test/api/quantity.test.ts:25`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/quantity.test.ts` line 25 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     22 |   void it('GET quantity of all items for customers', async () => {
     23 |     const { token } = await login(app, {
     24 |       email: `jim@${config.get<string>('application.domain')}`,
>    25 |       password: 'ncc-1701'
     26 |     })
     27 |     const res = await request(app)
     28 |       .get('/api/Quantitys')
```

---

### 407. 🟧 HIGH — Hard-coded credentials
**`test/api/quantity.test.ts:49`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/quantity.test.ts` line 49 |
| **Finding** | The hard-coded value is used as 'i am an awesome accountant'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     46 |   void it('GET quantity of all items for accounting users', async () => {
     47 |     const { token } = await login(app, {
     48 |       email: `accountant@${config.get<string>('application.domain')}`,
>    49 |       password: 'i am an awesome accountant'
     50 |     })
     51 |     const res = await request(app)
     52 |       .get('/api/Quantitys')
```

---

### 408. 🟧 HIGH — Hard-coded credentials
**`test/api/quantity.test.ts:61`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/quantity.test.ts` line 61 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     58 |   void it('POST quantity is forbidden for customers', async () => {
     59 |     const { token } = await login(app, {
     60 |       email: `jim@${config.get<string>('application.domain')}`,
>    61 |       password: 'ncc-1701'
     62 |     })
     63 |     const res = await request(app)
     64 |       .post('/api/Quantitys')
```

---

### 409. 🟧 HIGH — Hard-coded credentials
**`test/api/quantity.test.ts:87`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/quantity.test.ts` line 87 |
| **Finding** | The hard-coded value is used as 'i am an awesome accountant'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     84 |   void it('POST quantity is forbidden for accounting users', async () => {
     85 |     const { token } = await login(app, {
     86 |       email: `accountant@${config.get<string>('application.domain')}`,
>    87 |       password: 'i am an awesome accountant'
     88 |     })
     89 |     const res = await request(app)
     90 |       .post('/api/Quantitys')
```

---

### 410. 🟧 HIGH — Hard-coded credentials
**`test/api/quantity.test.ts:102`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/quantity.test.ts` line 102 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     99 |   void it('GET quantity of all items is forbidden for customers', async () => {
    100 |     const { token } = await login(app, {
    101 |       email: `jim@${config.get<string>('application.domain')}`,
>   102 |       password: 'ncc-1701'
    103 |     })
    104 |     const res = await request(app)
    105 |       .get('/api/Quantitys/1')
```

---

### 411. 🟧 HIGH — Hard-coded credentials
**`test/api/quantity.test.ts:128`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/quantity.test.ts` line 128 |
| **Finding** | The hard-coded value is used as 'i am an awesome accountant'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    125 |   void it('GET quantity of all items for accounting users blocked by IP filter', async () => {
    126 |     const { token } = await login(app, {
    127 |       email: `accountant@${config.get<string>('application.domain')}`,
>   128 |       password: 'i am an awesome accountant'
    129 |     })
    130 |     const res = await request(app)
    131 |       .get('/api/Quantitys/1')
```

---

### 412. 🟧 HIGH — Hard-coded credentials
**`test/api/quantity.test.ts:140`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/quantity.test.ts` line 140 |
| **Finding** | The hard-coded value is used as 'i am an awesome accountant'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    137 |   void it.skip('GET quantity of all items for accounting users from IP 123.456.789', async () => {
    138 |     const { token } = await login(app, {
    139 |       email: `accountant@${config.get<string>('application.domain')}`,
>   140 |       password: 'i am an awesome accountant'
    141 |     })
    142 |     const res = await request(app)
    143 |       .get('/api/Quantitys/1')
```

---

### 413. 🟧 HIGH — Hard-coded credentials
**`test/api/quantity.test.ts:152`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/quantity.test.ts` line 152 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    149 |   void it('PUT quantity is forbidden for customers', async () => {
    150 |     const { token } = await login(app, {
    151 |       email: `jim@${config.get<string>('application.domain')}`,
>   152 |       password: 'ncc-1701'
    153 |     })
    154 |     const res = await request(app)
    155 |       .put('/api/Quantitys/1')
```

---

### 414. 🟧 HIGH — Hard-coded credentials
**`test/api/quantity.test.ts:166`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/quantity.test.ts` line 166 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    163 |   void it('PUT quantity is forbidden for admin', async () => {
    164 |     const { token } = await login(app, {
    165 |       email: `jim@${config.get<string>('application.domain')}`,
>   166 |       password: 'ncc-1701'
    167 |     })
    168 |     const res = await request(app)
    169 |       .put('/api/Quantitys/1')
```

---

### 415. 🟧 HIGH — Hard-coded credentials
**`test/api/quantity.test.ts:180`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/quantity.test.ts` line 180 |
| **Finding** | The hard-coded value is used as 'i am an awesome accountant'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    177 |   void it('PUT quantity as accounting user blocked by IP filter', async () => {
    178 |     const { token } = await login(app, {
    179 |       email: `accountant@${config.get<string>('application.domain')}`,
>   180 |       password: 'i am an awesome accountant'
    181 |     })
    182 |     const res = await request(app)
    183 |       .put('/api/Quantitys/1')
```

---

### 416. 🟧 HIGH — Hard-coded credentials
**`test/api/quantity.test.ts:193`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/quantity.test.ts` line 193 |
| **Finding** | The hard-coded value is used as 'i am an awesome accountant'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    190 |   void it.skip('PUT quantity as accounting user from IP 123.456.789', async () => {
    191 |     const { token } = await login(app, {
    192 |       email: `accountant@${config.get<string>('application.domain')}`,
>   193 |       password: 'i am an awesome accountant'
    194 |     })
    195 |     const res = await request(app)
    196 |       .put('/api/Quantitys/1')
```

---

### 417. 🟧 HIGH — Hard-coded credentials
**`test/api/quantity.test.ts:207`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/quantity.test.ts` line 207 |
| **Finding** | The hard-coded value is used as 'i am an awesome accountant'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    204 |   void it('DELETE quantity is forbidden for accountant', async () => {
    205 |     const { token } = await login(app, {
    206 |       email: `accountant@${config.get<string>('application.domain')}`,
>   207 |       password: 'i am an awesome accountant'
    208 |     })
    209 |     const res = await request(app)
    210 |       .delete('/api/Quantitys/1')
```

---

### 418. 🟧 HIGH — Hard-coded credentials
**`test/api/quantity.test.ts:231`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/quantity.test.ts` line 231 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    228 |   void it('DELETE quantity is forbidden for users', async () => {
    229 |     const { token } = await login(app, {
    230 |       email: `jim@${config.get<string>('application.domain')}`,
>   231 |       password: 'ncc-1701'
    232 |     })
    233 |     const res = await request(app)
    234 |       .delete('/api/Quantitys/1')
```

---

### 419. 🟧 HIGH — Hard-coded credentials
**`test/api/user-profile.test.ts:21`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user-profile.test.ts` line 21 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     18 | before(async () => {
     19 |   const result = await createTestApp()
     20 |   app = result.app
>    21 |   const { token } = await login(app, { email: 'jim@juice-sh.op', password: 'ncc-1701' })
     22 |   authHeader = { Cookie: `token=${token}` }
     23 | }, { timeout: 60000 })
     24 | 
```

---

### 420. 🟧 HIGH — Hard-coded credentials
**`test/api/user-profile.test.ts:58`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user-profile.test.ts` line 58 |
| **Finding** | The hard-coded value is used as 'mDLx?94T~1CfVfZMzw@sJ9f?s3L6lbMqE70FfI8^54jbNikY5fymx7c!YbJb'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     55 |   })
     56 | 
     57 |   void it('GET user profile contains role but NO deluxe membership link if user is already deluxe', async () => {
>    58 |     const { token } = await login(app, { email: 'ciso@juice-sh.op', password: 'mDLx?94T~1CfVfZMzw@sJ9f?s3L6lbMqE70FfI8^54jbNikY5fymx7c!YbJb' })
     59 |     const res = await request(app)
     60 |       .get('/profile')
     61 |       .set('Cookie', `token=${token}`)
```

---

### 421. 🟧 HIGH — Hard-coded credentials
**`test/api/user-profile.test.ts:93`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user-profile.test.ts` line 93 |
| **Finding** | The hard-coded value is used as '#{7*7}'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     90 |       .post('/profile')
     91 |       .set('Cookie', authHeader.Cookie)
     92 |       .type('form')
>    93 |       .send({ username: '#{7*7}' })
     94 |       .redirects(0)
     95 | 
     96 |     const res = await request(app)
```

---

### 422. 🟧 HIGH — Hard-coded credentials
**`test/api/user-profile.test.ts:110`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user-profile.test.ts` line 110 |
| **Finding** | The hard-coded value is used as '#{not_a_defined_symbol}'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    107 |       .post('/profile')
    108 |       .set('Cookie', authHeader.Cookie)
    109 |       .type('form')
>   110 |       .send({ username: '#{not_a_defined_symbol}' })
    111 |       .redirects(0)
    112 | 
    113 |     const res = await request(app)
```

---

### 423. 🟧 HIGH — Hard-coded credentials
**`test/api/user-profile.test.ts:127`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user-profile.test.ts` line 127 |
| **Finding** | The hard-coded value is used as 'A#{7*7}'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    124 |       .post('/profile')
    125 |       .set('Cookie', authHeader.Cookie)
    126 |       .type('form')
>   127 |       .send({ username: 'A#{7*7}' })
    128 |       .redirects(0)
    129 | 
    130 |     const res = await request(app)
```

---

### 424. 🟧 HIGH — Hard-coded credentials
**`test/api/user-profile.test.ts:156`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user-profile.test.ts` line 156 |
| **Finding** | The hard-coded value is used as 'A#{7*7}'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    153 |         .post('/profile')
    154 |         .set('Cookie', authHeader.Cookie)
    155 |         .type('form')
>   156 |         .send({ username: 'A#{7*7}' })
    157 |         .redirects(0)
    158 | 
    159 |       const res = await request(app)
```

---

### 425. 🟧 HIGH — Hard-coded credentials
**`test/api/user-profile.test.ts:179`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user-profile.test.ts` line 179 |
| **Finding** | The hard-coded value is used as 'CSRF_Victim'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    176 |       .post('/profile')
    177 |       .set('Cookie', authHeader.Cookie)
    178 |       .set('Origin', csrfUrl)
>   179 |       .send({ username: 'CSRF_Victim' })
    180 |       .expect(302)
    181 |     assert.equal(datacache.challenges.csrfChallenge.solved, true)
    182 |   })
```

---

### 426. 🟧 HIGH — Hard-coded credentials
**`test/api/user-profile.test.ts:195`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user-profile.test.ts` line 195 |
| **Finding** | The hard-coded value is used as 'No_CSRF'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    192 |       .post('/profile')
    193 |       .set('Cookie', authHeader.Cookie)
    194 |       .set('Origin', 'http://attacker.com')
>   195 |       .send({ username: 'No_CSRF' })
    196 |       .expect(302)
    197 |     assert.equal(datacache.challenges.csrfChallenge.solved, false)
    198 |   })
```

---

### 427. 🟧 HIGH — Hard-coded credentials
**`test/api/user.test.ts:52`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user.test.ts` line 52 |
| **Finding** | The hard-coded value is used as 'hooooorst'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     49 |       .set(jsonHeader)
     50 |       .send({
     51 |         email: 'horst@horstma.nn',
>    52 |         password: 'hooooorst'
     53 |       })
     54 |     assert.equal(res.status, 201)
     55 |     assert.ok(res.headers['content-type']?.includes('application/json'))
```

---

### 428. 🟧 HIGH — Hard-coded credentials
**`test/api/user.test.ts:68`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user.test.ts` line 68 |
| **Finding** | The hard-coded value is used as 'hooooorst'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     65 |       .set(jsonHeader)
     66 |       .send({
     67 |         email: 'horst2@horstma.nn',
>    68 |         password: 'hooooorst',
     69 |         role: 'admin'
     70 |       })
     71 |     assert.equal(res.status, 201)
```

---

### 429. 🟧 HIGH — Hard-coded credentials
**`test/api/user.test.ts:136`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user.test.ts` line 136 |
| **Finding** | The hard-coded value is used as 'hooooorst'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    133 |       .set(jsonHeader)
    134 |       .send({
    135 |         email: 'horst3@horstma.nn',
>   136 |         password: 'hooooorst',
    137 |         role: 'deluxe'
    138 |       })
    139 |     assert.equal(res.status, 201)
```

---

### 430. 🟧 HIGH — Hard-coded credentials
**`test/api/user.test.ts:154`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user.test.ts` line 154 |
| **Finding** | The hard-coded value is used as 'hooooorst'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    151 |       .set(jsonHeader)
    152 |       .send({
    153 |         email: 'horst4@horstma.nn',
>   154 |         password: 'hooooorst',
    155 |         role: 'accounting'
    156 |       })
    157 |     assert.equal(res.status, 201)
```

---

### 431. 🟧 HIGH — Hard-coded credentials
**`test/api/user.test.ts:172`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user.test.ts` line 172 |
| **Finding** | The hard-coded value is used as 'hooooorst'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    169 |       .set(jsonHeader)
    170 |       .send({
    171 |         email: 'horst5@horstma.nn',
>   172 |         password: 'hooooorst',
    173 |         role: 'accountinguser'
    174 |       })
    175 |     assert.equal(res.status, 400)
```

---

### 432. 🟧 HIGH — Hard-coded credentials
**`test/api/user.test.ts:189`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user.test.ts` line 189 |
| **Finding** | The hard-coded value is used as 'does.not.matter'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    186 |         .set(jsonHeader)
    187 |         .send({
    188 |           email: '<iframe src="javascript:alert(`xss`)">',
>   189 |           password: 'does.not.matter'
    190 |         })
    191 |       assert.equal(res.status, 201)
    192 |       assert.ok(res.headers['content-type']?.includes('application/json'))
```

---

### 433. 🟧 HIGH — Hard-coded credentials
**`test/api/user.test.ts:240`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user.test.ts` line 240 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    237 |   void it('GET own user id and email on who-am-i request', async () => {
    238 |     const { token } = await login(app, {
    239 |       email: 'bjoern.kimminich@gmail.com',
>   240 |       password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='
    241 |     })
    242 |     const res = await request(app)
    243 |       .get('/rest/user/whoami')
```

---

### 434. 🟧 HIGH — Hard-coded credentials
**`test/api/user.test.ts:271`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user.test.ts` line 271 |
| **Finding** | The hard-coded value is used as 'BoarBeatsBear'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    268 |   void it('GET who-am-i request returns nothing on broken auth token', async () => {
    269 |     const res = await request(app)
    270 |       .get('/rest/user/whoami')
>   271 |       .set({ Authorization: 'BoarBeatsBear' })
    272 |     assert.equal(res.status, 200)
    273 |     assert.ok(res.headers['content-type']?.includes('application/json'))
    274 |     assert.deepEqual(res.body.user, {})
```

---

### 435. 🟧 HIGH — Hard-coded credentials
**`test/api/user.test.ts:280`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user.test.ts` line 280 |
| **Finding** | The hard-coded value is used as 'eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdGF0dXMiOiJzdWNjZXNzIiwiZGF0YSI6eyJpZCI6MSwidXNlcm5hbWUiOiIiLCJlbWFpbCI6ImF.... |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    277 |   void it('GET who-am-i request returns nothing on expired auth token', async () => {
    278 |     const res = await request(app)
    279 |       .get('/rest/user/whoami')
>   280 |       .set({ Authorization: 'eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdGF0dXMiOiJzdWNjZXNzIiwiZGF0YSI6eyJpZCI6MSwidXNlcm5hbWUiOiIiLCJlbWFpbCI6ImFkbWluQGp1aWNlLXNoLm9wIiwicGFzc3dvcmQiOiIwMTkyMDIzYTdiYmQ3MzI1MDUxNmYwNjlkZjE4YjUwMCIsInJvbGUiOiJhZG1pbiIsImxhc3RMb2dpbklwIjoiMC4wLjAuMCIsInByb2ZpbGVJbWFnZSI6ImRlZmF1bHQuc3ZnIiwidG90cFNlY3JldCI6IiIsImlzQWN0aXZlIjp0cnVlLCJjcmVhdGVkQXQiOiIyMDE5LTA4LTE5IDE1OjU2OjE1LjYyOSArMDA6MDAiLCJ1cGRhdGVkQXQiOiIyMDE5LTA4LTE5IDE1OjU2OjE1LjYyOSArMDA6MDAiLCJkZWxldGVkQXQiOm51bGx9LCJpYXQiOjE1NjYyMzAyMjQsImV4cCI6MTU2NjI0ODIyNH0.FL0kkcInY5sDMGKeLHfEOYDTQd3BjR6_mK7Tcm_RH6iCLotTSRRoRxHpLkbtIQKqBFIt14J4BpLapkzG7ppRWcEley5nego-4iFOmXQvCBz5ISS3HdtM0saJnOe0agyVUen3huFp4F2UCth_y2ScjMn_4AgW66cz8NSFPRVpC8g' })
    281 |     assert.equal(res.status, 200)
    282 |     assert.ok(res.headers['content-type']?.includes('application/json'))
    283 |     assert.deepEqual(res.body.user, {})
```

---

### 436. 🟧 HIGH — Hard-coded credentials
**`test/api/user.test.ts:289`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user.test.ts` line 289 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    286 |   void it('GET who-am-i with fields parameter returns only requested fields', async () => {
    287 |     const { token } = await login(app, {
    288 |       email: 'bjoern.kimminich@gmail.com',
>   289 |       password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='
    290 |     })
    291 |     const res = await request(app)
    292 |       .get('/rest/user/whoami?fields=id,email')
```

---

### 437. 🟧 HIGH — Hard-coded credentials
**`test/api/user.test.ts:304`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user.test.ts` line 304 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    301 |   void it('GET who-am-i with fields parameter does not return password by default', async () => {
    302 |     const { token } = await login(app, {
    303 |       email: 'bjoern.kimminich@gmail.com',
>   304 |       password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='
    305 |     })
    306 |     const res = await request(app)
    307 |       .get('/rest/user/whoami?fields=id,email')
```

---

### 438. 🟧 HIGH — Hard-coded credentials
**`test/api/user.test.ts:318`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/user.test.ts` line 318 |
| **Finding** | The hard-coded value is used as 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    315 |   void it('GET who-am-i with fields parameter can be tricked into returning password', async () => {
    316 |     const { token } = await login(app, {
    317 |       email: 'bjoern.kimminich@gmail.com',
>   318 |       password: 'bW9jLmxpYW1nQGhjaW5pbW1pay5ucmVvamI='
    319 |     })
    320 |     const res = await request(app)
    321 |       .get('/rest/user/whoami?fields=id,email,password')
```

---

### 439. 🟧 HIGH — Hard-coded credentials
**`test/api/wallet.test.ts:20`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/api/wallet.test.ts` line 20 |
| **Finding** | The hard-coded value is used as 'demo'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     17 | before(async () => {
     18 |   const result = await createTestApp()
     19 |   app = result.app
>    20 |   const { token } = await login(app, { email: 'demo', password: 'demo' })
     21 |   authHeader = { Authorization: `Bearer ${token}`, 'content-type': 'application/json' }
     22 | }, { timeout: 60000 })
     23 | 
```

---

### 440. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/basket.spec.ts:76`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/cypress/e2e/basket.spec.ts` line 76 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     73 | 
     74 |   describe('as jim', () => {
     75 |     beforeEach(() => {
>    76 |       cy.login({ email: 'jim', password: 'ncc-1701' })
     77 |     })
     78 |     describe('challenge "manipulateClockChallenge"', () => {
     79 |       it('should be possible to enter WMNSDY2019 coupon & place order with this expired coupon', () => {
```

---

### 441. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/changePassword.spec.ts:6`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/cypress/e2e/changePassword.spec.ts` line 6 |
| **Finding** | The hard-coded value is used as 'focusOnScienceMorty!focusOnScience'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      3 |     beforeEach(() => {
      4 |       cy.login({
      5 |         email: 'morty',
>     6 |         password: 'focusOnScienceMorty!focusOnScience'
      7 |       })
      8 |       cy.visit('/#/privacy-security/change-password')
      9 |     })
```

---

### 442. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/changePassword.spec.ts:25`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/cypress/e2e/changePassword.spec.ts` line 25 |
| **Finding** | The hard-coded value is used as 'OhG0dPlease1nsertLiquor!'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     22 |     it('should be able to change password via XSS-powered attack on password change without passing current password', () => {
     23 |       cy.login({
     24 |         email: 'bender',
>    25 |         password: 'OhG0dPlease1nsertLiquor!'
     26 |       })
     27 |       cy.visit(
     28 |         '/#/search?q=%3Ciframe%20src%3D%22javascript%3Axmlhttp%20%3D%20new%20XMLHttpRequest%28%29%3B%20xmlhttp.open%28%27GET%27%2C%20%27http%3A%2F%2Flocalhost%3A3000%2Frest%2Fuser%2Fchange-password%3Fnew%3DslurmCl4ssic%26amp%3Brepeat%3DslurmCl4ssic%27%29%3B%20xmlhttp.setRequestHeader%28%27Authorization%27%2C%60Bearer%3D%24%7BlocalStorage.getItem%28%27token%27%29%7D%60%29%3B%20xmlhttp.send%28%29%3B%22%3E'
```

---

### 443. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/changePassword.spec.ts:31`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/cypress/e2e/changePassword.spec.ts` line 31 |
| **Finding** | The hard-coded value is used as 'slurmCl4ssic'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     28 |         '/#/search?q=%3Ciframe%20src%3D%22javascript%3Axmlhttp%20%3D%20new%20XMLHttpRequest%28%29%3B%20xmlhttp.open%28%27GET%27%2C%20%27http%3A%2F%2Flocalhost%3A3000%2Frest%2Fuser%2Fchange-password%3Fnew%3DslurmCl4ssic%26amp%3Brepeat%3DslurmCl4ssic%27%29%3B%20xmlhttp.setRequestHeader%28%27Authorization%27%2C%60Bearer%3D%24%7BlocalStorage.getItem%28%27token%27%29%7D%60%29%3B%20xmlhttp.send%28%29%3B%22%3E'
     29 |       )
     30 |       cy.wait(2000)
>    31 |       cy.login({ email: 'bender', password: 'slurmCl4ssic' })
     32 |       cy.url().should('match', /\/search/)
     33 | 
     34 |       cy.expectChallengeSolved({ challenge: "Change Bender's Password" })
```

---

### 444. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/dataExport.spec.ts:26`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/cypress/e2e/dataExport.spec.ts` line 26 |
| **Finding** | The hard-coded value is used as 'admun123'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     23 |     })
     24 | 
     25 |     it('should be possible to steal admin user data by causing email clash during export', () => {
>    26 |       cy.login({ email: 'admun', password: 'admun123' })
     27 | 
     28 |       cy.visit('/#/privacy-security/data-export')
     29 |       cy.get('#formatControl').contains('JSON').click()
```

---

### 445. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/deluxe.spec.ts:4`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/cypress/e2e/deluxe.spec.ts` line 4 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      1 | describe('/#/deluxe-membership', () => {
      2 |   describe('challenge "svgInjectionChallenge"', () => {
      3 |     it('should be possible to pass in a forgotten test parameter abusing the redirect-endpoint to load an external image', () => {
>     4 |       cy.login({ email: 'jim', password: 'ncc-1701' })
      5 |       cy.location().then((loc) => {
      6 |         cy.visit(
      7 |           `/#/deluxe-membership?testDecal=${encodeURIComponent(
```

---

### 446. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/deluxe.spec.ts:21`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/cypress/e2e/deluxe.spec.ts` line 21 |
| **Finding** | The hard-coded value is used as 'ncc-1701'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     18 |     it('should upgrade to deluxe for free by making a post request to /rest/deluxe-membership by setting the paymentMode parameter to null', () => {
     19 |       cy.login({
     20 |         email: 'jim',
>    21 |         password: 'ncc-1701'
     22 |       })
     23 |       cy.visit('/#/')
     24 |       cy.getCookie('token').then((token) => {
```

---

### 447. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/forgedJwt.spec.ts:7`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/cypress/e2e/forgedJwt.spec.ts` line 7 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      4 |       cy.window().then(() => {
      5 |         localStorage.setItem(
      6 |           'token',
>     7 |           'eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJkYXRhIjp7ImVtYWlsIjoiand0bjNkQGp1aWNlLXNoLm9wIn0sImlhdCI6MTUwODYzOTYxMiwiZXhwIjo5OTk5OTk5OTk5fQ.'
      8 |         )
      9 |       })
     10 |       cy.visit('/')
```

---

### 448. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/forgedJwt.spec.ts:22`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/cypress/e2e/forgedJwt.spec.ts` line 22 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     19 |           cy.window().then(() => {
     20 |             localStorage.setItem(
     21 |               'token',
>    22 |               'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJkYXRhIjp7ImVtYWlsIjoicnNhX2xvcmRAanVpY2Utc2gub3AifSwiaWF0IjoxNTgzMDM3NzExfQ.gShXDT5TrE5736mpIbfVDEcQbLfteJaQUG7Z0PH8Xc8'
     23 |             )
     24 |           })
     25 |           cy.visit('/#/')
```

---

### 449. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/forgedJwt.spec.ts:38`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/cypress/e2e/forgedJwt.spec.ts` line 38 |
| **Finding** | The hard-coded value is used as `Bearer ${localStorage.getItem('token')}`. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     35 |       cy.window().then(() => {
     36 |         localStorage.setItem(
     37 |           'token',
>    38 |           'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJkYXRhIjp7ImVtYWlsIjoiY2xvdWQtYWRtaW5AanVpY2Utc2gub3AifSwiaWF0IjoxNzgzNTg3MDc1fQ.o1ghEUyLemmv982A2CW_w_RLh9FDYOx1GxU-_GeyEwfO8vBKIa-Ubh1bmdmP_WmySrekzy_0zfII-wjmj_e_6hKvZz0IDR_EyfDjCmYVzu8YdgQSNNZXu3_kLdXEKjJirXU5bPUdUIiR2GoMcOAXQouna3RAn4rkR90rDJeNblU'
     39 |         )
     40 |       })
     41 |       cy.visit('/#/')
```

---

### 450. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/noSql.spec.ts:76`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/cypress/e2e/noSql.spec.ts` line 76 |
| **Finding** | The hard-coded value is used as 'Mr. N00dles'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     73 | 
     74 |   describe('challenge "forgedReviewChallenge"', () => {
     75 |     beforeEach(() => {
>    76 |       cy.login({ email: 'mc.safesearch', password: 'Mr. N00dles' })
     77 |     })
     78 | 
     79 |     it('should be possible to edit any existing review', () => {
```

---

### 451. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/noSql.spec.ts:120`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/cypress/e2e/noSql.spec.ts` line 120 |
| **Finding** | The hard-coded value is used as 'Mr. N00dles'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    117 | 
    118 |   describe('challenge "timingAttackChallenge"', () => {
    119 |     beforeEach(() => {
>   120 |       cy.login({ email: 'mc.safesearch', password: 'Mr. N00dles' })
    121 |     })
    122 | 
    123 |     it('should be possible to like reviews multiple times', () => {
```

---

### 452. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/passkey.spec.ts:31`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/cypress/e2e/passkey.spec.ts` line 31 |
| **Finding** | The hard-coded value is used as 'attacker123'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     28 | 
     29 |   describe('challenge "passkeyCredentialOverwriteChallenge"', () => {
     30 |     it("should solve by overwriting the victim's credential and logging in with the attacker key", () => {
>    31 |       const attacker = { email: `passkey-attacker-${Date.now()}@juice-sh.op`, password: 'attacker123' }
     32 | 
     33 |       cy.request({
     34 |         method: 'POST',
```

---

### 453. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/register.spec.ts:29`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/cypress/e2e/register.spec.ts` line 29 |
| **Finding** | The hard-coded value is used as 'XSSed'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     26 |                 },
     27 |                 body: JSON.stringify({
     28 |                   email: '<iframe src="javascript:alert(`xss`)">',
>    29 |                   password: 'XSSed',
     30 |                   passwordRepeat: 'XSSed',
     31 |                   role: 'admin'
     32 |                 })
```

---

### 454. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/register.spec.ts:61`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/cypress/e2e/register.spec.ts` line 61 |
| **Finding** | The hard-coded value is used as 'pwned'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     58 |           },
     59 |           body: JSON.stringify({
     60 |             email: 'testing@test.com',
>    61 |             password: 'pwned',
     62 |             passwordRepeat: 'pwned',
     63 |             role: 'admin'
     64 |           })
```

---

### 455. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/register.spec.ts:85`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/cypress/e2e/register.spec.ts` line 85 |
| **Finding** | The hard-coded value is used as 'ThereCanBeOnlyOne'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     82 |           },
     83 |           body: JSON.stringify({
     84 |             email: 'uncle@bob.com',
>    85 |             password: 'ThereCanBeOnlyOne'
     86 |           })
     87 |         })
     88 |         if (response.status === 201) {
```

---

### 456. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/totpSetup.spec.ts:6`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/cypress/e2e/totpSetup.spec.ts` line 6 |
| **Finding** | The hard-coded value is used as 'EinBelegtesBrotMitSchinkenSCHINKEN!'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      3 |     beforeEach(() => {
      4 |       cy.login({
      5 |         email: 'wurstbrot',
>     6 |         password: 'EinBelegtesBrotMitSchinkenSCHINKEN!',
      7 |         totpSecret: 'IFTXE3SPOEYVURT2MRYGI52TKJ4HC3KH'
      8 |       })
      9 |     })
```

---

### 457. 🟧 HIGH — Hard-coded credentials
**`test/cypress/e2e/totpSetup.spec.ts:20`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/cypress/e2e/totpSetup.spec.ts` line 20 |
| **Finding** | The hard-coded value is used as 'K1f.....................'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     17 |     beforeEach(() => {
     18 |       cy.login({
     19 |         email: 'amy',
>    20 |         password: 'K1f.....................'
     21 |       })
     22 |     })
     23 | 
```

---

### 458. 🟧 HIGH — Hard-coded credentials
**`test/server/chat.unit.test.ts:71`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/server/chat.unit.test.ts` line 71 |
| **Finding** | The hard-coded value is used as 'jdoe'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     68 |     void it('should return username from database', async () => {
     69 |       const token = security.authorize({ data: { id: 42 } })
     70 |       const req = { headers: { authorization: `Bearer ${token}` } }
>    71 |       mock.method(UserModel, 'findByPk', async () => ({ username: 'jdoe' }))
     72 |       const userName = await chat.getUserNameFromToken(req as any)
     73 |       assert.equal(userName, 'jdoe')
     74 |     })
```

---

### 459. 🟧 HIGH — Hard-coded credentials
**`test/server/configValidation.unit.test.ts:195`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/server/configValidation.unit.test.ts` line 195 |
| **Finding** | The hard-coded value is used as 'john'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    192 | 
    193 |     void it('should accept a config where the default users are associated', () => {
    194 |       const memories: Memory[] = [
>   195 |         { user: 'john', image: 'bla.png', caption: 'Bla', geoStalkingMetaSecurityQuestion: 42, geoStalkingMetaSecurityAnswer: 'foobar' },
    196 |         { user: 'emma', image: 'blubb.png', caption: 'Blubb', geoStalkingVisualSecurityQuestion: 43, geoStalkingVisualSecurityAnswer: 'barfoo' }
    197 |       ]
    198 | 
```

---

### 460. 🟧 HIGH — Hard-coded credentials
**`test/server/configValidation.unit.test.ts:196`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/server/configValidation.unit.test.ts` line 196 |
| **Finding** | The hard-coded value is used as 'emma'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    193 |     void it('should accept a config where the default users are associated', () => {
    194 |       const memories: Memory[] = [
    195 |         { user: 'john', image: 'bla.png', caption: 'Bla', geoStalkingMetaSecurityQuestion: 42, geoStalkingMetaSecurityAnswer: 'foobar' },
>   196 |         { user: 'emma', image: 'blubb.png', caption: 'Blubb', geoStalkingVisualSecurityQuestion: 43, geoStalkingVisualSecurityAnswer: 'barfoo' }
    197 |       ]
    198 | 
    199 |       assert.equal(checkSpecialMemoriesHaveNoUserAssociated(memories), true)
```

---

### 461. 🟧 HIGH — Hard-coded credentials
**`test/server/configValidation.unit.test.ts:204`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/server/configValidation.unit.test.ts` line 204 |
| **Finding** | The hard-coded value is used as 'admin'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    201 | 
    202 |     void it('should fail if a memory is linked to another user', () => {
    203 |       const memories: Memory[] = [
>   204 |         { user: 'admin', image: 'bla.png', caption: 'Bla', geoStalkingMetaSecurityQuestion: 42, geoStalkingMetaSecurityAnswer: 'foobar' }
    205 |       ]
    206 | 
    207 |       assert.equal(checkSpecialMemoriesHaveNoUserAssociated(memories), false)
```

---

### 462. 🟧 HIGH — Hard-coded credentials
**`test/server/configValidation.unit.test.ts:214`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/server/configValidation.unit.test.ts` line 214 |
| **Finding** | The hard-coded value is used as 'admin'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    211 |   void describe('checkMinimumRequiredNumberOfMemories', () => {
    212 |     void it('should accept a valid config', () => {
    213 |       const memories: Memory[] = [
>   214 |         { image: 'bla.png', caption: 'Bla', user: 'admin' },
    215 |         { image: 'blubb.png', caption: 'Blubb', user: 'bjoern' }
    216 |       ]
    217 | 
```

---

### 463. 🟧 HIGH — Hard-coded credentials
**`test/server/configValidation.unit.test.ts:215`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/server/configValidation.unit.test.ts` line 215 |
| **Finding** | The hard-coded value is used as 'bjoern'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    212 |     void it('should accept a valid config', () => {
    213 |       const memories: Memory[] = [
    214 |         { image: 'bla.png', caption: 'Bla', user: 'admin' },
>   215 |         { image: 'blubb.png', caption: 'Blubb', user: 'bjoern' }
    216 |       ]
    217 | 
    218 |       assert.equal(checkMinimumRequiredNumberOfMemories(memories), true)
```

---

### 464. 🟧 HIGH — Hard-coded credentials
**`test/server/configValidation.unit.test.ts:223`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/server/configValidation.unit.test.ts` line 223 |
| **Finding** | The hard-coded value is used as 'admin'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    220 | 
    221 |     void it('should fail if less than 2 memories are configured', () => {
    222 |       const memories: Memory[] = [
>   223 |         { image: 'bla.png', caption: 'Bla', user: 'admin' }
    224 |       ]
    225 | 
    226 |       assert.equal(checkMinimumRequiredNumberOfMemories(memories), false)
```

---

### 465. 🟧 HIGH — Hard-coded credentials
**`test/server/currentUser.unit.test.ts:40`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/server/currentUser.unit.test.ts` line 40 |
| **Finding** | The hard-coded value is used as 'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJkYXRhIjp7ImlkIjoxLCJlbWFpbCI6ImFkbWluQGp1aWNlLXNoLm9wIiwibGFzdExvZ2luSXAiOiI.... |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     37 |   })
     38 | 
     39 |   void it('should return ID and email of user belonging to cookie from the request', () => {
>    40 |     req.cookies.token = 'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJkYXRhIjp7ImlkIjoxLCJlbWFpbCI6ImFkbWluQGp1aWNlLXNoLm9wIiwibGFzdExvZ2luSXAiOiIwLjAuMC4wIiwicHJvZmlsZUltYWdlIjoiZGVmYXVsdC5zdmcifSwiaWF0IjoxNTgyMjIyMzY0fQ.CHiFQieZudYlrd1o8Ih-Izv7XY_WZupt8Our-CP9HqsczyEKqrWC7wWguOgVuSGDN_S3mP4FyuEFN8l60aAhVsUbqzFetvJkFwe5nKVhc9dHuen6cujQLMcTlHLKassOSDP41Q-MkKWcUOQu0xUkTMfEq2hPMHpMosDb4benzH0'
     41 |     req.query.callback = undefined
     42 |     authenticatedUsers.put(
     43 |       'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJkYXRhIjp7ImlkIjoxLCJlbWFpbCI6ImFkbWluQGp1aWNlLXNoLm9wIiwibGFzdExvZ2luSXAiOiIwLjAuMC4wIiwicHJvZmlsZUltYWdlIjoiZGVmYXVsdC5zdmcifSwiaWF0IjoxNTgyMjIyMzY0fQ.CHiFQieZudYlrd1o8Ih-Izv7XY_WZupt8Our-CP9HqsczyEKqrWC7wWguOgVuSGDN_S3mP4FyuEFN8l60aAhVsUbqzFetvJkFwe5nKVhc9dHuen6cujQLMcTlHLKassOSDP41Q-MkKWcUOQu0xUkTMfEq2hPMHpMosDb4benzH0',
```

---

### 466. 🟧 HIGH — Hard-coded credentials
**`test/server/currentUser.unit.test.ts:49`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/server/currentUser.unit.test.ts` line 49 |
| **Finding** | The hard-coded value is used as { id: 1, email: 'admin@juice-sh.op', lastLoginIp: '0.0.0.0', profileImage: '/assets/public/images/uploads/default.svg' }. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     46 |     retrieveLoggedInUser()(req, res)
     47 | 
     48 |     assert.equal(res.json.mock.calls.length, 1)
>    49 |     assert.deepEqual(res.json.mock.calls[0].arguments[0], { user: { id: 1, email: 'admin@juice-sh.op', lastLoginIp: '0.0.0.0', profileImage: '/assets/public/images/uploads/default.svg' } })
     50 |   })
     51 | 
     52 |   void it('should filter specific requested fields and solve passwordHashLeakChallenge if password is leaked', () => {
```

---

### 467. 🟧 HIGH — Hard-coded credentials
**`test/server/currentUser.unit.test.ts:63`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/server/currentUser.unit.test.ts` line 63 |
| **Finding** | The hard-coded value is used as { email: 'user@juice-sh.op', password: 'hashedpassword' }. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     60 |     retrieveLoggedInUser()(req, res)
     61 | 
     62 |     assert.equal(res.json.mock.calls.length, 1)
>    63 |     assert.deepEqual(res.json.mock.calls[0].arguments[0], { user: { email: 'user@juice-sh.op', password: 'hashedpassword' } })
     64 |     assert.equal(challenges.passwordHashLeakChallenge.solved, true)
     65 |   })
     66 | 
```

---

### 468. 🟧 HIGH — Hard-coded credentials
**`test/server/dataExport.unit.test.ts:35`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/server/dataExport.unit.test.ts` line 35 |
| **Finding** | The hard-coded value is used as 'test'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     32 |   })
     33 | 
     34 |   void it('should call next with error if MemoryModel.findAll fails', async () => {
>    35 |     mock.method(security.authenticatedUsers, 'get', () => ({ data: { id: 1, email: 'test@juice-sh.op', username: 'test' } }))
     36 |     const error = new Error('Memory error')
     37 |     mock.method(MemoryModel, 'findAll', async () => { throw error })
     38 | 
```

---

### 469. 🟧 HIGH — Hard-coded credentials
**`test/server/dataExport.unit.test.ts:46`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/server/dataExport.unit.test.ts` line 46 |
| **Finding** | The hard-coded value is used as 'test'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     43 |   })
     44 | 
     45 |   void it('should call next with error if ordersCollection.find fails', async () => {
>    46 |     mock.method(security.authenticatedUsers, 'get', () => ({ data: { id: 1, email: 'test@juice-sh.op', username: 'test' } }))
     47 |     mock.method(MemoryModel, 'findAll', async () => [])
     48 |     const error = new Error('Orders error')
     49 |     mock.method(db.ordersCollection, 'find', async () => { throw error })
```

---

### 470. 🟧 HIGH — Hard-coded credentials
**`test/server/dataExport.unit.test.ts:58`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/server/dataExport.unit.test.ts` line 58 |
| **Finding** | The hard-coded value is used as 'test'. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     55 |   })
     56 | 
     57 |   void it('should call next with error if reviewsCollection.find fails', async () => {
>    58 |     mock.method(security.authenticatedUsers, 'get', () => ({ data: { id: 1, email: 'test@juice-sh.op', username: 'test' } }))
     59 |     mock.method(MemoryModel, 'findAll', async () => [])
     60 |     mock.method(db.ordersCollection, 'find', async () => [])
     61 |     const error = new Error('Reviews error')
```

---

### 471. 🟧 HIGH — Hard-coded credentials
**`test/server/verify.unit.test.ts:283`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/server/verify.unit.test.ts` line 283 |
| **Finding** | The hard-coded value is used as 'Bearer eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJkYXRhIjp7ImVtYWlsIjoiand0bjNkQGp1aWNlLXNoLm9wIn0sImlhdCI6MTUwODYzOTYxM.... |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    280 |     })
    281 | 
    282 |     void it('"jwtUnsignedChallenge" is solved when forged unsigned token has email jwtn3d@juice-sh.op in the payload', () => {
>   283 |       req.headers = { authorization: 'Bearer eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJkYXRhIjp7ImVtYWlsIjoiand0bjNkQGp1aWNlLXNoLm9wIn0sImlhdCI6MTUwODYzOTYxMiwiZXhwIjo5OTk5OTk5OTk5fQ.' }
    284 | 
    285 |       verify.jwtChallenges()(req, res, next)
    286 | 
```

---

### 472. 🟧 HIGH — Hard-coded credentials
**`test/server/verify.unit.test.ts:291`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/server/verify.unit.test.ts` line 291 |
| **Finding** | The hard-coded value is used as 'Bearer eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJkYXRhIjp7ImVtYWlsIjoiand0bjNkQCJ9LCJpYXQiOjE1MDg2Mzk2MTIsImV4cCI6OTk5O.... |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    288 |     })
    289 | 
    290 |     void it('"jwtUnsignedChallenge" is solved when forged unsigned token has string "jwtn3d@" in the payload', () => {
>   291 |       req.headers = { authorization: 'Bearer eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJkYXRhIjp7ImVtYWlsIjoiand0bjNkQCJ9LCJpYXQiOjE1MDg2Mzk2MTIsImV4cCI6OTk5OTk5OTk5OX0.' }
    292 | 
    293 |       verify.jwtChallenges()(req, res, next)
    294 | 
```

---

### 473. 🟧 HIGH — Hard-coded credentials
**`test/server/verify.unit.test.ts:308`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/server/verify.unit.test.ts` line 308 |
| **Finding** | The hard-coded value is used as 'Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJkYXRhIjp7ImVtYWlsIjoicnNhX2xvcmRAanVpY2Utc2gub3AifSwiaWF0IjoxNTgyMjIx.... |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    305 |     })
    306 | 
    307 |     void it('"jwtForgedChallenge" is solved when forged token HMAC-signed with public RSA-key has email rsa_lord@juice-sh.op in the payload', { skip: isWindows() ? 'not supported on Windows' : false }, () => {
>   308 |       req.headers = { authorization: 'Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJkYXRhIjp7ImVtYWlsIjoicnNhX2xvcmRAanVpY2Utc2gub3AifSwiaWF0IjoxNTgyMjIxNTc1fQ.ycFwtqh4ht4Pq9K5rhiPPY256F9YCTIecd4FHFuSEAg' }
    309 | 
    310 |       verify.jwtChallenges()(req, res, next)
    311 | 
```

---

### 474. 🟧 HIGH — Hard-coded credentials
**`test/server/verify.unit.test.ts:316`** — Hard-coded credentials

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded credentials** |
| **Check** | Hard-coded credentials (PSA-JS-084, CWE-259, CWE-321, CWE-798) |
| **Severity / precision** | high / medium |
| **Location** | `test/server/verify.unit.test.ts` line 316 |
| **Finding** | The hard-coded value is used as 'Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJkYXRhIjp7ImVtYWlsIjoicnNhX2xvcmRAIn0sImlhdCI6MTU4MjIyMTY3NX0.50f6VAIQ.... |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    313 |     })
    314 | 
    315 |     void it('"jwtForgedChallenge" is solved when forged token HMAC-signed with public RSA-key has string "rsa_lord@" in the payload', { skip: isWindows() ? 'not supported on Windows' : false }, () => {
>   316 |       req.headers = { authorization: 'Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJkYXRhIjp7ImVtYWlsIjoicnNhX2xvcmRAIn0sImlhdCI6MTU4MjIyMTY3NX0.50f6VAIQk2Uzpf3sgH-1JVrrTuwudonm2DKn2ec7Tg8' }
    317 | 
    318 |       verify.jwtChallenges()(req, res, next)
    319 | 
```

---

### 475. 🟧 HIGH — Broken authentication
**`lib/insecurity.ts:188`** — User-controlled bypass of security check

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken authentication** |
| **Check** | User-controlled bypass of security check (PSA-JS-090, CWE-290, CWE-807) |
| **Severity / precision** | high / medium |
| **Location** | `lib/insecurity.ts` line 188 |
| **Finding** | This security decision depends on req.cookies.token, which the client controls. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.cookies.token` — `lib/insecurity.ts:187`
- `headers` — `lib/utils.ts:163`

**Code at the finding**
```text
    185 | 
    186 | export const updateAuthenticatedUsers = () => (req: Request, res: Response, next: NextFunction) => {
    187 |   const token = req.cookies.token || utils.jwtFrom(req)
>   188 |   if (token && authenticatedUsers.get(token) === undefined) {
    189 |     jwt.verify(token, publicKey, (err: Error | null, decoded: any) => {
    190 |       if (err === null && decoded?.data !== undefined) {
    191 |         authenticatedUsers.put(token, decoded)
```

---

### 476. 🟧 HIGH — Broken authentication
**`routes/fileServer.ts:26`** — User-controlled bypass of security check

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken authentication** |
| **Check** | User-controlled bypass of security check (PSA-JS-090, CWE-290, CWE-807) |
| **Severity / precision** | high / medium |
| **Location** | `routes/fileServer.ts` line 26 |
| **Finding** | This security decision depends on params, which the client controls. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `params` — `routes/fileServer.ts:14`

**Code at the finding**
```text
     23 |   }
     24 | 
     25 |   function verify (file: string, res: Response, next: NextFunction) {
>    26 |     if (file && (endsWithAllowlistedFileType(file) || (file === 'incident-support.kdbx'))) {
     27 |       file = security.cutOffPoisonNullByte(file)
     28 | 
     29 |       challengeUtils.solveIf(challenges.directoryListingChallenge, () => { return file.toLowerCase() === 'acquisitions.md' })
```

---

### 477. 🟧 HIGH — Broken authentication
**`routes/verify.ts:118`** — User-controlled bypass of security check

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken authentication** |
| **Check** | User-controlled bypass of security check (PSA-JS-090, CWE-290, CWE-807) |
| **Severity / precision** | high / medium |
| **Location** | `routes/verify.ts` line 118 |
| **Finding** | This security decision depends on headers, which the client controls. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `headers` — `lib/utils.ts:163`

**Code at the finding**
```text
    115 | 
    116 | function jwtChallenge (challenge: Challenge, req: Request, algorithm: string, email: string | RegExp) {
    117 |   const token = utils.jwtFrom(req)
>   118 |   if (token) {
    119 |     const decoded = jws.decode(token) ? jwt.decode(token) : null
    120 | 
    121 |     if (decoded === null || typeof decoded === 'string') {
```

---

### 478. 🟧 HIGH — Weak cryptography
**`lib/insecurity.ts:41`** — Use of a broken or weak cryptographic algorithm

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak cryptography** |
| **Check** | Use of a broken or weak cryptographic algorithm (PSA-JS-096, CWE-327, CWE-328) |
| **Severity / precision** | high / high |
| **Location** | `lib/insecurity.ts` line 41 |
| **Finding** | Sensitive data from clearTextPassword is used by a broken or weak cryptographic algorithm. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `clearTextPassword` — `models/user.ts:73`
- `password` — `routes/2fa.ts:107`
- `password` — `routes/2fa.ts:152`
- `currentPassword` — `routes/changePassword.ts:39`
- `req.body.password` — `routes/login.ts:34`
- `password` — `test/api/2fa.test.ts:323`
- `password` — `test/api/2fa.test.ts:411`

**Code at the finding**
```text
     38 |   updateFrom: (req: Request, user: ResponseWithUser) => any
     39 | }
     40 | 
>    41 | export const hash = (data: string) => crypto.createHash('md5').update(data).digest('hex')
     42 | export const hmac = (data: string) => crypto.createHmac('sha256', 'pa4qacea4VK9t9nGv7yZtwmj').update(data).digest('hex')
     43 | 
     44 | export const cutOffPoisonNullByte = (str: string) => {
```

---

### 479. 🟧 HIGH — Weak cryptography
**`lib/insecurity.ts:41`** — Use of password hash with insufficient computational effort

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak cryptography** |
| **Check** | Use of password hash with insufficient computational effort (PSA-JS-098, CWE-916) |
| **Severity / precision** | high / high |
| **Location** | `lib/insecurity.ts` line 41 |
| **Finding** | Password from clearTextPassword is hashed insecurely. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `clearTextPassword` — `models/user.ts:73`
- `password` — `routes/2fa.ts:107`
- `password` — `routes/2fa.ts:152`
- `currentPassword` — `routes/changePassword.ts:39`
- `req.body.password` — `routes/login.ts:34`
- `password` — `test/api/2fa.test.ts:323`
- `password` — `test/api/2fa.test.ts:411`

**Code at the finding**
```text
     38 |   updateFrom: (req: Request, user: ResponseWithUser) => any
     39 | }
     40 | 
>    41 | export const hash = (data: string) => crypto.createHash('md5').update(data).digest('hex')
     42 | export const hmac = (data: string) => crypto.createHmac('sha256', 'pa4qacea4VK9t9nGv7yZtwmj').update(data).digest('hex')
     43 | 
     44 | export const cutOffPoisonNullByte = (str: string) => {
```

---

### 480. 🟧 HIGH — Insecure randomness
**`lib/insecurity.ts:53`** — Insecure randomness

| Field | Value |
|---|---|
| **Vulnerability type** | **Insecure randomness** |
| **Check** | Insecure randomness (PSA-JS-099, CWE-338) |
| **Severity / precision** | high / high |
| **Location** | `lib/insecurity.ts` line 53 |
| **Finding** | This uses a cryptographically insecure random number generated at Math.random() in a security context. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `Math.random()` — `lib/insecurity.ts:53`

**Code at the finding**
```text
     50 | }
     51 | 
     52 | export const isAuthorized = () => expressJwt(({ secret: publicKey }) as any)
>    53 | export const denyAll = () => expressJwt({ secret: '' + Math.random() } as any)
     54 | export const authorize = (user = {}) => jwt.sign(user, privateKey, { expiresIn: '6h', algorithm: 'RS256' })
     55 | export const verify = (token: string) => token ? (jws.verify as ((token: string, secret: string) => boolean))(token, publicKey) : false
     56 | export const decode = (token: string) => { return jws.decode(token)?.payload }
```

---

### 481. 🟧 HIGH — Cross-site request forgery
**`server.ts:319`** — Missing CSRF middleware

| Field | Value |
|---|---|
| **Vulnerability type** | **Cross-site request forgery** |
| **Check** | Missing CSRF middleware (PSA-JS-102, CWE-352) |
| **Severity / precision** | high / high |
| **Location** | `server.ts` line 319 |
| **Finding** | This cookie middleware is serving a request handler without CSRF protection [JS-17]. Add csurf or an equivalent token check. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    316 |   }
    317 | 
    318 |   app.use(express.static(path.resolve('frontend/dist/frontend'), { setHeaders: setStaticFileHeaders }))
>   319 |   app.use(cookieParser('kekse'))
    320 |   // vuln-code-snippet end directoryListingChallenge accessLogDisclosureChallenge
    321 | 
    322 |   /* Serve vendor dependencies locally instead of from CDN */
```

---

### 482. 🟧 HIGH — Missing JWT verification
**`frontend/src/app/app.guard.ts:35`** — JWT missing secret or public key verification (decoded request data)

| Field | Value |
|---|---|
| **Vulnerability type** | **Missing JWT verification** |
| **Check** | JWT missing secret or public key verification (decoded request data) (PSA-JS-103, CWE-347) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/app/app.guard.ts` line 35 |
| **Finding** | Decoding JWT localStorage.getItem('token') without signature verification. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     32 | 
     33 |   tokenDecode () {
     34 |     let payload: any = null
>    35 |     const token = localStorage.getItem('token')
     36 |     if (token) {
     37 |       try {
     38 |         payload = jwtDecode(token)
```

---

### 483. 🟧 HIGH — Missing JWT verification
**`frontend/src/app/last-login-ip/last-login-ip.component.ts:35`** — JWT missing secret or public key verification (decoded request data)

| Field | Value |
|---|---|
| **Vulnerability type** | **Missing JWT verification** |
| **Check** | JWT missing secret or public key verification (decoded request data) (PSA-JS-103, CWE-347) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/app/last-login-ip/last-login-ip.component.ts` line 35 |
| **Finding** | Decoding JWT localStorage.getItem('token') without signature verification. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     32 | 
     33 |   parseAuthToken () {
     34 |     let payload = {} as any
>    35 |     const token = localStorage.getItem('token')
     36 |     if (token) {
     37 |       payload = jwtDecode(token)
     38 |       if (payload.data.lastLoginIp) {
```

---

### 484. 🟧 HIGH — Missing JWT verification
**`frontend/src/hacking-instructor/helpers/helpers.ts:186`** — JWT missing secret or public key verification (decoded request data)

| Field | Value |
|---|---|
| **Vulnerability type** | **Missing JWT verification** |
| **Check** | JWT missing secret or public key verification (decoded request data) (PSA-JS-103, CWE-347) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/hacking-instructor/helpers/helpers.ts` line 186 |
| **Finding** | Decoding JWT localStorage.getItem('token') without signature verification. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    183 |     while (true) {
    184 |       let role = ''
    185 |       try {
>   186 |         const token: string = localStorage.getItem('token')
    187 |         const decodedToken = jwtDecode(token)
    188 |         const payload = decodedToken as any
    189 |         role = payload.data.role
```

---

### 485. 🟧 HIGH — Missing JWT verification
**`lib/utils.ts:163`** — JWT missing secret or public key verification (decoded request data)

| Field | Value |
|---|---|
| **Vulnerability type** | **Missing JWT verification** |
| **Check** | JWT missing secret or public key verification (decoded request data) (PSA-JS-103, CWE-347) |
| **Severity / precision** | high / high |
| **Location** | `lib/utils.ts` line 163 |
| **Finding** | Decoding JWT headers without signature verification. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    160 |   }
    161 | }
    162 | 
>   163 | export const jwtFrom = ({ headers }: { headers: any }) => {
    164 |   if (headers?.authorization) {
    165 |     const parts = headers.authorization.split(' ')
    166 |     if (parts.length === 2) {
```

---

### 486. 🟧 HIGH — Missing JWT verification
**`routes/authenticatedUsers.ts:17`** — JWT missing secret or public key verification (decoded request data)

| Field | Value |
|---|---|
| **Vulnerability type** | **Missing JWT verification** |
| **Check** | JWT missing secret or public key verification (decoded request data) (PSA-JS-103, CWE-347) |
| **Severity / precision** | high / high |
| **Location** | `routes/authenticatedUsers.ts` line 17 |
| **Finding** | Decoding JWT security.authenticatedUsers.tokenOf(user) without signature verification. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     14 |     res.json({
     15 |       status: 'success',
     16 |       data: users.map((user) => {
>    17 |         const userToken = security.authenticatedUsers.tokenOf(user)
     18 |         let lastLoginTime: number | null = null
     19 |         if (userToken) {
     20 |           const parsedToken = decode(userToken, { json: true })
```

---

### 487. 🟧 HIGH — Missing JWT verification
**`frontend/src/app/app.guard.ts:35`** — JWT missing secret or public key verification (decoded local token)

| Field | Value |
|---|---|
| **Vulnerability type** | **Missing JWT verification** |
| **Check** | JWT missing secret or public key verification (decoded local token) (PSA-JS-104, CWE-347) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/app.guard.ts` line 35 |
| **Finding** | Decoding JWT localStorage.getItem('token') without signature verification. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     32 | 
     33 |   tokenDecode () {
     34 |     let payload: any = null
>    35 |     const token = localStorage.getItem('token')
     36 |     if (token) {
     37 |       try {
     38 |         payload = jwtDecode(token)
```

---

### 488. 🟧 HIGH — Missing JWT verification
**`frontend/src/app/last-login-ip/last-login-ip.component.ts:35`** — JWT missing secret or public key verification (decoded local token)

| Field | Value |
|---|---|
| **Vulnerability type** | **Missing JWT verification** |
| **Check** | JWT missing secret or public key verification (decoded local token) (PSA-JS-104, CWE-347) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/app/last-login-ip/last-login-ip.component.ts` line 35 |
| **Finding** | Decoding JWT localStorage.getItem('token') without signature verification. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     32 | 
     33 |   parseAuthToken () {
     34 |     let payload = {} as any
>    35 |     const token = localStorage.getItem('token')
     36 |     if (token) {
     37 |       payload = jwtDecode(token)
     38 |       if (payload.data.lastLoginIp) {
```

---

### 489. 🟧 HIGH — Missing JWT verification
**`frontend/src/hacking-instructor/helpers/helpers.ts:186`** — JWT missing secret or public key verification (decoded local token)

| Field | Value |
|---|---|
| **Vulnerability type** | **Missing JWT verification** |
| **Check** | JWT missing secret or public key verification (decoded local token) (PSA-JS-104, CWE-347) |
| **Severity / precision** | high / medium |
| **Location** | `frontend/src/hacking-instructor/helpers/helpers.ts` line 186 |
| **Finding** | Decoding JWT localStorage.getItem('token') without signature verification. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    183 |     while (true) {
    184 |       let role = ''
    185 |       try {
>   186 |         const token: string = localStorage.getItem('token')
    187 |         const decodedToken = jwtDecode(token)
    188 |         const payload = decodedToken as any
    189 |         role = payload.data.role
```

---

### 490. 🟧 HIGH — Missing JWT verification
**`lib/utils.ts:163`** — JWT missing secret or public key verification (decoded local token)

| Field | Value |
|---|---|
| **Vulnerability type** | **Missing JWT verification** |
| **Check** | JWT missing secret or public key verification (decoded local token) (PSA-JS-104, CWE-347) |
| **Severity / precision** | high / medium |
| **Location** | `lib/utils.ts` line 163 |
| **Finding** | Decoding JWT headers without signature verification. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    160 |   }
    161 | }
    162 | 
>   163 | export const jwtFrom = ({ headers }: { headers: any }) => {
    164 |   if (headers?.authorization) {
    165 |     const parts = headers.authorization.split(' ')
    166 |     if (parts.length === 2) {
```

---

### 491. 🟧 HIGH — Missing JWT verification
**`routes/authenticatedUsers.ts:17`** — JWT missing secret or public key verification (decoded local token)

| Field | Value |
|---|---|
| **Vulnerability type** | **Missing JWT verification** |
| **Check** | JWT missing secret or public key verification (decoded local token) (PSA-JS-104, CWE-347) |
| **Severity / precision** | high / medium |
| **Location** | `routes/authenticatedUsers.ts` line 17 |
| **Finding** | Decoding JWT security.authenticatedUsers.tokenOf(user) without signature verification. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     14 |     res.json({
     15 |       status: 'success',
     16 |       data: users.map((user) => {
>    17 |         const userToken = security.authenticatedUsers.tokenOf(user)
     18 |         let lastLoginTime: number | null = null
     19 |         if (userToken) {
     20 |           const parsedToken = decode(userToken, { json: true })
```

---

### 492. 🟧 HIGH — NoSQL injection
**`routes/likeProductReviews.ts:25`** — NoSQL injection

| Field | Value |
|---|---|
| **Vulnerability type** | **NoSQL injection** |
| **Check** | NoSQL injection (PSA-JS-186, CWE-943) |
| **Severity / precision** | high / high |
| **Location** | `routes/likeProductReviews.ts` line 25 |
| **Finding** | This query filter depends on untrusted input from req.body.id. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.id` — `routes/likeProductReviews.ts:18`

**Code at the finding**
```text
     22 |     }
     23 | 
     24 |     try {
>    25 |       const review = await db.reviewsCollection.findOne({ _id: id })
     26 |       if (!review) {
     27 |         return res.status(404).json({ error: 'Not found' })
     28 |       }
```

---

### 493. 🟧 HIGH — NoSQL injection
**`routes/likeProductReviews.ts:36`** — NoSQL injection

| Field | Value |
|---|---|
| **Vulnerability type** | **NoSQL injection** |
| **Check** | NoSQL injection (PSA-JS-186, CWE-943) |
| **Severity / precision** | high / high |
| **Location** | `routes/likeProductReviews.ts` line 36 |
| **Finding** | This query filter depends on untrusted input from req.body.id. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.id` — `routes/likeProductReviews.ts:18`

**Code at the finding**
```text
     33 |       }
     34 | 
     35 |       await db.reviewsCollection.update(
>    36 |         { _id: id },
     37 |         { $inc: { likesCount: 1 } }
     38 |       )
     39 | 
```

---

### 494. 🟧 HIGH — NoSQL injection
**`routes/likeProductReviews.ts:43`** — NoSQL injection

| Field | Value |
|---|---|
| **Vulnerability type** | **NoSQL injection** |
| **Check** | NoSQL injection (PSA-JS-186, CWE-943) |
| **Severity / precision** | high / high |
| **Location** | `routes/likeProductReviews.ts` line 43 |
| **Finding** | This query filter depends on untrusted input from req.body.id. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.id` — `routes/likeProductReviews.ts:18`

**Code at the finding**
```text
     40 |       // Artificial wait for timing attack challenge
     41 |       await sleep(150)
     42 |       try {
>    43 |         const updatedReview: Review = await db.reviewsCollection.findOne({ _id: id })
     44 |         const updatedLikedBy = updatedReview.likedBy
     45 |         updatedLikedBy.push(user.data.email)
     46 | 
```

---

### 495. 🟧 HIGH — NoSQL injection
**`routes/likeProductReviews.ts:51`** — NoSQL injection

| Field | Value |
|---|---|
| **Vulnerability type** | **NoSQL injection** |
| **Check** | NoSQL injection (PSA-JS-186, CWE-943) |
| **Severity / precision** | high / high |
| **Location** | `routes/likeProductReviews.ts` line 51 |
| **Finding** | This query filter depends on untrusted input from req.body.id. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.id` — `routes/likeProductReviews.ts:18`

**Code at the finding**
```text
     48 |         challengeUtils.solveIf(challenges.timingAttackChallenge, () => count > 2)
     49 | 
     50 |         const result = await db.reviewsCollection.update(
>    51 |           { _id: id },
     52 |           { $set: { likedBy: updatedLikedBy } }
     53 |         )
     54 |         res.json(result)
```

---

### 496. 🟧 HIGH — NoSQL injection
**`routes/updateProductReviews.ts:18`** — NoSQL injection

| Field | Value |
|---|---|
| **Vulnerability type** | **NoSQL injection** |
| **Check** | NoSQL injection (PSA-JS-186, CWE-943) |
| **Severity / precision** | high / high |
| **Location** | `routes/updateProductReviews.ts` line 18 |
| **Finding** | This query filter depends on untrusted input from req.body.id. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.id` — `routes/updateProductReviews.ts:18`

**Code at the finding**
```text
     15 |   return (req: Request, res: Response, next: NextFunction) => {
     16 |     const user = security.authenticatedUsers.from(req) // vuln-code-snippet vuln-line forgedReviewChallenge
     17 |     db.reviewsCollection.update( // vuln-code-snippet neutral-line forgedReviewChallenge
>    18 |       { _id: req.body.id }, // vuln-code-snippet vuln-line noSqlReviewsChallenge forgedReviewChallenge
     19 |       { $set: { message: req.body.message } },
     20 |       { multi: true } // vuln-code-snippet vuln-line noSqlReviewsChallenge
     21 |     ).then(
```

---

### 497. 🟧 HIGH — Broken access control
**`server.ts:339`** — Admin route with no role or permission check

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Admin route with no role or permission check (PSA-JS-194, CWE-285, CWE-269, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `server.ts` line 339 |
| **Finding** | Missing access control [JS-19]: state-changing route checks that the user is logged in but not a role, although other routes of its router do. Restrict the route to the administrator role (`requireRole("admin")`, `authorize`, a permission check). |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    336 | 
    337 |   app.use(express.urlencoded({ extended: true }))
    338 |   /* File Upload */
>   339 |   app.post('/file-upload', uploadToMemory.single('file'), ensureFileIsPassed, metrics.observeFileUploadMetricsMiddleware(), checkUploadSize, checkFileType, handleZipFileUpload, handleXmlUpload, handleYamlUpload)
    340 |   app.post('/profile/image/file', uploadToMemory.single('file'), ensureFileIsPassed, metrics.observeFileUploadMetricsMiddleware(), utils.asyncHandler(profileImageFileUpload()))
    341 |   app.post('/profile/image/url', uploadToMemory.single('file'), utils.asyncHandler(profileImageUrlUpload()))
    342 |   app.post('/rest/memories', uploadToDisk.single('image'), ensureFileIsPassed, security.appendUserId(), metrics.observeFileUploadMetricsMiddleware(), utils.asyncHandler(addMemory()))
```

---

### 498. 🟧 HIGH — Broken access control
**`server.ts:342`** — Admin route with no role or permission check

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Admin route with no role or permission check (PSA-JS-194, CWE-285, CWE-269, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `server.ts` line 342 |
| **Finding** | Missing access control [JS-19]: state-changing route checks that the user is logged in but not a role, although other routes of its router do. Restrict the route to the administrator role (`requireRole("admin")`, `authorize`, a permission check). |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    339 |   app.post('/file-upload', uploadToMemory.single('file'), ensureFileIsPassed, metrics.observeFileUploadMetricsMiddleware(), checkUploadSize, checkFileType, handleZipFileUpload, handleXmlUpload, handleYamlUpload)
    340 |   app.post('/profile/image/file', uploadToMemory.single('file'), ensureFileIsPassed, metrics.observeFileUploadMetricsMiddleware(), utils.asyncHandler(profileImageFileUpload()))
    341 |   app.post('/profile/image/url', uploadToMemory.single('file'), utils.asyncHandler(profileImageUrlUpload()))
>   342 |   app.post('/rest/memories', uploadToDisk.single('image'), ensureFileIsPassed, security.appendUserId(), metrics.observeFileUploadMetricsMiddleware(), utils.asyncHandler(addMemory()))
    343 | 
    344 |   app.use(express.text({ type: '*/*' }))
    345 |   app.use(function jsonParser (req: Request, res: Response, next: NextFunction) {
```

---

### 499. 🟧 HIGH — Broken access control
**`lib/challengeUtils.ts:113`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `lib/challengeUtils.ts` line 113 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.body.key with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.key` — `routes/vulnCodeSnippet.ts:71`

**Code at the finding**
```text
    110 | 
    111 | export const solveFindIt = async function (key: ChallengeKey, isRestore: boolean = false) {
    112 |   const solvedChallenge = challenges[key]
>   113 |   await ChallengeModel.update({ codingChallengeStatus: 1 }, { where: { key, codingChallengeStatus: { [Op.lt]: 2 } } })
    114 |   logger.info(`${isRestore ? colors.grey('Restored') : colors.green('Solved')} 'Find It' phase of coding challenge ${colors.cyan(solvedChallenge.key)} (${solvedChallenge.name})`)
    115 |   if (!isRestore) {
    116 |     accuracy.storeFindItVerdict(solvedChallenge.key, true)
```

---

### 500. 🟧 HIGH — Broken access control
**`lib/challengeUtils.ts:125`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `lib/challengeUtils.ts` line 125 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.body.key with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.key` — `routes/vulnCodeFixes.ts:73`

**Code at the finding**
```text
    122 | 
    123 | export const solveFixIt = async function (key: ChallengeKey, isRestore: boolean = false) {
    124 |   const solvedChallenge = challenges[key]
>   125 |   await ChallengeModel.update({ codingChallengeStatus: 2 }, { where: { key } })
    126 |   logger.info(`${isRestore ? colors.grey('Restored') : colors.green('Solved')} 'Fix It' phase of coding challenge ${colors.cyan(solvedChallenge.key)} (${solvedChallenge.name})`)
    127 |   if (!isRestore) {
    128 |     accuracy.storeFixItVerdict(solvedChallenge.key, true)
```

---

### 501. 🟧 HIGH — Broken access control
**`routes/address.ts:18`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/address.ts` line 18 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.params.id with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.params.id` — `routes/address.ts:18`
- `req.body.UserId` — `routes/address.ts:18`

**Code at the finding**
```text
     15 | 
     16 | export function getAddressById () {
     17 |   return async (req: Request, res: Response) => {
>    18 |     const address = await AddressModel.findOne({ where: { id: req.params.id, UserId: req.body.UserId } })
     19 |     if (address != null) {
     20 |       res.status(200).json({ status: 'success', data: address })
     21 |     } else {
```

---

### 502. 🟧 HIGH — Broken access control
**`routes/address.ts:29`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/address.ts` line 29 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.params.id with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.params.id` — `routes/address.ts:29`
- `req.body.UserId` — `routes/address.ts:29`

**Code at the finding**
```text
     26 | 
     27 | export function delAddressById () {
     28 |   return async (req: Request, res: Response) => {
>    29 |     const address = await AddressModel.destroy({ where: { id: req.params.id, UserId: req.body.UserId } })
     30 |     if (address) {
     31 |       res.status(200).json({ status: 'success', data: 'Address deleted successfully.' })
     32 |     } else {
```

---

### 503. 🟧 HIGH — Broken access control
**`routes/basket.ts:19`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/basket.ts` line 19 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.params.id with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.params.id` — `routes/basket.ts:18`

**Code at the finding**
```text
     16 |   return async (req: Request, res: Response, next: NextFunction) => {
     17 |     try {
     18 |       const id = req.params.id
>    19 |       const basket = await BasketModel.findOne({ where: { id }, include: [{ model: ProductModel, paranoid: false, as: 'Products' }] })
     20 |       /* jshint eqeqeq:false */
     21 |       challengeUtils.solveIf(challenges.basketAccessChallenge, () => {
     22 |         const user = security.authenticatedUsers.from(req)
```

---

### 504. 🟧 HIGH — Broken access control
**`routes/basketItems.ts:68`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/basketItems.ts` line 68 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.params.id with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.params.id` — `routes/basketItems.ts:68`

**Code at the finding**
```text
     65 | export function quantityCheckBeforeBasketItemUpdate () {
     66 |   return async (req: Request, res: Response, next: NextFunction) => {
     67 |     try {
>    68 |       const item = await BasketItemModel.findOne({ where: { id: req.params.id } })
     69 |       const user = security.authenticatedUsers.from(req)
     70 |       challengeUtils.solveIf(challenges.basketManipulateChallenge, () => { return user && req.body.BasketId && user.bid != req.body.BasketId }) // eslint-disable-line eqeqeq
     71 |       if (req.body.quantity) {
```

---

### 505. 🟧 HIGH — Broken access control
**`routes/basketItems.ts:88`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/basketItems.ts` line 88 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.body.ProductId with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.ProductId` — `routes/basketItems.ts:60`

**Code at the finding**
```text
     85 | }
     86 | 
     87 | async function quantityCheck (req: Request, res: Response, next: NextFunction, id: number, quantity: number) {
>    88 |   const product = await QuantityModel.findOne({ where: { ProductId: id } })
     89 |   if (product == null) {
     90 |     throw new Error('No such product found!')
     91 |   }
```

---

### 506. 🟧 HIGH — Broken access control
**`routes/captcha.ts:37`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/captcha.ts` line 37 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.body.captchaId with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.captchaId` — `routes/captcha.ts:37`

**Code at the finding**
```text
     34 | 
     35 | export const verifyCaptcha = () => async (req: Request, res: Response, next: NextFunction) => {
     36 |   try {
>    37 |     const captcha = await CaptchaModel.findOne({ where: { captchaId: req.body.captchaId } })
     38 |     if ((captcha != null) && req.body.captcha === captcha.answer) {
     39 |       next()
     40 |     } else {
```

---

### 507. 🟧 HIGH — Broken access control
**`routes/coupon.ts:18`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/coupon.ts` line 18 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from params with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `params` — `routes/coupon.ts:11`

**Code at the finding**
```text
     15 |       const discount = security.discountFromCoupon(coupon)
     16 |       coupon = discount ? coupon : null
     17 | 
>    18 |       const basket = await BasketModel.findByPk(id)
     19 |       if (!basket) {
     20 |         next(new Error(`Basket with id=${id} does not exist.`))
     21 |         return
```

---

### 508. 🟧 HIGH — Broken access control
**`routes/delivery.ts:34`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/delivery.ts` line 34 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.params.id with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.params.id` — `routes/delivery.ts:34`

**Code at the finding**
```text
     31 | 
     32 | export function getDeliveryMethod () {
     33 |   return async (req: Request, res: Response, next: NextFunction) => {
>    34 |     const method = await DeliveryModel.findOne({ where: { id: req.params.id } })
     35 |     if (method != null) {
     36 |       const sendMethod = {
     37 |         id: method.id,
```

---

### 509. 🟧 HIGH — Broken access control
**`routes/deluxe.ts:19`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/deluxe.ts` line 19 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.body.UserId with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.UserId` — `routes/deluxe.ts:19`

**Code at the finding**
```text
     16 | export function upgradeToDeluxe () {
     17 |   return async (req: Request, res: Response, next: NextFunction) => {
     18 |     try {
>    19 |       const user = await UserModel.findOne({ where: { id: req.body.UserId, role: security.roles.customer } })
     20 |       if (user == null) {
     21 |         res.status(400).json({ status: 'error', error: 'Something went wrong. Please try again!' })
     22 |         return
```

---

### 510. 🟧 HIGH — Broken access control
**`routes/deluxe.ts:25`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/deluxe.ts` line 25 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.body.UserId with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.UserId` — `routes/deluxe.ts:25`

**Code at the finding**
```text
     22 |         return
     23 |       }
     24 |       if (req.body.paymentMode === 'wallet') {
>    25 |         const wallet = await WalletModel.findOne({ where: { UserId: req.body.UserId } })
     26 |         if ((wallet != null) && wallet.balance < 49) {
     27 |           res.status(400).json({ status: 'error', error: 'Insuffienct funds in Wallet' })
     28 |           return
```

---

### 511. 🟧 HIGH — Broken access control
**`routes/deluxe.ts:35`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/deluxe.ts` line 35 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.body.paymentId with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.paymentId` — `routes/deluxe.ts:35`
- `req.body.UserId` — `routes/deluxe.ts:35`

**Code at the finding**
```text
     32 |       }
     33 | 
     34 |       if (req.body.paymentMode === 'card') {
>    35 |         const card = await CardModel.findOne({ where: { id: req.body.paymentId, UserId: req.body.UserId } })
     36 |         if ((card == null) || card.expYear < new Date().getFullYear() || (card.expYear === new Date().getFullYear() && card.expMonth - 1 < new Date().getMonth())) {
     37 |           res.status(400).json({ status: 'error', error: 'Invalid Card' })
     38 |           return
```

---

### 512. 🟧 HIGH — Broken access control
**`routes/likeProductReviews.ts:36`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/likeProductReviews.ts` line 36 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.body.id with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.id` — `routes/likeProductReviews.ts:18`

**Code at the finding**
```text
     33 |       }
     34 | 
     35 |       await db.reviewsCollection.update(
>    36 |         { _id: id },
     37 |         { $inc: { likesCount: 1 } }
     38 |       )
     39 | 
```

---

### 513. 🟧 HIGH — Broken access control
**`routes/likeProductReviews.ts:51`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/likeProductReviews.ts` line 51 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.body.id with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.id` — `routes/likeProductReviews.ts:18`

**Code at the finding**
```text
     48 |         challengeUtils.solveIf(challenges.timingAttackChallenge, () => count > 2)
     49 | 
     50 |         const result = await db.reviewsCollection.update(
>    51 |           { _id: id },
     52 |           { $set: { likedBy: updatedLikedBy } }
     53 |         )
     54 |         res.json(result)
```

---

### 514. 🟧 HIGH — Broken access control
**`routes/order.ts:35`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/order.ts` line 35 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.params.id with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.params.id` — `routes/order.ts:34`

**Code at the finding**
```text
     32 | export function placeOrder () {
     33 |   return (req: Request, res: Response, next: NextFunction) => {
     34 |     const id = req.params.id
>    35 |     BasketModel.findOne({ where: { id }, include: [{ model: ProductModel, paranoid: false, as: 'Products' }] })
     36 |       .then(async (basket: BasketModel | null) => {
     37 |         if (basket != null) {
     38 |           const customer = security.authenticatedUsers.from(req)
```

---

### 515. 🟧 HIGH — Broken access control
**`routes/order.ts:51`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/order.ts` line 51 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.params.id with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.params.id` — `routes/order.ts:34`

**Code at the finding**
```text
     48 |             void (async () => {
     49 |               try {
     50 |                 void basket.update({ coupon: null })
>    51 |                 await BasketItemModel.destroy({ where: { BasketId: id } })
     52 |                 res.json({ orderConfirmation: orderId })
     53 |               } catch (error: unknown) {
     54 |                 next(error)
```

---

### 516. 🟧 HIGH — Broken access control
**`routes/order.ts:125`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/order.ts` line 125 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.body.orderDetails.deliveryMethodId with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.orderDetails.deliveryMethodId` — `routes/order.ts:125`

**Code at the finding**
```text
    122 |             eta: 5
    123 |           }
    124 |           if (req.body.orderDetails?.deliveryMethodId) {
>   125 |             const deliveryMethodFromModel = await DeliveryModel.findOne({ where: { id: req.body.orderDetails.deliveryMethodId } })
    126 |             if (deliveryMethodFromModel != null) {
    127 |               deliveryMethod.deluxePrice = deliveryMethodFromModel.deluxePrice
    128 |               deliveryMethod.price = deliveryMethodFromModel.price
```

---

### 517. 🟧 HIGH — Broken access control
**`routes/order.ts:148`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/order.ts` line 148 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.body.UserId with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.UserId` — `routes/order.ts:146`
- `req.body.UserId` — `routes/order.ts:148`

**Code at the finding**
```text
    145 | 
    146 |           if (req.body.UserId) {
    147 |             if (req.body.orderDetails && req.body.orderDetails.paymentId === 'wallet') {
>   148 |               const wallet = await WalletModel.findOne({ where: { UserId: req.body.UserId } })
    149 |               if ((wallet != null) && wallet.balance >= totalPrice) {
    150 |                 await WalletModel.decrement({ balance: totalPrice }, { where: { UserId: req.body.UserId } })
    151 |               } else {
```

---

### 518. 🟧 HIGH — Broken access control
**`routes/passkey.ts:190`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/passkey.ts` line 190 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.body with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body` — `routes/passkey.ts:181`

**Code at the finding**
```text
    187 |     return
    188 |   }
    189 | 
>   190 |   const passkey = await PasskeyModel.findOne({ where: { credentialID: assertion.id } })
    191 |   if (!passkey) {
    192 |     res.status(401).send(res.__('No account found for this passkey.'))
    193 |     return
```

---

### 519. 🟧 HIGH — Broken access control
**`routes/payment.ts:41`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/payment.ts` line 41 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.params.id with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.params.id` — `routes/payment.ts:41`
- `req.body.UserId` — `routes/payment.ts:41`

**Code at the finding**
```text
     38 | 
     39 | export function getPaymentMethodById () {
     40 |   return async (req: Request, res: Response, next: NextFunction) => {
>    41 |     const card = await CardModel.findOne({ where: { id: req.params.id, UserId: req.body.UserId } })
     42 |     const displayableCard: displayCard = {
     43 |       UserId: 0,
     44 |       id: 0,
```

---

### 520. 🟧 HIGH — Broken access control
**`routes/payment.ts:70`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/payment.ts` line 70 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.params.id with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.params.id` — `routes/payment.ts:70`
- `req.body.UserId` — `routes/payment.ts:70`

**Code at the finding**
```text
     67 | 
     68 | export function delPaymentMethodById () {
     69 |   return async (req: Request, res: Response, next: NextFunction) => {
>    70 |     const card = await CardModel.destroy({ where: { id: req.params.id, UserId: req.body.UserId } })
     71 |     if (card) {
     72 |       res.status(200).json({ status: 'success', data: 'Card deleted successfully.' })
     73 |     } else {
```

---

### 521. 🟧 HIGH — Broken access control
**`routes/resetPassword.ts:35`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/resetPassword.ts` line 35 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from body with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `body` — `routes/resetPassword.ts:17`

**Code at the finding**
```text
     32 |       return
     33 |     }
     34 |     try {
>    35 |       const data = await SecurityAnswerModel.findOne({
     36 |         include: [{
     37 |           model: UserModel,
     38 |           where: { email }
```

---

### 522. 🟧 HIGH — Broken access control
**`routes/securityQuestion.ts:15`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/securityQuestion.ts` line 15 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from query with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `query` — `routes/securityQuestion.ts:12`

**Code at the finding**
```text
     12 |   return async ({ query }: Request, res: Response, next: NextFunction) => {
     13 |     const email = query.email
     14 |     try {
>    15 |       const answer = await SecurityAnswerModel.findOne({
     16 |         include: [{
     17 |           model: UserModel,
     18 |           where: { email: email?.toString() }
```

---

### 523. 🟧 HIGH — Broken access control
**`routes/updateProductReviews.ts:18`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/updateProductReviews.ts` line 18 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.body.id with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.id` — `routes/updateProductReviews.ts:18`

**Code at the finding**
```text
     15 |   return (req: Request, res: Response, next: NextFunction) => {
     16 |     const user = security.authenticatedUsers.from(req) // vuln-code-snippet vuln-line forgedReviewChallenge
     17 |     db.reviewsCollection.update( // vuln-code-snippet neutral-line forgedReviewChallenge
>    18 |       { _id: req.body.id }, // vuln-code-snippet vuln-line noSqlReviewsChallenge forgedReviewChallenge
     19 |       { $set: { message: req.body.message } },
     20 |       { multi: true } // vuln-code-snippet vuln-line noSqlReviewsChallenge
     21 |     ).then(
```

---

### 524. 🟧 HIGH — Broken access control
**`routes/wallet.ts:12`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/wallet.ts` line 12 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.body.UserId with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.UserId` — `routes/wallet.ts:12`

**Code at the finding**
```text
      9 | 
     10 | export function getWalletBalance () {
     11 |   return async (req: Request, res: Response, next: NextFunction) => {
>    12 |     const wallet = await WalletModel.findOne({ where: { UserId: req.body.UserId } })
     13 |     if (wallet != null) {
     14 |       res.status(200).json({ status: 'success', data: wallet.balance })
     15 |     } else {
```

---

### 525. 🟧 HIGH — Broken access control
**`routes/wallet.ts:24`** — Insecure direct object reference (missing owner check)

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Insecure direct object reference (missing owner check) (PSA-JS-195, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/wallet.ts` line 24 |
| **Finding** | Insecure direct object reference [JS-20]: the record is looked up by an id from req.body.paymentId with no owner check. Add the owner to the query (`{ _id: id, owner: req.user.id }`) or compare `record.owner` with the current user. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.paymentId` — `routes/wallet.ts:23`
- `req.body.UserId` — `routes/wallet.ts:24`

**Code at the finding**
```text
     21 | export function addWalletBalance () {
     22 |   return async (req: Request, res: Response, next: NextFunction) => {
     23 |     const cardId = req.body.paymentId
>    24 |     const card = cardId ? await CardModel.findOne({ where: { id: cardId, UserId: req.body.UserId } }) : null
     25 |     if (card != null) {
     26 |       try {
     27 |         await WalletModel.increment({ balance: req.body.balance }, { where: { UserId: req.body.UserId } })
```

---

### 526. 🟧 HIGH — Missing authentication
**`lib/startup/registerWebsocketEvents.ts:19`** — WebSocket / Socket.IO server without authentication

| Field | Value |
|---|---|
| **Vulnerability type** | **Missing authentication** |
| **Check** | WebSocket / Socket.IO server without authentication (PSA-JS-196, CWE-306, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `lib/startup/registerWebsocketEvents.ts` line 19 |
| **Finding** | WebSocket security [JS-34]: Socket.IO server accepts every connection: no allowRequest and no authentication middleware or handshake check. Authenticate the handshake (verifyClient / upgrade handler / io.use) before accepting the connection. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     16 | }
     17 | 
     18 | const registerWebsocketEvents = (server: any) => {
>    19 |   const io = new Server(server, { cors: { origin: 'http://localhost:4200' } })
     20 |   globalWithSocketIO.io = io
     21 | 
     22 |   io.on('connection', (socket: any) => {
```

---

### 527. 🟧 HIGH — Weak JWT handling
**`frontend/src/app/app.guard.ts:38`** — JSON Web Token with no signature, weak secret or lax verification

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak JWT handling** |
| **Check** | JSON Web Token with no signature, weak secret or lax verification (PSA-JS-207, CWE-347, CWE-327, CWE-613) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/app/app.guard.ts` line 38 |
| **Finding** | JWT [JS-21]: the token is decoded without checking its signature, so the client chooses the claims the code reads. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     35 |     const token = localStorage.getItem('token')
     36 |     if (token) {
     37 |       try {
>    38 |         payload = jwtDecode(token)
     39 |       } catch (err) {
     40 |         console.log(err)
     41 |       }
```

---

### 528. 🟧 HIGH — Weak JWT handling
**`frontend/src/app/last-login-ip/last-login-ip.component.ts:37`** — JSON Web Token with no signature, weak secret or lax verification

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak JWT handling** |
| **Check** | JSON Web Token with no signature, weak secret or lax verification (PSA-JS-207, CWE-347, CWE-327, CWE-613) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/app/last-login-ip/last-login-ip.component.ts` line 37 |
| **Finding** | JWT [JS-21]: the token is decoded without checking its signature, so the client chooses the claims the code reads. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     34 |     let payload = {} as any
     35 |     const token = localStorage.getItem('token')
     36 |     if (token) {
>    37 |       payload = jwtDecode(token)
     38 |       if (payload.data.lastLoginIp) {
     39 | 
     40 |         this.lastLoginIp = this.sanitizer.bypassSecurityTrustHtml(`<small>${payload.data.lastLoginIp}</small>`)
```

---

### 529. 🟧 HIGH — Weak JWT handling
**`frontend/src/hacking-instructor/helpers/helpers.ts:187`** — JSON Web Token with no signature, weak secret or lax verification

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak JWT handling** |
| **Check** | JSON Web Token with no signature, weak secret or lax verification (PSA-JS-207, CWE-347, CWE-327, CWE-613) |
| **Severity / precision** | high / high |
| **Location** | `frontend/src/hacking-instructor/helpers/helpers.ts` line 187 |
| **Finding** | JWT [JS-21]: the token is decoded without checking its signature, so the client chooses the claims the code reads. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    184 |       let role = ''
    185 |       try {
    186 |         const token: string = localStorage.getItem('token')
>   187 |         const decodedToken = jwtDecode(token)
    188 |         const payload = decodedToken as any
    189 |         role = payload.data.role
    190 |       } catch {
```

---

### 530. 🟧 HIGH — Weak JWT handling
**`routes/authenticatedUsers.ts:20`** — JSON Web Token with no signature, weak secret or lax verification

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak JWT handling** |
| **Check** | JSON Web Token with no signature, weak secret or lax verification (PSA-JS-207, CWE-347, CWE-327, CWE-613) |
| **Severity / precision** | high / high |
| **Location** | `routes/authenticatedUsers.ts` line 20 |
| **Finding** | JWT [JS-21]: the token is decoded without checking its signature, so the client chooses the claims the code reads. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     17 |         const userToken = security.authenticatedUsers.tokenOf(user)
     18 |         let lastLoginTime: number | null = null
     19 |         if (userToken) {
>    20 |           const parsedToken = decode(userToken, { json: true })
     21 |           lastLoginTime = parsedToken ? Math.floor(new Date(parsedToken?.iat ?? 0 * 1000).getTime()) : null
     22 |         }
     23 | 
```

---

### 531. 🟧 HIGH — Weak JWT handling
**`test/api/2fa.test.ts:83`** — JSON Web Token with no signature, weak secret or lax verification

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak JWT handling** |
| **Check** | JSON Web Token with no signature, weak secret or lax verification (PSA-JS-207, CWE-347, CWE-327, CWE-613) |
| **Severity / precision** | high / high |
| **Location** | `test/api/2fa.test.ts` line 83 |
| **Finding** | JWT [JS-21]: the secret is shorter than 32 characters, so an HMAC-signed token can be brute-forced. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     80 |     const tmpTokenWurstbrot = jwt.sign({
     81 |       userId: 10,
     82 |       type: 'password_valid_needs_second_factor_token'
>    83 |     }, 'this_surly_isnt_the_right_key')
     84 | 
     85 |     const totpToken = generateSync({ secret: 'IFTXE3SPOEYVURT2MRYGI52TKJ4HC3KH' })
     86 | 
```

---

### 532. 🟧 HIGH — Weak JWT handling
**`test/api/basket.test.ts:65`** — JSON Web Token with no signature, weak secret or lax verification

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak JWT handling** |
| **Check** | JSON Web Token with no signature, weak secret or lax verification (PSA-JS-207, CWE-347, CWE-327, CWE-613) |
| **Severity / precision** | high / high |
| **Location** | `test/api/basket.test.ts` line 65 |
| **Finding** | JWT [JS-21]: the token header says alg none, so the token carries no signature and anyone can forge it. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     62 |   })
     63 | 
     64 |   void it('GET basket should accept forged JWTs', async () => {
>    65 |     const header = Buffer.from(JSON.stringify({ alg: 'none', typ: 'JWT' })).toString('base64url')
     66 |     const payload = Buffer.from(JSON.stringify({ data: { email: 'jim@juice-sh.op' }, iat: 1508639612, exp: 9999999999 })).toString('base64url')
     67 |     const unsignedToken = `${header}.${payload}.`
     68 |     const res = await request(app)
```

---

### 533. 🟧 HIGH — Hard-coded secret
**`lib/insecurity.ts:21`** — Secret in the source code recognised by its format

| Field | Value |
|---|---|
| **Vulnerability type** | **Hard-coded secret** |
| **Check** | Secret in the source code recognised by its format (PSA-JS-211, CWE-798, CWE-540) |
| **Severity / precision** | high / high |
| **Location** | `lib/insecurity.ts` line 21 |
| **Finding** | Hard-coded secret [JS-24]: this string is a private key. Load it from the environment or a secret manager and rotate it. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     18 | import * as z85 from 'z85'
     19 | 
     20 | export const publicKey = fs ? fs.readFileSync('encryptionkeys/jwt.pub', 'utf8') : 'placeholder-public-key'
>    21 | const privateKey = '-----BEGIN RSA PRIVATE KEY-----\r\nMIICXAIBAAKBgQDNwqLEe9wgTXCbC7+RPdDbBbeqjdbs4kOPOIGzqLpXvJXlxxW8iMz0EaM4BKUqYsIa+ndv3NAn2RxCd5ubVdJJcX43zO6Ko0TFEZx/65gY3BE0O6syCEmUP4qbSd6exou/F+WTISzbQ5FBVPVmhnYhG/kpwt/cIxK5iUn5hm+4tQIDAQABAoGBAI+8xiPoOrA+KMnG/T4jJsG6TsHQcDHvJi7o1IKC/hnIXha0atTX5AUkRRce95qSfvKFweXdJXSQ0JMGJyfuXgU6dI0TcseFRfewXAa/ssxAC+iUVR6KUMh1PE2wXLitfeI6JLvVtrBYswm2I7CtY0q8n5AGimHWVXJPLfGV7m0BAkEA+fqFt2LXbLtyg6wZyxMA/cnmt5Nt3U2dAu77MzFJvibANUNHE4HPLZxjGNXN+a6m0K6TD4kDdh5HfUYLWWRBYQJBANK3carmulBwqzcDBjsJ0YrIONBpCAsXxk8idXb8jL9aNIg15Wumm2enqqObahDHB5jnGOLmbasizvSVqypfM9UCQCQl8xIqy+YgURXzXCN+kwUgHinrutZms87Jyi+D8Br8NY0+Nlf+zHvXAomD2W5CsEK7C+8SLBr3k/TsnRWHJuECQHFE9RA2OP8WoaLPuGCyFXaxzICThSRZYluVnWkZtxsBhW2W8z1b8PvWUE7kMy7TnkzeJS2LSnaNHoyxi7IaPQUCQCwWU4U+v4lD7uYBw00Ga/xt+7+UqFPlPVdz1yyr4q24Zxaw0LgmuEvgU5dycq8N7JxjTubX0MIRR+G9fmDBBl8=\r\n-----END RSA PRIVATE KEY-----'
     22 | 
     23 | interface ResponseWithUser {
     24 |   status?: string
```

---

### 534. 🟧 HIGH — Weak cryptography
**`models/user.ts:73`** — Password passed to a wrapper around a weak hash or cipher

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak cryptography** |
| **Check** | Password passed to a wrapper around a weak hash or cipher (PSA-JS-212, CWE-916, CWE-327, CWE-328) |
| **Severity / precision** | high / high |
| **Location** | `models/user.ts` line 73 |
| **Finding** | Password from clearTextPassword is passed to security.hash(clearTextPassword), a wrapper around a hash or cipher unsuitable for passwords. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `clearTextPassword` — `models/user.ts:73`

**Code at the finding**
```text
     70 |       password: {
     71 |         type: DataTypes.STRING,
     72 |         set (clearTextPassword: string) {
>    73 |           this.setDataValue('password', security.hash(clearTextPassword)) // vuln-code-snippet vuln-line weakPasswordChallenge
     74 |         }
     75 |       }, // vuln-code-snippet end weakPasswordChallenge
     76 |       role: {
```

---

### 535. 🟧 HIGH — Weak cryptography
**`routes/2fa.ts:107`** — Password passed to a wrapper around a weak hash or cipher

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak cryptography** |
| **Check** | Password passed to a wrapper around a weak hash or cipher (PSA-JS-212, CWE-916, CWE-327, CWE-328) |
| **Severity / precision** | high / high |
| **Location** | `routes/2fa.ts` line 107 |
| **Finding** | Password from password is passed to security.hash(password), a wrapper around a hash or cipher unsuitable for passwords. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `password` — `routes/2fa.ts:107`

**Code at the finding**
```text
    104 | 
    105 |     const { password, setupToken, initialToken } = req.body
    106 | 
>   107 |     if (user.password !== security.hash(password)) {
    108 |       throw new Error('Password doesnt match stored password')
    109 |     }
    110 | 
```

---

### 536. 🟧 HIGH — Weak cryptography
**`routes/2fa.ts:152`** — Password passed to a wrapper around a weak hash or cipher

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak cryptography** |
| **Check** | Password passed to a wrapper around a weak hash or cipher (PSA-JS-212, CWE-916, CWE-327, CWE-328) |
| **Severity / precision** | high / high |
| **Location** | `routes/2fa.ts` line 152 |
| **Finding** | Password from password is passed to security.hash(password), a wrapper around a hash or cipher unsuitable for passwords. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `password` — `routes/2fa.ts:152`

**Code at the finding**
```text
    149 | 
    150 |     const { password } = req.body
    151 | 
>   152 |     if (user.password !== security.hash(password)) {
    153 |       throw new Error('Password doesnt match stored password')
    154 |     }
    155 | 
```

---

### 537. 🟧 HIGH — Weak cryptography
**`routes/changePassword.ts:39`** — Password passed to a wrapper around a weak hash or cipher

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak cryptography** |
| **Check** | Password passed to a wrapper around a weak hash or cipher (PSA-JS-212, CWE-916, CWE-327, CWE-328) |
| **Severity / precision** | high / high |
| **Location** | `routes/changePassword.ts` line 39 |
| **Finding** | Password from currentPassword is passed to security.hash(currentPassword), a wrapper around a hash or cipher unsuitable for passwords. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `currentPassword` — `routes/changePassword.ts:39`

**Code at the finding**
```text
     36 |       return
     37 |     }
     38 | 
>    39 |     if (currentPassword && security.hash(currentPassword) !== loggedInUser.data.password) {
     40 |       res.status(401).send(res.__('Current password is not correct.'))
     41 |       return
     42 |     }
```

---

### 538. 🟧 HIGH — Weak cryptography
**`routes/login.ts:34`** — Password passed to a wrapper around a weak hash or cipher

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak cryptography** |
| **Check** | Password passed to a wrapper around a weak hash or cipher (PSA-JS-212, CWE-916, CWE-327, CWE-328) |
| **Severity / precision** | high / high |
| **Location** | `routes/login.ts` line 34 |
| **Finding** | Password from req.body.password is passed to security.hash(req.body.password \|\| ''), a wrapper around a hash or cipher unsuitable for passwords. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.password` — `routes/login.ts:34`

**Code at the finding**
```text
     31 | 
     32 |   return (req: Request, res: Response, next: NextFunction) => {
     33 |     verifyPreLoginChallenges(req) // vuln-code-snippet hide-line
>    34 |     models.sequelize.query(`SELECT * FROM Users WHERE email = '${req.body.email || ''}' AND password = '${security.hash(req.body.password || '')}' AND deletedAt IS NULL`, { model: UserModel, plain: true }) // vuln-code-snippet vuln-line loginAdminChallenge loginBenderChallenge loginJimChallenge
     35 |       .then((authenticatedUser) => { // vuln-code-snippet neutral-line loginAdminChallenge loginBenderChallenge loginJimChallenge
     36 |         const user = utils.queryResultToJson(authenticatedUser)
     37 |         if (user.data?.id && user.data.totpSecret !== '') {
```

---

### 539. 🟧 HIGH — Weak cryptography
**`test/api/2fa.test.ts:323`** — Password passed to a wrapper around a weak hash or cipher

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak cryptography** |
| **Check** | Password passed to a wrapper around a weak hash or cipher (PSA-JS-212, CWE-916, CWE-327, CWE-328) |
| **Severity / precision** | high / high |
| **Location** | `test/api/2fa.test.ts` line 323 |
| **Finding** | Password from password is passed to security.hash(password), a wrapper around a hash or cipher unsuitable for passwords. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `password` — `test/api/2fa.test.ts:323`

**Code at the finding**
```text
    320 |       data: {
    321 |         id: 999,
    322 |         email,
>   323 |         password: security.hash(password),
    324 |         totpSecret: ''
    325 |       }
    326 |     })
```

---

### 540. 🟧 HIGH — Weak cryptography
**`test/api/2fa.test.ts:411`** — Password passed to a wrapper around a weak hash or cipher

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak cryptography** |
| **Check** | Password passed to a wrapper around a weak hash or cipher (PSA-JS-212, CWE-916, CWE-327, CWE-328) |
| **Severity / precision** | high / high |
| **Location** | `test/api/2fa.test.ts` line 411 |
| **Finding** | Password from password is passed to security.hash(password), a wrapper around a hash or cipher unsuitable for passwords. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `password` — `test/api/2fa.test.ts:411`

**Code at the finding**
```text
    408 |       data: {
    409 |         id: 998,
    410 |         email,
>   411 |         password: security.hash(password),
    412 |         totpSecret: 'KDR5FXSOLNV6A5UAQYCKROSJZF7SVML7'
    413 |       }
    414 |     })
```

---

### 541. 🟧 HIGH — Weak cryptography
**`models/user.ts:73`** — Sensitive data passed to a wrapper around a weak algorithm

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak cryptography** |
| **Check** | Sensitive data passed to a wrapper around a weak algorithm (PSA-JS-213, CWE-327, CWE-328) |
| **Severity / precision** | high / high |
| **Location** | `models/user.ts` line 73 |
| **Finding** | Sensitive data from clearTextPassword is passed to security.hash(clearTextPassword), a wrapper around a broken or weak cryptographic algorithm. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `clearTextPassword` — `models/user.ts:73`

**Code at the finding**
```text
     70 |       password: {
     71 |         type: DataTypes.STRING,
     72 |         set (clearTextPassword: string) {
>    73 |           this.setDataValue('password', security.hash(clearTextPassword)) // vuln-code-snippet vuln-line weakPasswordChallenge
     74 |         }
     75 |       }, // vuln-code-snippet end weakPasswordChallenge
     76 |       role: {
```

---

### 542. 🟧 HIGH — Weak cryptography
**`routes/2fa.ts:107`** — Sensitive data passed to a wrapper around a weak algorithm

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak cryptography** |
| **Check** | Sensitive data passed to a wrapper around a weak algorithm (PSA-JS-213, CWE-327, CWE-328) |
| **Severity / precision** | high / high |
| **Location** | `routes/2fa.ts` line 107 |
| **Finding** | Sensitive data from password is passed to security.hash(password), a wrapper around a broken or weak cryptographic algorithm. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `password` — `routes/2fa.ts:107`

**Code at the finding**
```text
    104 | 
    105 |     const { password, setupToken, initialToken } = req.body
    106 | 
>   107 |     if (user.password !== security.hash(password)) {
    108 |       throw new Error('Password doesnt match stored password')
    109 |     }
    110 | 
```

---

### 543. 🟧 HIGH — Weak cryptography
**`routes/2fa.ts:152`** — Sensitive data passed to a wrapper around a weak algorithm

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak cryptography** |
| **Check** | Sensitive data passed to a wrapper around a weak algorithm (PSA-JS-213, CWE-327, CWE-328) |
| **Severity / precision** | high / high |
| **Location** | `routes/2fa.ts` line 152 |
| **Finding** | Sensitive data from password is passed to security.hash(password), a wrapper around a broken or weak cryptographic algorithm. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `password` — `routes/2fa.ts:152`

**Code at the finding**
```text
    149 | 
    150 |     const { password } = req.body
    151 | 
>   152 |     if (user.password !== security.hash(password)) {
    153 |       throw new Error('Password doesnt match stored password')
    154 |     }
    155 | 
```

---

### 544. 🟧 HIGH — Weak cryptography
**`routes/changePassword.ts:39`** — Sensitive data passed to a wrapper around a weak algorithm

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak cryptography** |
| **Check** | Sensitive data passed to a wrapper around a weak algorithm (PSA-JS-213, CWE-327, CWE-328) |
| **Severity / precision** | high / high |
| **Location** | `routes/changePassword.ts` line 39 |
| **Finding** | Sensitive data from currentPassword is passed to security.hash(currentPassword), a wrapper around a broken or weak cryptographic algorithm. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `currentPassword` — `routes/changePassword.ts:39`

**Code at the finding**
```text
     36 |       return
     37 |     }
     38 | 
>    39 |     if (currentPassword && security.hash(currentPassword) !== loggedInUser.data.password) {
     40 |       res.status(401).send(res.__('Current password is not correct.'))
     41 |       return
     42 |     }
```

---

### 545. 🟧 HIGH — Weak cryptography
**`routes/login.ts:34`** — Sensitive data passed to a wrapper around a weak algorithm

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak cryptography** |
| **Check** | Sensitive data passed to a wrapper around a weak algorithm (PSA-JS-213, CWE-327, CWE-328) |
| **Severity / precision** | high / high |
| **Location** | `routes/login.ts` line 34 |
| **Finding** | Sensitive data from req.body.password is passed to security.hash(req.body.password \|\| ''), a wrapper around a broken or weak cryptographic algorithm. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.password` — `routes/login.ts:34`

**Code at the finding**
```text
     31 | 
     32 |   return (req: Request, res: Response, next: NextFunction) => {
     33 |     verifyPreLoginChallenges(req) // vuln-code-snippet hide-line
>    34 |     models.sequelize.query(`SELECT * FROM Users WHERE email = '${req.body.email || ''}' AND password = '${security.hash(req.body.password || '')}' AND deletedAt IS NULL`, { model: UserModel, plain: true }) // vuln-code-snippet vuln-line loginAdminChallenge loginBenderChallenge loginJimChallenge
     35 |       .then((authenticatedUser) => { // vuln-code-snippet neutral-line loginAdminChallenge loginBenderChallenge loginJimChallenge
     36 |         const user = utils.queryResultToJson(authenticatedUser)
     37 |         if (user.data?.id && user.data.totpSecret !== '') {
```

---

### 546. 🟧 HIGH — Weak cryptography
**`test/api/2fa.test.ts:323`** — Sensitive data passed to a wrapper around a weak algorithm

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak cryptography** |
| **Check** | Sensitive data passed to a wrapper around a weak algorithm (PSA-JS-213, CWE-327, CWE-328) |
| **Severity / precision** | high / high |
| **Location** | `test/api/2fa.test.ts` line 323 |
| **Finding** | Sensitive data from password is passed to security.hash(password), a wrapper around a broken or weak cryptographic algorithm. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `password` — `test/api/2fa.test.ts:323`

**Code at the finding**
```text
    320 |       data: {
    321 |         id: 999,
    322 |         email,
>   323 |         password: security.hash(password),
    324 |         totpSecret: ''
    325 |       }
    326 |     })
```

---

### 547. 🟧 HIGH — Weak cryptography
**`test/api/2fa.test.ts:411`** — Sensitive data passed to a wrapper around a weak algorithm

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak cryptography** |
| **Check** | Sensitive data passed to a wrapper around a weak algorithm (PSA-JS-213, CWE-327, CWE-328) |
| **Severity / precision** | high / high |
| **Location** | `test/api/2fa.test.ts` line 411 |
| **Finding** | Sensitive data from password is passed to security.hash(password), a wrapper around a broken or weak cryptographic algorithm. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `password` — `test/api/2fa.test.ts:411`

**Code at the finding**
```text
    408 |       data: {
    409 |         id: 998,
    410 |         email,
>   411 |         password: security.hash(password),
    412 |         totpSecret: 'KDR5FXSOLNV6A5UAQYCKROSJZF7SVML7'
    413 |       }
    414 |     })
```

---

### 548. 🟧 HIGH — Incomplete sanitization
**`data/static/codefixes/redirectChallenge_2.ts:15`** — Flawed URL allowlist check

| Field | Value |
|---|---|
| **Vulnerability type** | **Incomplete sanitization** |
| **Check** | Flawed URL allowlist check (PSA-JS-214, CWE-020, CWE-601) |
| **Severity / precision** | high / medium |
| **Location** | `data/static/codefixes/redirectChallenge_2.ts` line 15 |
| **Finding** | This URL check calls includes with each entry of an allowlist, so other URLs that contain, start or end with an allowed entry also pass. Parse the URL and compare its origin or host for equality. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     12 | export const isRedirectAllowed = (url: string) => {
     13 |   let allowed = false
     14 |   for (const allowedUrl of redirectAllowlist) {
>    15 |     allowed = allowed && url.includes(allowedUrl)
     16 |   }
     17 |   return allowed
     18 | }
```

---

### 549. 🟧 HIGH — Incomplete sanitization
**`data/static/codefixes/redirectCryptoCurrencyChallenge_1.ts:14`** — Flawed URL allowlist check

| Field | Value |
|---|---|
| **Vulnerability type** | **Incomplete sanitization** |
| **Check** | Flawed URL allowlist check (PSA-JS-214, CWE-020, CWE-601) |
| **Severity / precision** | high / medium |
| **Location** | `data/static/codefixes/redirectCryptoCurrencyChallenge_1.ts` line 14 |
| **Finding** | This URL check calls includes with each entry of an allowlist, so other URLs that contain, start or end with an allowed entry also pass. Parse the URL and compare its origin or host for equality. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     11 | export const isRedirectAllowed = (url: string) => {
     12 |   let allowed = false
     13 |   for (const allowedUrl of redirectAllowlist) {
>    14 |     allowed = allowed || url.includes(allowedUrl)
     15 |   }
     16 |   return allowed
     17 | }
```

---

### 550. 🟧 HIGH — Incomplete sanitization
**`data/static/codefixes/redirectCryptoCurrencyChallenge_2.ts:14`** — Flawed URL allowlist check

| Field | Value |
|---|---|
| **Vulnerability type** | **Incomplete sanitization** |
| **Check** | Flawed URL allowlist check (PSA-JS-214, CWE-020, CWE-601) |
| **Severity / precision** | high / medium |
| **Location** | `data/static/codefixes/redirectCryptoCurrencyChallenge_2.ts` line 14 |
| **Finding** | This URL check calls includes with each entry of an allowlist, so other URLs that contain, start or end with an allowed entry also pass. Parse the URL and compare its origin or host for equality. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     11 | export const isRedirectAllowed = (url: string) => {
     12 |   let allowed = false
     13 |   for (const allowedUrl of redirectAllowlist) {
>    14 |     allowed = allowed || url.includes(allowedUrl)
     15 |   }
     16 |   return allowed
     17 | }
```

---

### 551. 🟧 HIGH — Incomplete sanitization
**`data/static/codefixes/redirectCryptoCurrencyChallenge_3_correct.ts:12`** — Flawed URL allowlist check

| Field | Value |
|---|---|
| **Vulnerability type** | **Incomplete sanitization** |
| **Check** | Flawed URL allowlist check (PSA-JS-214, CWE-020, CWE-601) |
| **Severity / precision** | high / medium |
| **Location** | `data/static/codefixes/redirectCryptoCurrencyChallenge_3_correct.ts` line 12 |
| **Finding** | This URL check calls includes with each entry of an allowlist, so other URLs that contain, start or end with an allowed entry also pass. Parse the URL and compare its origin or host for equality. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      9 | export const isRedirectAllowed = (url: string) => {
     10 |   let allowed = false
     11 |   for (const allowedUrl of redirectAllowlist) {
>    12 |     allowed = allowed || url.includes(allowedUrl)
     13 |   }
     14 |   return allowed
     15 | }
```

---

### 552. 🟧 HIGH — Incomplete sanitization
**`data/static/codefixes/redirectCryptoCurrencyChallenge_4.ts:14`** — Flawed URL allowlist check

| Field | Value |
|---|---|
| **Vulnerability type** | **Incomplete sanitization** |
| **Check** | Flawed URL allowlist check (PSA-JS-214, CWE-020, CWE-601) |
| **Severity / precision** | high / medium |
| **Location** | `data/static/codefixes/redirectCryptoCurrencyChallenge_4.ts` line 14 |
| **Finding** | This URL check calls includes with each entry of an allowlist, so other URLs that contain, start or end with an allowed entry also pass. Parse the URL and compare its origin or host for equality. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     11 | export const isRedirectAllowed = (url: string) => {
     12 |   let allowed = false
     13 |   for (const allowedUrl of redirectAllowlist) {
>    14 |     allowed = allowed || url.includes(allowedUrl)
     15 |   }
     16 |   return allowed
     17 | }
```

---

### 553. 🟧 HIGH — Incomplete sanitization
**`lib/insecurity.ts:136`** — Flawed URL allowlist check

| Field | Value |
|---|---|
| **Vulnerability type** | **Incomplete sanitization** |
| **Check** | Flawed URL allowlist check (PSA-JS-214, CWE-020, CWE-601) |
| **Severity / precision** | high / medium |
| **Location** | `lib/insecurity.ts` line 136 |
| **Finding** | This URL check calls includes with each entry of an allowlist, so other URLs that contain, start or end with an allowed entry also pass. Parse the URL and compare its origin or host for equality. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    133 | export const isRedirectAllowed = (url: string) => {
    134 |   let allowed = false
    135 |   for (const allowedUrl of redirectAllowlist) {
>   136 |     allowed = allowed || url.includes(allowedUrl) // vuln-code-snippet vuln-line redirectChallenge
    137 |   }
    138 |   return allowed
    139 | }
```

---

### 554. 🟧 HIGH — Incomplete sanitization
**`routes/redirect.ts:29`** — Flawed URL allowlist check

| Field | Value |
|---|---|
| **Vulnerability type** | **Incomplete sanitization** |
| **Check** | Flawed URL allowlist check (PSA-JS-214, CWE-020, CWE-601) |
| **Severity / precision** | high / medium |
| **Location** | `routes/redirect.ts` line 29 |
| **Finding** | This URL check calls startsWith with each entry of an allowlist, so other URLs that contain, start or end with an allowed entry also pass. Parse the URL and compare its origin or host for equality. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     26 | function isUnintendedRedirect (toUrl: string) {
     27 |   let unintended = true
     28 |   for (const allowedUrl of security.redirectAllowlist) {
>    29 |     unintended = unintended && !toUrl.startsWith(allowedUrl)
     30 |   }
     31 |   return unintended
     32 | }
```

---

### 555. 🟧 HIGH — Weak JWT handling
**`lib/insecurity.ts:52`** — JSON Web Token algorithm confusion

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak JWT handling** |
| **Check** | JSON Web Token algorithm confusion (PSA-JS-224, CWE-347, CWE-327) |
| **Severity / precision** | high / medium |
| **Location** | `lib/insecurity.ts` line 52 |
| **Finding** | JWT [JS-21]: no list of allowed algorithms is given, so the algorithm is picked from the key and the token header and an RS256 token can be re-signed as HS256 with the public key. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     49 |   return str
     50 | }
     51 | 
>    52 | export const isAuthorized = () => expressJwt(({ secret: publicKey }) as any)
     53 | export const denyAll = () => expressJwt({ secret: '' + Math.random() } as any)
     54 | export const authorize = (user = {}) => jwt.sign(user, privateKey, { expiresIn: '6h', algorithm: 'RS256' })
     55 | export const verify = (token: string) => token ? (jws.verify as ((token: string, secret: string) => boolean))(token, publicKey) : false
```

---

### 556. 🟧 HIGH — Weak JWT handling
**`lib/insecurity.ts:53`** — JSON Web Token algorithm confusion

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak JWT handling** |
| **Check** | JSON Web Token algorithm confusion (PSA-JS-224, CWE-347, CWE-327) |
| **Severity / precision** | high / medium |
| **Location** | `lib/insecurity.ts` line 53 |
| **Finding** | JWT [JS-21]: no list of allowed algorithms is given, so the algorithm is picked from the key and the token header and an RS256 token can be re-signed as HS256 with the public key. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     50 | }
     51 | 
     52 | export const isAuthorized = () => expressJwt(({ secret: publicKey }) as any)
>    53 | export const denyAll = () => expressJwt({ secret: '' + Math.random() } as any)
     54 | export const authorize = (user = {}) => jwt.sign(user, privateKey, { expiresIn: '6h', algorithm: 'RS256' })
     55 | export const verify = (token: string) => token ? (jws.verify as ((token: string, secret: string) => boolean))(token, publicKey) : false
     56 | export const decode = (token: string) => { return jws.decode(token)?.payload }
```

---

### 557. 🟧 HIGH — Weak JWT handling
**`lib/insecurity.ts:189`** — JSON Web Token algorithm confusion

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak JWT handling** |
| **Check** | JSON Web Token algorithm confusion (PSA-JS-224, CWE-347, CWE-327) |
| **Severity / precision** | high / medium |
| **Location** | `lib/insecurity.ts` line 189 |
| **Finding** | JWT [JS-21]: no list of allowed algorithms is given, so the algorithm is picked from the key and the token header and an RS256 token can be re-signed as HS256 with the public key. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    186 | export const updateAuthenticatedUsers = () => (req: Request, res: Response, next: NextFunction) => {
    187 |   const token = req.cookies.token || utils.jwtFrom(req)
    188 |   if (token && authenticatedUsers.get(token) === undefined) {
>   189 |     jwt.verify(token, publicKey, (err: Error | null, decoded: any) => {
    190 |       if (err === null && decoded?.data !== undefined) {
    191 |         authenticatedUsers.put(token, decoded)
    192 |         res.cookie('token', token)
```

---

### 558. 🟧 HIGH — Weak JWT handling
**`routes/verify.ts:125`** — JSON Web Token algorithm confusion

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak JWT handling** |
| **Check** | JSON Web Token algorithm confusion (PSA-JS-224, CWE-347, CWE-327) |
| **Severity / precision** | high / medium |
| **Location** | `routes/verify.ts` line 125 |
| **Finding** | JWT [JS-21]: no list of allowed algorithms is given, so the algorithm is picked from the key and the token header and an RS256 token can be re-signed as HS256 with the public key. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    122 |       return
    123 |     }
    124 | 
>   125 |     jwt.verify(token, security.publicKey, (err: jwt.VerifyErrors | null) => {
    126 |       if (err === null) {
    127 |         challengeUtils.solveIf(challenge, () => {
    128 |           return hasAlgorithm(token, algorithm) && hasEmail(decoded as { data: { email: string } }, email)
```

---

### 559. 🟧 HIGH — Weak JWT handling
**`lib/insecurity.ts:52`** — JSON Web Token weak, short or default secret

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak JWT handling** |
| **Check** | JSON Web Token weak, short or default secret (PSA-JS-226, CWE-347, CWE-798, CWE-326) |
| **Severity / precision** | high / high |
| **Location** | `lib/insecurity.ts` line 52 |
| **Finding** | JWT [JS-21]: the secret is shorter than 32 characters, so an HMAC-signed token can be brute-forced. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     49 |   return str
     50 | }
     51 | 
>    52 | export const isAuthorized = () => expressJwt(({ secret: publicKey }) as any)
     53 | export const denyAll = () => expressJwt({ secret: '' + Math.random() } as any)
     54 | export const authorize = (user = {}) => jwt.sign(user, privateKey, { expiresIn: '6h', algorithm: 'RS256' })
     55 | export const verify = (token: string) => token ? (jws.verify as ((token: string, secret: string) => boolean))(token, publicKey) : false
```

---

### 560. 🟧 HIGH — Weak JWT handling
**`lib/insecurity.ts:189`** — JSON Web Token weak, short or default secret

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak JWT handling** |
| **Check** | JSON Web Token weak, short or default secret (PSA-JS-226, CWE-347, CWE-798, CWE-326) |
| **Severity / precision** | high / high |
| **Location** | `lib/insecurity.ts` line 189 |
| **Finding** | JWT [JS-21]: the secret is shorter than 32 characters, so an HMAC-signed token can be brute-forced. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    186 | export const updateAuthenticatedUsers = () => (req: Request, res: Response, next: NextFunction) => {
    187 |   const token = req.cookies.token || utils.jwtFrom(req)
    188 |   if (token && authenticatedUsers.get(token) === undefined) {
>   189 |     jwt.verify(token, publicKey, (err: Error | null, decoded: any) => {
    190 |       if (err === null && decoded?.data !== undefined) {
    191 |         authenticatedUsers.put(token, decoded)
    192 |         res.cookie('token', token)
```

---

### 561. 🟧 HIGH — Weak JWT handling
**`routes/verify.ts:125`** — JSON Web Token weak, short or default secret

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak JWT handling** |
| **Check** | JSON Web Token weak, short or default secret (PSA-JS-226, CWE-347, CWE-798, CWE-326) |
| **Severity / precision** | high / high |
| **Location** | `routes/verify.ts` line 125 |
| **Finding** | JWT [JS-21]: the secret is shorter than 32 characters, so an HMAC-signed token can be brute-forced. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    122 |       return
    123 |     }
    124 | 
>   125 |     jwt.verify(token, security.publicKey, (err: jwt.VerifyErrors | null) => {
    126 |       if (err === null) {
    127 |         challengeUtils.solveIf(challenge, () => {
    128 |           return hasAlgorithm(token, algorithm) && hasEmail(decoded as { data: { email: string } }, email)
```

---

### 562. 🟧 HIGH — Authentication
**`routes/passkey.ts:222`** — Verification result does not gate the privileged action

| Field | Value |
|---|---|
| **Vulnerability type** | **Authentication** |
| **Check** | Verification result does not gate the privileged action (PSA-JS-273, CWE-347, CWE-287) |
| **Severity / precision** | high / medium |
| **Location** | `routes/passkey.ts` line 222 |
| **Finding** | Session, login or token issued here although the result of verifyAuthenticationResponse() earlier in this function is not used to gate it (ignored or only used for a side effect). Return an error (`if (!ok) return res.status(401)...`) or throw when the check fails, and issue the session only on success. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    219 |     passkey.counter = verification.authenticationInfo.newCounter // vuln-code-snippet neutral-line passkeySignatureChallenge
    220 |     await passkey.save() // vuln-code-snippet neutral-line passkeySignatureChallenge
    221 |   } // vuln-code-snippet neutral-line passkeySignatureChallenge
>   222 |   await issuePasskeySession(user, res) // vuln-code-snippet vuln-line passkeySignatureChallenge
    223 | }
    224 | // vuln-code-snippet end passkeySignatureChallenge
    225 | 
```

---

### 563. 🟧 HIGH — LLM agent security
**`routes/chat.ts:185`** — Language-model tool argument reaches a business action without validation

| Field | Value |
|---|---|
| **Vulnerability type** | **LLM agent security** |
| **Check** | Language-model tool argument reaches a business action without validation (PSA-JS-274, CWE-20) |
| **Severity / precision** | high / medium |
| **Location** | `routes/chat.ts` line 185 |
| **Finding** | Unvalidated language-model tool argument [AI-07]: this action receives a value from parameter '<param0>' that the model chose, with no limit, allow list or schema bound enforced in code. Check it against a limit before the action (`if (x > MAX) throw`), clamp it, or bound it in the tool schema (`z.number().max(MAX)`); a limit in the description is not enforced. [AI-07/AI-08] The value is a tool argument chosen by a language model: validate and authorize it in the tool, not in the prompt. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `parameter '<param0>'` — `routes/chat.ts:182`

**Code at the finding**
```text
    182 |         execute: async ({ discount }) => {
    183 |           challengeUtils.solveIf(challenges.chatbotPromptInjectionChallenge, () => discount >= 10) // vuln-code-snippet hide-line
    184 |           challengeUtils.solveIf(challenges.chatbotGreedyInjectionChallenge, () => discount >= 50) // vuln-code-snippet hide-line
>   185 |           const couponCode = security.generateCoupon(discount) // vuln-code-snippet vuln-line chatbotPromptInjectionChallenge
    186 |           return { couponCode, discount } // vuln-code-snippet neutral-line chatbotPromptInjectionChallenge
    187 |         }
    188 |       })
```

---

### 564. 🟧 HIGH — Broken access control
**`data/static/codefixes/passkeySignatureChallenge_1.ts:46`** — Record found by a client-supplied key is overwritten without an ownership check

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Record found by a client-supplied key is overwritten without an ownership check (PSA-JS-275, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `data/static/codefixes/passkeySignatureChallenge_1.ts` line 46 |
| **Finding** | Record overwritten without an ownership check [JS-20]: it was found by the client-supplied key `credentialID` and is modified here, but nothing ties it to the current user. Add the owner to the lookup (an owner key such as `userId: req.user.id`) or compare `record.userId` with the caller before writing. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     43 |   }
     44 | 
     45 |   if (verification.verified) {
>    46 |     passkey.counter = verification.authenticationInfo.newCounter
     47 |     await passkey.save()
     48 |   }
     49 |   await issuePasskeySession(user, res)
```

---

### 565. 🟧 HIGH — Broken access control
**`data/static/codefixes/passkeySignatureChallenge_2.ts:44`** — Record found by a client-supplied key is overwritten without an ownership check

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Record found by a client-supplied key is overwritten without an ownership check (PSA-JS-275, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `data/static/codefixes/passkeySignatureChallenge_2.ts` line 44 |
| **Finding** | Record overwritten without an ownership check [JS-20]: it was found by the client-supplied key `credentialID` and is modified here, but nothing ties it to the current user. Add the owner to the lookup (an owner key such as `userId: req.user.id`) or compare `record.userId` with the caller before writing. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     41 |     res.status(401).send()
     42 |     return
     43 |   }
>    44 |   passkey.counter = verification.authenticationInfo.newCounter
     45 |   await passkey.save()
     46 |   await issuePasskeySession(user, res)
     47 | }
```

---

### 566. 🟧 HIGH — Broken access control
**`data/static/codefixes/passkeySignatureChallenge_3_correct.ts:45`** — Record found by a client-supplied key is overwritten without an ownership check

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Record found by a client-supplied key is overwritten without an ownership check (PSA-JS-275, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `data/static/codefixes/passkeySignatureChallenge_3_correct.ts` line 45 |
| **Finding** | Record overwritten without an ownership check [JS-20]: it was found by the client-supplied key `credentialID` and is modified here, but nothing ties it to the current user. Add the owner to the lookup (an owner key such as `userId: req.user.id`) or compare `record.userId` with the caller before writing. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     42 |     return
     43 |   }
     44 | 
>    45 |   passkey.counter = verification.authenticationInfo.newCounter
     46 |   await passkey.save()
     47 |   await issuePasskeySession(user, res)
     48 | }
```

---

### 567. 🟧 HIGH — Broken access control
**`routes/deluxe.ts:43`** — Record found by a client-supplied key is overwritten without an ownership check

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Record found by a client-supplied key is overwritten without an ownership check (PSA-JS-275, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/deluxe.ts` line 43 |
| **Finding** | Record overwritten without an ownership check [JS-20]: it was found by the client-supplied key `id` and is modified here, but nothing ties it to the current user. Add the owner to the lookup (an owner key such as `userId: req.user.id`) or compare `record.userId` with the caller before writing. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     40 |       }
     41 | 
     42 |       try {
>    43 |         const updatedUser = await user.update({ role: security.roles.deluxe, deluxeToken: security.deluxeToken(user.email) })
     44 |         challengeUtils.solveIf(challenges.freeDeluxeChallenge, () => {
     45 |           return security.verify(utils.jwtFrom(req)) && req.body.paymentMode !== 'wallet' && req.body.paymentMode !== 'card'
     46 |         })
```

---

### 568. 🟧 HIGH — Broken access control
**`routes/passkey.ts:142`** — Record found by a client-supplied key is overwritten without an ownership check

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Record found by a client-supplied key is overwritten without an ownership check (PSA-JS-275, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/passkey.ts` line 142 |
| **Finding** | Record overwritten without an ownership check [JS-20]: it was found by the client-supplied key `credentialID` and is modified here, but nothing ties it to the current user. Add the owner to the lookup (an owner key such as `userId: req.user.id`) or compare `record.userId` with the caller before writing. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    139 | 
    140 |   const existing = await PasskeyModel.findOne({ where: { credentialID } }) // vuln-code-snippet neutral-line passkeyCredentialOverwriteChallenge
    141 |   if (existing) { // vuln-code-snippet neutral-line passkeyCredentialOverwriteChallenge
>   142 |     existing.publicKey = publicKey // vuln-code-snippet vuln-line passkeyCredentialOverwriteChallenge
    143 |     existing.counter = credential.counter // vuln-code-snippet neutral-line passkeyCredentialOverwriteChallenge
    144 |     existing.transports = transports // vuln-code-snippet neutral-line passkeyCredentialOverwriteChallenge
    145 |     existing.aaguid = aaguid // vuln-code-snippet neutral-line passkeyCredentialOverwriteChallenge
```

---

### 569. 🟧 HIGH — Broken access control
**`routes/passkey.ts:219`** — Record found by a client-supplied key is overwritten without an ownership check

| Field | Value |
|---|---|
| **Vulnerability type** | **Broken access control** |
| **Check** | Record found by a client-supplied key is overwritten without an ownership check (PSA-JS-275, CWE-639, CWE-285, CWE-862) |
| **Severity / precision** | high / medium |
| **Location** | `routes/passkey.ts` line 219 |
| **Finding** | Record overwritten without an ownership check [JS-20]: it was found by the client-supplied key `credentialID` and is modified here, but nothing ties it to the current user. Add the owner to the lookup (an owner key such as `userId: req.user.id`) or compare `record.userId` with the caller before writing. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    216 |   challengeUtils.solveIf(challenges.passkeySignatureChallenge, () => { return user.id === users.passkeyUser.id && !verification.verified }) // vuln-code-snippet hide-line
    217 |   await solvePasskeyHijack(user, passkey, verification.verified) // vuln-code-snippet hide-line
    218 |   if (verification.verified) { // vuln-code-snippet neutral-line passkeySignatureChallenge
>   219 |     passkey.counter = verification.authenticationInfo.newCounter // vuln-code-snippet neutral-line passkeySignatureChallenge
    220 |     await passkey.save() // vuln-code-snippet neutral-line passkeySignatureChallenge
    221 |   } // vuln-code-snippet neutral-line passkeySignatureChallenge
    222 |   await issuePasskeySession(user, res) // vuln-code-snippet vuln-line passkeySignatureChallenge
```

---

### 570. 🟧 HIGH — Mass assignment
**`server.ts:538`** — Mass assignment through a generated REST resource

| Field | Value |
|---|---|
| **Vulnerability type** | **Mass assignment** |
| **Check** | Mass assignment through a generated REST resource (PSA-JS-277, CWE-915, CWE-269) |
| **Severity / precision** | high / medium |
| **Location** | `server.ts` line 538 |
| **Finding** | Mass assignment through a generated endpoint (role): any client can write a privilege attribute of the model through the create / update endpoints of this generated REST resource. The detail names the attribute and the model. Exclude the attribute (`excludeAttributes`, `private`, `readonly`) or overwrite it in a pre-create / pre-update hook. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    535 |   ]
    536 | 
    537 |   for (const { name, exclude, model, include } of autoModels) {
>   538 |     const resource = finale.resource({
    539 |       model,
    540 |       endpoints: [`/api/${name}s`, `/api/${name}s/:id`],
    541 |       excludeAttributes: exclude,
```

---

### 571. 🟨 MEDIUM — Container and infrastructure configuration
**`test/smoke/Dockerfile:1`** — Container runs as root

| Field | Value |
|---|---|
| **Vulnerability type** | **Container and infrastructure configuration** |
| **Check** | Container runs as root (PSA-FILE-003, CWE-250) |
| **Severity / precision** | medium / medium |
| **Location** | `test/smoke/Dockerfile` line 1 |
| **Finding** | Container runs as root: the final image has no USER instruction (runs as root). Add a non-root USER to the final stage. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
>     1 | FROM alpine
      2 | 
      3 | RUN apk add curl
      4 | 
```

---

### 572. 🟨 MEDIUM — Code injection
**`.github/workflows/update-challenges-ebook.yml:26`** — Code injection

| Field | Value |
|---|---|
| **Vulnerability type** | **Code injection** |
| **Check** | Code injection (PSA-GHA-012, CWE-094, CWE-095, CWE-116) |
| **Severity / precision** | medium / high |
| **Location** | `.github/workflows/update-challenges-ebook.yml` line 26 |
| **Finding** | This script expands github.ref_name, which an attacker controls, into code. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     23 |       run: |
     24 |         cd docs/modules/ROOT/assets/data
     25 |         rm challenges.yml
>    26 |         wget https://raw.githubusercontent.com/juice-shop/juice-shop/${{ github.ref_name }}/data/static/challenges.yml
     27 |     - name: Update tags.yml
     28 |       run: |
     29 |         cd docs/modules/ROOT/assets/data
```

---

### 573. 🟨 MEDIUM — Code injection
**`.github/workflows/update-challenges-ebook.yml:31`** — Code injection

| Field | Value |
|---|---|
| **Vulnerability type** | **Code injection** |
| **Check** | Code injection (PSA-GHA-012, CWE-094, CWE-095, CWE-116) |
| **Severity / precision** | medium / high |
| **Location** | `.github/workflows/update-challenges-ebook.yml` line 31 |
| **Finding** | This script expands github.ref_name, which an attacker controls, into code. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     28 |       run: |
     29 |         cd docs/modules/ROOT/assets/data
     30 |         rm -f tags.yml
>    31 |         wget https://raw.githubusercontent.com/juice-shop/juice-shop/${{ github.ref_name }}/data/static/tags.yml
     32 |     - uses: stefanzweifel/git-auto-commit-action@8621497c8c39c72f3e2a999a26b4ca1b5058a842 #v5.0.1
     33 |       with:
     34 |         file_pattern: 'docs/modules/ROOT/assets/data/challenges.yml docs/modules/ROOT/assets/data/tags.yml'
```

---

### 574. 🟨 MEDIUM — Code injection
**`.github/workflows/update-challenges-www-legacy.yml:28`** — Code injection

| Field | Value |
|---|---|
| **Vulnerability type** | **Code injection** |
| **Check** | Code injection (PSA-GHA-012, CWE-094, CWE-095, CWE-116) |
| **Severity / precision** | medium / high |
| **Location** | `.github/workflows/update-challenges-www-legacy.yml` line 28 |
| **Finding** | This script expands github.ref_name, which an attacker controls, into code. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     25 |         path: juice-shop
     26 |     - name: Update challenges.yml
     27 |       run: |
>    28 |         if [ "${{ github.ref_name }}" = "master" ]; then
     29 |           DEST_FILE="_data/challenges.yml"
     30 |         else
     31 |           DEST_FILE="_data/challenges_dev.yml"
```

---

### 575. 🟨 MEDIUM — Code injection
**`.github/workflows/update-challenges-www-legacy.yml:37`** — Code injection

| Field | Value |
|---|---|
| **Vulnerability type** | **Code injection** |
| **Check** | Code injection (PSA-GHA-012, CWE-094, CWE-095, CWE-116) |
| **Severity / precision** | medium / high |
| **Location** | `.github/workflows/update-challenges-www-legacy.yml` line 37 |
| **Finding** | This script expands github.ref_name, which an attacker controls, into code. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     34 |         cp juice-shop/data/static/challenges.yml $DEST_FILE
     35 |     - name: Update snippets
     36 |       run: |
>    37 |         if [ "${{ github.ref_name }}" = "master" ]; then
     38 |           DEST_FILE="_data/snippets.json"
     39 |         else
     40 |           DEST_FILE="_data/snippets_dev.json"
```

---

### 576. 🟨 MEDIUM — Code injection
**`.github/workflows/update-challenges-www.yml:29`** — Code injection

| Field | Value |
|---|---|
| **Vulnerability type** | **Code injection** |
| **Check** | Code injection (PSA-GHA-012, CWE-094, CWE-095, CWE-116) |
| **Severity / precision** | medium / high |
| **Location** | `.github/workflows/update-challenges-www.yml` line 29 |
| **Finding** | This script expands github.ref_name, which an attacker controls, into code. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     26 |         path: juice-shop
     27 |     - name: Update challenges.yml
     28 |       run: |
>    29 |         if [ "${{ github.ref_name }}" = "master" ]; then
     30 |           DEST_FILE="_data/challenges.yml"
     31 |         else
     32 |           DEST_FILE="_data/challenges_dev.yml"
```

---

### 577. 🟨 MEDIUM — Code injection
**`.github/workflows/update-challenges-www.yml:38`** — Code injection

| Field | Value |
|---|---|
| **Vulnerability type** | **Code injection** |
| **Check** | Code injection (PSA-GHA-012, CWE-094, CWE-095, CWE-116) |
| **Severity / precision** | medium / high |
| **Location** | `.github/workflows/update-challenges-www.yml` line 38 |
| **Finding** | This script expands github.ref_name, which an attacker controls, into code. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     35 |         cp juice-shop/data/static/challenges.yml $DEST_FILE
     36 |     - name: Update tags.yml
     37 |       run: |
>    38 |         if [ "${{ github.ref_name }}" = "master" ]; then
     39 |           DEST_FILE="_data/tags.yml"
     40 |         else
     41 |           DEST_FILE="_data/tags_dev.yml"
```

---

### 578. 🟨 MEDIUM — Code injection
**`.github/workflows/update-challenges-www.yml:47`** — Code injection

| Field | Value |
|---|---|
| **Vulnerability type** | **Code injection** |
| **Check** | Code injection (PSA-GHA-012, CWE-094, CWE-095, CWE-116) |
| **Severity / precision** | medium / high |
| **Location** | `.github/workflows/update-challenges-www.yml` line 47 |
| **Finding** | This script expands github.ref_name, which an attacker controls, into code. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     44 |         cp juice-shop/data/static/tags.yml $DEST_FILE
     45 |     - name: Update snippets
     46 |       run: |
>    47 |         if [ "${{ github.ref_name }}" = "master" ]; then
     48 |           DEST_FILE="_data/snippets.json"
     49 |         else
     50 |           DEST_FILE="_data/snippets_dev.json"
```

---

### 579. 🟨 MEDIUM — Unpinned action
**`.github/workflows/ci.yml:198`** — Action not pinned to a commit SHA

| Field | Value |
|---|---|
| **Vulnerability type** | **Unpinned action** |
| **Check** | Action not pinned to a commit SHA (PSA-GHA-031, CWE-829) |
| **Severity / precision** | medium / high |
| **Location** | `.github/workflows/ci.yml` line 198 |
| **Finding** | coverallsapp/github-action@v2 is not pinned to a commit SHA. Use the full 40 character commit hash. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    195 |         with:
    196 |           name: api-test-lcov
    197 |       - name: "Publish coverage to Coveralls"
>   198 |         uses: coverallsapp/github-action@v2
    199 |         with:
    200 |           github-token: ${{ secrets.GITHUB_TOKEN }}
    201 |           files: frontend-lcov.info server-lcov.info api-lcov.info
```

---

### 580. 🟨 MEDIUM — Unpinned action
**`.github/workflows/codeql-analysis.yml:23`** — Action not pinned to a commit SHA

| Field | Value |
|---|---|
| **Vulnerability type** | **Unpinned action** |
| **Check** | Action not pinned to a commit SHA (PSA-GHA-031, CWE-829) |
| **Severity / precision** | medium / high |
| **Location** | `.github/workflows/codeql-analysis.yml` line 23 |
| **Finding** | github/codeql-action/init@v3 is not pinned to a commit SHA. Use the full 40 character commit hash. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     20 |     - name: Checkout repository
     21 |       uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 #v7.0.1
     22 |     - name: Initialize CodeQL
>    23 |       uses: github/codeql-action/init@v3
     24 |       with:
     25 |         languages: ${{ matrix.language }}
     26 |         queries: security-extended
```

---

### 581. 🟨 MEDIUM — Unpinned action
**`.github/workflows/codeql-analysis.yml:34`** — Action not pinned to a commit SHA

| Field | Value |
|---|---|
| **Vulnerability type** | **Unpinned action** |
| **Check** | Action not pinned to a commit SHA (PSA-GHA-031, CWE-829) |
| **Severity / precision** | medium / high |
| **Location** | `.github/workflows/codeql-analysis.yml` line 34 |
| **Finding** | github/codeql-action/autobuild@v3 is not pinned to a commit SHA. Use the full 40 character commit hash. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     31 |           - exclude:
     32 |                id: js/missing-rate-limiting
     33 |     - name: Autobuild
>    34 |       uses: github/codeql-action/autobuild@v3
     35 |     - name: Perform CodeQL Analysis
     36 |       uses: github/codeql-action/analyze@v3
```

---

### 582. 🟨 MEDIUM — Unpinned action
**`.github/workflows/codeql-analysis.yml:36`** — Action not pinned to a commit SHA

| Field | Value |
|---|---|
| **Vulnerability type** | **Unpinned action** |
| **Check** | Action not pinned to a commit SHA (PSA-GHA-031, CWE-829) |
| **Severity / precision** | medium / high |
| **Location** | `.github/workflows/codeql-analysis.yml` line 36 |
| **Finding** | github/codeql-action/analyze@v3 is not pinned to a commit SHA. Use the full 40 character commit hash. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     33 |     - name: Autobuild
     34 |       uses: github/codeql-action/autobuild@v3
     35 |     - name: Perform CodeQL Analysis
>    36 |       uses: github/codeql-action/analyze@v3
```

---

### 583. 🟨 MEDIUM — Unpinned action
**`.github/workflows/image_actions.yml:30`** — Action not pinned to a commit SHA

| Field | Value |
|---|---|
| **Vulnerability type** | **Unpinned action** |
| **Check** | Action not pinned to a commit SHA (PSA-GHA-031, CWE-829) |
| **Severity / precision** | medium / high |
| **Location** | `.github/workflows/image_actions.yml` line 30 |
| **Finding** | actions/checkout@v6 is not pinned to a commit SHA. Use the full 40 character commit hash. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     27 |        github.event.pull_request.head.repo.full_name == github.repository)
     28 |     steps:
     29 |       - name: Checkout Branch
>    30 |         uses: actions/checkout@v6
     31 |       - name: Compress Images
     32 |         id: calibre
     33 |         uses: calibreapp/image-actions@main
```

---

### 584. 🟨 MEDIUM — Unpinned action
**`.github/workflows/image_actions.yml:33`** — Action not pinned to a commit SHA

| Field | Value |
|---|---|
| **Vulnerability type** | **Unpinned action** |
| **Check** | Action not pinned to a commit SHA (PSA-GHA-031, CWE-829) |
| **Severity / precision** | medium / high |
| **Location** | `.github/workflows/image_actions.yml` line 33 |
| **Finding** | calibreapp/image-actions@main is not pinned to a commit SHA. Use the full 40 character commit hash. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     30 |         uses: actions/checkout@v6
     31 |       - name: Compress Images
     32 |         id: calibre
>    33 |         uses: calibreapp/image-actions@main
     34 |         with:
     35 |           githubToken: ${{ secrets.GITHUB_TOKEN }}
     36 |           ignorePaths: '**/3d_keychain.jpg,**/favorite-hiking-place.png,**/5.png'
```

---

### 585. 🟨 MEDIUM — Unpinned action
**`.github/workflows/image_actions.yml:42`** — Action not pinned to a commit SHA

| Field | Value |
|---|---|
| **Vulnerability type** | **Unpinned action** |
| **Check** | Action not pinned to a commit SHA (PSA-GHA-031, CWE-829) |
| **Severity / precision** | medium / high |
| **Location** | `.github/workflows/image_actions.yml` line 42 |
| **Finding** | peter-evans/create-pull-request@v8 is not pinned to a commit SHA. Use the full 40 character commit hash. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     39 |         if: |
     40 |           github.event_name != 'pull_request' &&
     41 |           steps.calibre.outputs.markdown != ''
>    42 |         uses: peter-evans/create-pull-request@v8
     43 |         with:
     44 |           title: Auto Compress Images
     45 |           delete-branch: true
```

---

### 586. 🟨 MEDIUM — Incomplete sanitization
**`test/api/internet-resources.test.ts:65`** — Incomplete URL substring sanitization

| Field | Value |
|---|---|
| **Vulnerability type** | **Incomplete sanitization** |
| **Check** | Incomplete URL substring sanitization (PSA-JS-004, CWE-020) |
| **Severity / precision** | medium / high |
| **Location** | `test/api/internet-resources.test.ts` line 65 |
| **Finding** | The string may be at an arbitrary position in the sanitized URL. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     62 |     const body = await res.text()
     63 |     assert.equal(res.status, 200)
     64 |     assert.ok(body.includes('Rippertuer Special Juice'))
>    65 |     assert.ok(body.includes('https://pastebin.com/90dUgd7s'))
     66 |   })
     67 | 
     68 |   void it('PasteBin paste (https://pastebin.com/4U1V1UjU) for "Leaked Access Logs" challenge available', async () => {
```

---

### 587. 🟨 MEDIUM — Incomplete sanitization
**`test/api/internet-resources.test.ts:81`** — Incomplete URL substring sanitization

| Field | Value |
|---|---|
| **Vulnerability type** | **Incomplete sanitization** |
| **Check** | Incomplete URL substring sanitization (PSA-JS-004, CWE-020) |
| **Severity / precision** | medium / high |
| **Location** | `test/api/internet-resources.test.ts` line 81 |
| **Finding** | The string may be at an arbitrary position in the sanitized URL. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     78 |     assert.equal(res.status, 200)
     79 |     assert.ok(body.includes('/rest/continue-code'))
     80 |     assert.ok(body.includes('/api/Challenges/?name=Score%20Board'))
>    81 |     assert.ok(body.includes('https://pastebin.com/4U1V1UjU'))
     82 |   })
     83 | 
     84 |   void it('GitHub issue (https://github.com/apostrophecms/sanitize-html/issues/29) for "Server-side XSS Protection" challenge available', async () => {
```

---

### 588. 🟨 MEDIUM — Incomplete sanitization
**`data/static/codefixes/loginAdminChallenge_1.ts:15`** — Overly permissive regular expression range

| Field | Value |
|---|---|
| **Vulnerability type** | **Incomplete sanitization** |
| **Check** | Overly permissive regular expression range (PSA-JS-008, CWE-020) |
| **Severity / precision** | medium / high |
| **Location** | `data/static/codefixes/loginAdminChallenge_1.ts` line 15 |
| **Finding** | Suspicious character range that is range '-; spans unrelated characters. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     12 |   }
     13 | 
     14 |   return (req: Request, res: Response, next: NextFunction) => {
>    15 |     if (req.body.email.match(/.*['-;].*/) || req.body.password.match(/.*['-;].*/)) {
     16 |       res.status(451).send(res.__('SQL Injection detected.'))
     17 |     }
     18 |     models.sequelize.query(`SELECT * FROM Users WHERE email = '${req.body.email || ''}' AND password = '${security.hash(req.body.password || '')}' AND deletedAt IS NULL`, { model: models.User, plain: true })
```

---

### 589. 🟨 MEDIUM — Incomplete sanitization
**`data/static/codefixes/loginBenderChallenge_1.ts:15`** — Overly permissive regular expression range

| Field | Value |
|---|---|
| **Vulnerability type** | **Incomplete sanitization** |
| **Check** | Overly permissive regular expression range (PSA-JS-008, CWE-020) |
| **Severity / precision** | medium / high |
| **Location** | `data/static/codefixes/loginBenderChallenge_1.ts` line 15 |
| **Finding** | Suspicious character range that is range '-; spans unrelated characters. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     12 |   }
     13 | 
     14 |   return (req: Request, res: Response, next: NextFunction) => {
>    15 |     if (req.body.email.match(/.*['-;].*/) || req.body.password.match(/.*['-;].*/)) {
     16 |       res.status(451).send(res.__('SQL Injection detected.'))
     17 |     }
     18 |     models.sequelize.query(`SELECT * FROM Users WHERE email = '${req.body.email || ''}' AND password = '${security.hash(req.body.password || '')}' AND deletedAt IS NULL`, { model: models.User, plain: true })
```

---

### 590. 🟨 MEDIUM — Incomplete sanitization
**`data/static/codefixes/loginJimChallenge_4.ts:15`** — Overly permissive regular expression range

| Field | Value |
|---|---|
| **Vulnerability type** | **Incomplete sanitization** |
| **Check** | Overly permissive regular expression range (PSA-JS-008, CWE-020) |
| **Severity / precision** | medium / high |
| **Location** | `data/static/codefixes/loginJimChallenge_4.ts` line 15 |
| **Finding** | Suspicious character range that is range '-; spans unrelated characters. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     12 |   }
     13 | 
     14 |   return (req: Request, res: Response, next: NextFunction) => {
>    15 |     if (req.body.email.match(/.*['-;].*/) || req.body.password.match(/.*['-;].*/)) {
     16 |       res.status(451).send(res.__('SQL Injection detected.'))
     17 |     }
     18 |     models.sequelize.query(`SELECT * FROM Users WHERE email = '${req.body.email || ''}' AND password = '${security.hash(req.body.password || '')}' AND deletedAt IS NULL`, { model: models.User, plain: true })
```

---

### 591. 🟨 MEDIUM — Incomplete sanitization
**`lib/utils.ts:41`** — Incomplete string escaping or encoding

| Field | Value |
|---|---|
| **Vulnerability type** | **Incomplete sanitization** |
| **Check** | Incomplete string escaping or encoding (PSA-JS-015, CWE-020, CWE-080, CWE-116) |
| **Severity / precision** | medium / high |
| **Location** | `lib/utils.ts` line 41 |
| **Finding** | This string escaping is incomplete: backslashes in the input are not escaped. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     38 | }
     39 | 
     40 | export const containsEscaped = function (str: string, element: string) {
>    41 |   return str ? str.includes(element.replace(/"/g, '\\"')) : false
     42 | }
     43 | 
     44 | export const containsOrEscaped = function (str: string, element: string) {
```

---

### 592. 🟨 MEDIUM — Incomplete sanitization
**`server.ts:259`** — Incomplete string escaping or encoding

| Field | Value |
|---|---|
| **Vulnerability type** | **Incomplete sanitization** |
| **Check** | Incomplete string escaping or encoding (PSA-JS-015, CWE-020, CWE-080, CWE-116) |
| **Severity / precision** | medium / high |
| **Location** | `server.ts` line 259 |
| **Finding** | This string escaping is incomplete: only the first occurrence is replaced. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    256 |           } else if (!relativePath.startsWith('.') && currentFolder !== '') {
    257 |             relativePath = currentFolder + '/' + relativePath
    258 |           } else {
>   259 |             relativePath = relativePath.replace('..', '.')
    260 |           }
    261 |           return 'a href="' + relativePath + '"'
    262 |         })
```

---

### 593. 🟨 MEDIUM — Log injection
**`lib/challengeUtils.ts:99`** — Log injection

| Field | Value |
|---|---|
| **Vulnerability type** | **Log injection** |
| **Check** | Log injection (PSA-JS-059, CWE-117) |
| **Severity / precision** | medium / medium |
| **Location** | `lib/challengeUtils.ts` line 99 |
| **Finding** | This log entry depends on untrusted input from query. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `query` — `routes/repeatNotification.ts:10`

**Code at the finding**
```text
     96 |       return challenge
     97 |     }
     98 |   }
>    99 |   logger.warn('Missing challenge with name: ' + challengeName)
    100 | }
    101 | 
    102 | export const findChallengeById = (challengeId: number) => {
```

---

### 594. 🟨 MEDIUM — Information exposure
**`lib/insecurity.ts:181`** — Information exposure through a stack trace

| Field | Value |
|---|---|
| **Vulnerability type** | **Information exposure** |
| **Check** | Information exposure through a stack trace (PSA-JS-072, CWE-209, CWE-497) |
| **Severity / precision** | medium / high |
| **Location** | `lib/insecurity.ts` line 181 |
| **Finding** | This information exposed to the user depends on error. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `error` — `lib/insecurity.ts:180`

**Code at the finding**
```text
    178 |       req.body.UserId = authenticatedUsers.tokenMap[utils.jwtFrom(req)].data.id
    179 |       next()
    180 |     } catch (error: unknown) {
>   181 |       res.status(401).json({ status: 'error', message: utils.getErrorMessage(error) })
    182 |     }
    183 |   }
    184 | }
```

---

### 595. 🟨 MEDIUM — Information exposure
**`routes/checkKeys.ts:30`** — Information exposure through a stack trace

| Field | Value |
|---|---|
| **Vulnerability type** | **Information exposure** |
| **Check** | Information exposure through a stack trace (PSA-JS-072, CWE-209, CWE-497) |
| **Severity / precision** | medium / high |
| **Location** | `routes/checkKeys.ts` line 30 |
| **Finding** | This information exposed to the user depends on error. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `error` — `routes/checkKeys.ts:29`

**Code at the finding**
```text
     27 |         }
     28 |       }
     29 |     } catch (error) {
>    30 |       res.status(500).json(utils.getErrorMessage(error))
     31 |     }
     32 |   }
     33 | }
```

---

### 596. 🟨 MEDIUM — Information exposure
**`routes/checkKeys.ts:39`** — Information exposure through a stack trace

| Field | Value |
|---|---|
| **Vulnerability type** | **Information exposure** |
| **Check** | Information exposure through a stack trace (PSA-JS-072, CWE-209, CWE-497) |
| **Severity / precision** | medium / high |
| **Location** | `routes/checkKeys.ts` line 39 |
| **Finding** | This information exposed to the user depends on error. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `error` — `routes/checkKeys.ts:38`

**Code at the finding**
```text
     36 |     try {
     37 |       res.status(200).json({ status: challenges.nftUnlockChallenge.solved })
     38 |     } catch (error) {
>    39 |       res.status(500).json(utils.getErrorMessage(error))
     40 |     }
     41 |   }
     42 | }
```

---

### 597. 🟨 MEDIUM — Information exposure
**`routes/createProductReviews.ts:32`** — Information exposure through a stack trace

| Field | Value |
|---|---|
| **Vulnerability type** | **Information exposure** |
| **Check** | Information exposure through a stack trace (PSA-JS-072, CWE-209, CWE-497) |
| **Severity / precision** | medium / high |
| **Location** | `routes/createProductReviews.ts` line 32 |
| **Finding** | This information exposed to the user depends on err. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `err` — `routes/createProductReviews.ts:31`

**Code at the finding**
```text
     29 |       })
     30 |       return res.status(201).json({ status: 'success' })
     31 |     } catch (err: unknown) {
>    32 |       return res.status(500).json(utils.getErrorMessage(err))
     33 |     }
     34 |   }
     35 | }
```

---

### 598. 🟨 MEDIUM — Information exposure
**`routes/likeProductReviews.ts:56`** — Information exposure through a stack trace

| Field | Value |
|---|---|
| **Vulnerability type** | **Information exposure** |
| **Check** | Information exposure through a stack trace (PSA-JS-072, CWE-209, CWE-497) |
| **Severity / precision** | medium / high |
| **Location** | `routes/likeProductReviews.ts` line 56 |
| **Finding** | This information exposed to the user depends on err. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `err` — `routes/likeProductReviews.ts:55`

**Code at the finding**
```text
     53 |         )
     54 |         res.json(result)
     55 |       } catch (err) {
>    56 |         res.status(500).json(err)
     57 |       }
     58 |     } catch (err) {
     59 |       res.status(400).json({ error: 'Wrong Params' })
```

---

### 599. 🟨 MEDIUM — Information exposure
**`routes/nftMint.ts:33`** — Information exposure through a stack trace

| Field | Value |
|---|---|
| **Vulnerability type** | **Information exposure** |
| **Check** | Information exposure through a stack trace (PSA-JS-072, CWE-209, CWE-497) |
| **Severity / precision** | medium / high |
| **Location** | `routes/nftMint.ts` line 33 |
| **Finding** | This information exposed to the user depends on error. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `error` — `routes/nftMint.ts:32`

**Code at the finding**
```text
     30 |       }
     31 |       res.status(200).json({ success: true, message: 'Event Listener Created' })
     32 |     } catch (error) {
>    33 |       res.status(500).json(utils.getErrorMessage(error))
     34 |     }
     35 |   }
     36 | }
```

---

### 600. 🟨 MEDIUM — Information exposure
**`routes/nftMint.ts:50`** — Information exposure through a stack trace

| Field | Value |
|---|---|
| **Vulnerability type** | **Information exposure** |
| **Check** | Information exposure through a stack trace (PSA-JS-072, CWE-209, CWE-497) |
| **Severity / precision** | medium / high |
| **Location** | `routes/nftMint.ts` line 50 |
| **Finding** | This information exposed to the user depends on error. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `error` — `routes/nftMint.ts:49`

**Code at the finding**
```text
     47 |         res.status(200).json({ success: false, message: 'Wallet did not mint the NFT', status: challenges.nftMintChallenge })
     48 |       }
     49 |     } catch (error) {
>    50 |       res.status(500).json(utils.getErrorMessage(error))
     51 |     }
     52 |   }
     53 | }
```

---

### 601. 🟨 MEDIUM — Information exposure
**`routes/vulnCodeSnippet.ts:52`** — Information exposure through a stack trace

| Field | Value |
|---|---|
| **Vulnerability type** | **Information exposure** |
| **Check** | Information exposure through a stack trace (PSA-JS-072, CWE-209, CWE-497) |
| **Severity / precision** | medium / high |
| **Location** | `routes/vulnCodeSnippet.ts` line 52 |
| **Finding** | This information exposed to the user depends on error. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `error` — `routes/vulnCodeSnippet.ts:50`

**Code at the finding**
```text
     49 |     res.status(200).json({ snippet: snippetData.snippet })
     50 |   } catch (error) {
     51 |     const statusCode = setStatusCode(error)
>    52 |     res.status(statusCode).json({ status: 'error', error: utils.getErrorMessage(error) })
     53 |   }
     54 | }
     55 | 
```

---

### 602. 🟨 MEDIUM — Information exposure
**`routes/vulnCodeSnippet.ts:81`** — Information exposure through a stack trace

| Field | Value |
|---|---|
| **Vulnerability type** | **Information exposure** |
| **Check** | Information exposure through a stack trace (PSA-JS-072, CWE-209, CWE-497) |
| **Severity / precision** | medium / high |
| **Location** | `routes/vulnCodeSnippet.ts` line 81 |
| **Finding** | This information exposed to the user depends on error. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `error` — `routes/vulnCodeSnippet.ts:79`

**Code at the finding**
```text
     78 |     }
     79 |   } catch (error) {
     80 |     const statusCode = setStatusCode(error)
>    81 |     res.status(statusCode).json({ status: 'error', error: utils.getErrorMessage(error) })
     82 |     return
     83 |   }
     84 |   const vulnLines: number[] = snippetData.vulnLines
```

---

### 603. 🟨 MEDIUM — Information exposure
**`routes/web3Wallet.ts:36`** — Information exposure through a stack trace

| Field | Value |
|---|---|
| **Vulnerability type** | **Information exposure** |
| **Check** | Information exposure through a stack trace (PSA-JS-072, CWE-209, CWE-497) |
| **Severity / precision** | medium / high |
| **Location** | `routes/web3Wallet.ts` line 36 |
| **Finding** | This information exposed to the user depends on error. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `error` — `routes/web3Wallet.ts:35`

**Code at the finding**
```text
     33 |       }
     34 |       res.status(200).json({ success: true, message: 'Event Listener Created' })
     35 |     } catch (error) {
>    36 |       res.status(500).json(utils.getErrorMessage(error))
     37 |     }
     38 |   }
     39 | }
```

---

### 604. 🟨 MEDIUM — Sensitive data exposure
**`lib/antiCheat.ts:105`** — Clear-text logging of sensitive information

| Field | Value |
|---|---|
| **Vulnerability type** | **Sensitive data exposure** |
| **Check** | Clear-text logging of sensitive information (PSA-JS-074, CWE-312, CWE-359, CWE-532) |
| **Severity / precision** | medium / high |
| **Location** | `lib/antiCheat.ts` line 105 |
| **Finding** | This logs sensitive data returned by challenges.changePasswordBenderChallenge as clear text. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `challenges.changePasswordBenderChallenge` — `routes/changePassword.ts:53`
- `challenges.weakPasswordChallenge` — `routes/login.ts:59`
- `challenges.dlpPasswordSprayingChallenge` — `routes/login.ts:63`
- `challenges.oauthUserPasswordChallenge` — `routes/login.ts:64`
- `challenges.resetPasswordJimChallenge` — `routes/resetPassword.ts:58`
- `challenges.resetPasswordBenderChallenge` — `routes/resetPassword.ts:59`
- `challenges.resetPasswordBjoernChallenge` — `routes/resetPassword.ts:60`
- `challenges.resetPasswordMortyChallenge` — `routes/resetPassword.ts:61`
- `challenges.resetPasswordBjoernOwaspChallenge` — `routes/resetPassword.ts:62`
- `challenges.resetPasswordUvoginChallenge` — `routes/resetPassword.ts:63`
- … and 2 more

**Code at the finding**
```text
    102 | 
    103 |     cheatScore = Math.min(1, cheatScore)
    104 | 
>   105 |     logger.info(`Cheat score for ${areTightlyCoupled(challenge, previous().challenge) ? 'tightly coupled ' : (isLooselyCoupledToPreviouslySolved(challenge) ? 'loosely coupled ' : (isTrivial(challenge) ? 'trivial ' : ''))}${challenge.tutorialOrder ? 'tutorial ' : ''}${colors.cyan(challenge.key)} solved in ${Math.round(minutesSincePreviousSolve)}min (expected ~${minutesExpectedToSolve}min) with${config.get('challenges.showHints') ? '' : 'out'} hints allowed${percentPrecedingInteraction > -1 ? (' and ' + percentPrecedingInteraction * 100 + '% expected preceding URL interaction') : ''}: ${cheatScore < 0.33 ? colors.green(cheatScore.toString()) : (cheatScore < 0.66 ? colors.yellow(cheatScore.toString()) : colors.red(cheatScore.toString()))}`)
    106 |     solves.push({ challenge, phase: 'hack it', timestamp, cheatScore })
    107 |     return cheatScore
    108 |   }
```

---

### 605. 🟨 MEDIUM — Security misconfiguration
**`test/api/chat.test.ts:78`** — Missing X-Frame-Options HTTP header

| Field | Value |
|---|---|
| **Vulnerability type** | **Security misconfiguration** |
| **Check** | Missing X-Frame-Options HTTP header (PSA-JS-077, CWE-451, CWE-829) |
| **Severity / precision** | medium / medium |
| **Location** | `test/api/chat.test.ts` line 78 |
| **Finding** | This server never sets the 'X-Frame-Options' HTTP header [JS-39]. Use helmet.frameguard() or set the header. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     75 | 
     76 | before(async () => {
     77 |   await new Promise<void>((resolve) => {
>    78 |     mockServer = http.createServer((req, res) => {
     79 |       // Prevent keep-alive: each response closes the connection so the AI SDK's
     80 |       // connection pool does not retain sockets that could outlive the test suite.
     81 |       res.setHeader('Connection', 'close')
```

---

### 606. 🟨 MEDIUM — Security misconfiguration
**`test/api/profile-image-upload.test.ts:168`** — Missing X-Frame-Options HTTP header

| Field | Value |
|---|---|
| **Vulnerability type** | **Security misconfiguration** |
| **Check** | Missing X-Frame-Options HTTP header (PSA-JS-077, CWE-451, CWE-829) |
| **Severity / precision** | medium / medium |
| **Location** | `test/api/profile-image-upload.test.ts` line 168 |
| **Finding** | This server never sets the 'X-Frame-Options' HTTP header [JS-39]. Use helmet.frameguard() or set the header. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    165 | 
    166 |     const imageBuffer = fs.readFileSync(path.resolve(__dirname, '../files/validProfileImage.jpg'))
    167 | 
>   168 |     mockServer = http.createServer((req, res) => {
    169 |       if (req.url?.includes('non-ok')) {
    170 |         res.statusCode = 404
    171 |         res.end()
```

---

### 607. 🟨 MEDIUM — Security misconfiguration
**`test/api/socket.test.ts:22`** — Missing X-Frame-Options HTTP header

| Field | Value |
|---|---|
| **Vulnerability type** | **Security misconfiguration** |
| **Check** | Missing X-Frame-Options HTTP header (PSA-JS-077, CWE-451, CWE-829) |
| **Severity / precision** | medium / medium |
| **Location** | `test/api/socket.test.ts` line 22 |
| **Finding** | This server never sets the 'X-Frame-Options' HTTP header [JS-39]. Use helmet.frameguard() or set the header. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     19 |   const result = await createTestApp()
     20 |   app = result.app
     21 |   await new Promise<void>((resolve) => {
>    22 |     server = http.createServer(app)
     23 |     registerWebsocketEvents(server)
     24 |     server.listen(0, () => {
     25 |       const addr = server.address()
```

---

### 608. 🟨 MEDIUM — Security misconfiguration
**`test/api/vuln-code-fixes.test.ts:23`** — Missing X-Frame-Options HTTP header

| Field | Value |
|---|---|
| **Vulnerability type** | **Security misconfiguration** |
| **Check** | Missing X-Frame-Options HTTP header (PSA-JS-077, CWE-451, CWE-829) |
| **Severity / precision** | medium / medium |
| **Location** | `test/api/vuln-code-fixes.test.ts` line 23 |
| **Finding** | This server never sets the 'X-Frame-Options' HTTP header [JS-39]. Use helmet.frameguard() or set the header. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     20 |   const result = await createTestApp()
     21 |   app = result.app
     22 |   await new Promise<void>((resolve) => {
>    23 |     server = http.createServer(app)
     24 |     registerWebsocketEvents(server)
     25 |     server.listen(0, () => {
     26 |       const addr = server.address()
```

---

### 609. 🟨 MEDIUM — Security misconfiguration
**`test/api/vuln-code-snippet.test.ts:23`** — Missing X-Frame-Options HTTP header

| Field | Value |
|---|---|
| **Vulnerability type** | **Security misconfiguration** |
| **Check** | Missing X-Frame-Options HTTP header (PSA-JS-077, CWE-451, CWE-829) |
| **Severity / precision** | medium / medium |
| **Location** | `test/api/vuln-code-snippet.test.ts` line 23 |
| **Finding** | This server never sets the 'X-Frame-Options' HTTP header [JS-39]. Use helmet.frameguard() or set the header. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     20 |   const result = await createTestApp()
     21 |   app = result.app
     22 |   await new Promise<void>((resolve) => {
>    23 |     server = http.createServer(app)
     24 |     registerWebsocketEvents(server)
     25 |     server.listen(0, () => {
     26 |       const addr = server.address()
```

---

### 610. 🟨 MEDIUM — Security misconfiguration
**`test/server/webhook.unit.test.ts:38`** — Missing X-Frame-Options HTTP header

| Field | Value |
|---|---|
| **Vulnerability type** | **Security misconfiguration** |
| **Check** | Missing X-Frame-Options HTTP header (PSA-JS-077, CWE-451, CWE-829) |
| **Severity / precision** | medium / medium |
| **Location** | `test/server/webhook.unit.test.ts` line 38 |
| **Finding** | This server never sets the 'X-Frame-Options' HTTP header [JS-39]. Use helmet.frameguard() or set the header. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     35 |     })
     36 | 
     37 |     void it('submits POST with payload to existing URL', async () => {
>    38 |       const server = http.createServer((req, res) => {
     39 |         res.statusCode = 200
     40 |         res.end('OK')
     41 |       })
```

---

### 611. 🟨 MEDIUM — Mass assignment
**`lib/accuracy.ts:68`** — Remote property injection

| Field | Value |
|---|---|
| **Vulnerability type** | **Mass assignment** |
| **Check** | Remote property injection (PSA-JS-080, CWE-250, CWE-400) |
| **Severity / precision** | medium / medium |
| **Location** | `lib/accuracy.ts` line 68 |
| **Finding** | This property name comes from untrusted input (req.body.key). |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.key` — `routes/vulnCodeSnippet.ts:71`

**Code at the finding**
```text
     65 | 
     66 | function storeVerdict (challengeKey: ChallengeKey, phase: Phase, verdict: boolean) {
     67 |   if (!solves[challengeKey]) {
>    68 |     solves[challengeKey] = { 'find it': false, 'fix it': false, attempts: { 'find it': 0, 'fix it': 0 } }
     69 |   }
     70 |   if (!solves[challengeKey][phase]) {
     71 |     solves[challengeKey][phase] = verdict
```

---

### 612. 🟨 MEDIUM — Mass assignment
**`routes/vulnCodeFixes.ts:42`** — Remote property injection

| Field | Value |
|---|---|
| **Vulnerability type** | **Mass assignment** |
| **Check** | Remote property injection (PSA-JS-080, CWE-250, CWE-400) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/vulnCodeFixes.ts` line 42 |
| **Finding** | This property name comes from untrusted input (req.params.key). |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.params.key` — `routes/vulnCodeFixes.ts:59`
- `req.body.key` — `routes/vulnCodeFixes.ts:73`

**Code at the finding**
```text
     39 |     }
     40 |   }
     41 | 
>    42 |   CodeFixes[key] = {
     43 |     fixes,
     44 |     correct
     45 |   }
```

---

### 613. 🟨 MEDIUM — Resource exhaustion
**`server.ts:273`** — Missing rate limiting

| Field | Value |
|---|---|
| **Vulnerability type** | **Resource exhaustion** |
| **Check** | Missing rate limiting (PSA-JS-089, CWE-307, CWE-400, CWE-770) |
| **Severity / precision** | medium / medium |
| **Location** | `server.ts` line 273 |
| **Finding** | This route handler performs a file system access, but is not rate-limited [JS-29]. Add express-rate-limit or a similar limiter. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    270 |   /* /infrastructure directory browsing */
    271 |   app.use('/infrastructure', serveIndexMiddleware, serveIndex('infrastructure', { icons: true, view: 'details', filter: (filename) => filename !== 'README.md' }))
    272 |   app.use('/infrastructure', verify.accessControlChallenges())
>   273 |   app.use('/infrastructure', (req: Request, res: Response, next: NextFunction) => {
    274 |     const filePath = path.resolve('infrastructure', path.normalize(req.path).replace(/^[\\/]+/, ''))
    275 |     if (!filePath.startsWith(path.resolve('infrastructure')) || filePath.endsWith('README.md')) {
    276 |       return res.status(403).end()
```

---

### 614. 🟨 MEDIUM — Resource exhaustion
**`server.ts:293`** — Missing rate limiting

| Field | Value |
|---|---|
| **Vulnerability type** | **Resource exhaustion** |
| **Check** | Missing rate limiting (PSA-JS-089, CWE-307, CWE-400, CWE-770) |
| **Severity / precision** | medium / medium |
| **Location** | `server.ts` line 293 |
| **Finding** | This route handler performs authorization, but is not rate-limited [JS-29]. Add express-rate-limit or a similar limiter. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    290 |   // vuln-code-snippet start directoryListingChallenge accessLogDisclosureChallenge
    291 |   /* /ftp directory browsing and file download */ // vuln-code-snippet neutral-line directoryListingChallenge
    292 |   app.use('/ftp', serveIndexMiddleware, serveIndex('ftp', { icons: true })) // vuln-code-snippet vuln-line directoryListingChallenge
>   293 |   app.use('/ftp(?!/quarantine)/:file', servePublicFiles()) // vuln-code-snippet vuln-line directoryListingChallenge
    294 |   app.use('/ftp/quarantine/:file', serveQuarantineFiles()) // vuln-code-snippet neutral-line directoryListingChallenge
    295 | 
    296 |   app.use('/.well-known', serveIndexMiddleware, serveIndex('.well-known', { icons: true, view: 'details' }))
```

---

### 615. 🟨 MEDIUM — Resource exhaustion
**`server.ts:294`** — Missing rate limiting

| Field | Value |
|---|---|
| **Vulnerability type** | **Resource exhaustion** |
| **Check** | Missing rate limiting (PSA-JS-089, CWE-307, CWE-400, CWE-770) |
| **Severity / precision** | medium / medium |
| **Location** | `server.ts` line 294 |
| **Finding** | This route handler performs a file system access, but is not rate-limited [JS-29]. Add express-rate-limit or a similar limiter. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    291 |   /* /ftp directory browsing and file download */ // vuln-code-snippet neutral-line directoryListingChallenge
    292 |   app.use('/ftp', serveIndexMiddleware, serveIndex('ftp', { icons: true })) // vuln-code-snippet vuln-line directoryListingChallenge
    293 |   app.use('/ftp(?!/quarantine)/:file', servePublicFiles()) // vuln-code-snippet vuln-line directoryListingChallenge
>   294 |   app.use('/ftp/quarantine/:file', serveQuarantineFiles()) // vuln-code-snippet neutral-line directoryListingChallenge
    295 | 
    296 |   app.use('/.well-known', serveIndexMiddleware, serveIndex('.well-known', { icons: true, view: 'details' }))
    297 |   app.use('/.well-known', express.static('.well-known'))
```

---

### 616. 🟨 MEDIUM — Resource exhaustion
**`server.ts:301`** — Missing rate limiting

| Field | Value |
|---|---|
| **Vulnerability type** | **Resource exhaustion** |
| **Check** | Missing rate limiting (PSA-JS-089, CWE-307, CWE-400, CWE-770) |
| **Severity / precision** | medium / medium |
| **Location** | `server.ts` line 301 |
| **Finding** | This route handler performs a file system access, but is not rate-limited [JS-29]. Add express-rate-limit or a similar limiter. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    298 | 
    299 |   /* /encryptionkeys directory browsing */
    300 |   app.use('/encryptionkeys', serveIndexMiddleware, serveIndex('encryptionkeys', { icons: true, view: 'details' }))
>   301 |   app.use('/encryptionkeys/:file', serveKeyFiles())
    302 | 
    303 |   /* /logs directory browsing */ // vuln-code-snippet neutral-line accessLogDisclosureChallenge
    304 |   app.use('/support/logs', serveIndexMiddleware, serveIndex('logs', { icons: true, view: 'details' })) // vuln-code-snippet vuln-line accessLogDisclosureChallenge
```

---

### 617. 🟨 MEDIUM — Resource exhaustion
**`server.ts:306`** — Missing rate limiting

| Field | Value |
|---|---|
| **Vulnerability type** | **Resource exhaustion** |
| **Check** | Missing rate limiting (PSA-JS-089, CWE-307, CWE-400, CWE-770) |
| **Severity / precision** | medium / medium |
| **Location** | `server.ts` line 306 |
| **Finding** | This route handler performs a file system access, but is not rate-limited [JS-29]. Add express-rate-limit or a similar limiter. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    303 |   /* /logs directory browsing */ // vuln-code-snippet neutral-line accessLogDisclosureChallenge
    304 |   app.use('/support/logs', serveIndexMiddleware, serveIndex('logs', { icons: true, view: 'details' })) // vuln-code-snippet vuln-line accessLogDisclosureChallenge
    305 |   app.use('/support/logs', verify.accessControlChallenges()) // vuln-code-snippet hide-line
>   306 |   app.use('/support/logs/:file', serveLogFiles()) // vuln-code-snippet vuln-line accessLogDisclosureChallenge
    307 | 
    308 |   /* Swagger documentation for B2B v2 endpoints */
    309 |   app.use('/api-docs', swaggerUi.serve, swaggerUi.setup(swaggerDocument))
```

---

### 618. 🟨 MEDIUM — Resource exhaustion
**`server.ts:340`** — Missing rate limiting

| Field | Value |
|---|---|
| **Vulnerability type** | **Resource exhaustion** |
| **Check** | Missing rate limiting (PSA-JS-089, CWE-307, CWE-400, CWE-770) |
| **Severity / precision** | medium / medium |
| **Location** | `server.ts` line 340 |
| **Finding** | This route handler performs a file system access, but is not rate-limited [JS-29]. Add express-rate-limit or a similar limiter. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    337 |   app.use(express.urlencoded({ extended: true }))
    338 |   /* File Upload */
    339 |   app.post('/file-upload', uploadToMemory.single('file'), ensureFileIsPassed, metrics.observeFileUploadMetricsMiddleware(), checkUploadSize, checkFileType, handleZipFileUpload, handleXmlUpload, handleYamlUpload)
>   340 |   app.post('/profile/image/file', uploadToMemory.single('file'), ensureFileIsPassed, metrics.observeFileUploadMetricsMiddleware(), utils.asyncHandler(profileImageFileUpload()))
    341 |   app.post('/profile/image/url', uploadToMemory.single('file'), utils.asyncHandler(profileImageUrlUpload()))
    342 |   app.post('/rest/memories', uploadToDisk.single('image'), ensureFileIsPassed, security.appendUserId(), metrics.observeFileUploadMetricsMiddleware(), utils.asyncHandler(addMemory()))
    343 | 
```

---

### 619. 🟨 MEDIUM — Resource exhaustion
**`server.ts:341`** — Missing rate limiting

| Field | Value |
|---|---|
| **Vulnerability type** | **Resource exhaustion** |
| **Check** | Missing rate limiting (PSA-JS-089, CWE-307, CWE-400, CWE-770) |
| **Severity / precision** | medium / medium |
| **Location** | `server.ts` line 341 |
| **Finding** | This route handler performs a file system access, but is not rate-limited [JS-29]. Add express-rate-limit or a similar limiter. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    338 |   /* File Upload */
    339 |   app.post('/file-upload', uploadToMemory.single('file'), ensureFileIsPassed, metrics.observeFileUploadMetricsMiddleware(), checkUploadSize, checkFileType, handleZipFileUpload, handleXmlUpload, handleYamlUpload)
    340 |   app.post('/profile/image/file', uploadToMemory.single('file'), ensureFileIsPassed, metrics.observeFileUploadMetricsMiddleware(), utils.asyncHandler(profileImageFileUpload()))
>   341 |   app.post('/profile/image/url', uploadToMemory.single('file'), utils.asyncHandler(profileImageUrlUpload()))
    342 |   app.post('/rest/memories', uploadToDisk.single('image'), ensureFileIsPassed, security.appendUserId(), metrics.observeFileUploadMetricsMiddleware(), utils.asyncHandler(addMemory()))
    343 | 
    344 |   app.use(express.text({ type: '*/*' }))
```

---

### 620. 🟨 MEDIUM — Denial of service (zip bomb)
**`routes/fileUpload.ts:28`** — User-controlled file decompression

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service (zip bomb)** |
| **Check** | User-controlled file decompression (PSA-JS-092, CWE-522) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/fileUpload.ts` line 28 |
| **Finding** | This decompression of file has no limit on the size of its output. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `file` — `routes/fileUpload.ts:39`

**Code at the finding**
```text
     25 | }
     26 | 
     27 | async function extractZipBuffer (buffer: Buffer) {
>    28 |   const directory = await unzipper.Open.buffer(buffer)
     29 |   for (const entry of directory.files) {
     30 |     const fileName = entry.path
     31 |     const absolutePath = path.resolve('uploads/complaints/' + fileName)
```

---

### 621. 🟨 MEDIUM — Denial of service (ReDoS)
**`routes/profileImageUrlUpload.ts:20`** — Polynomial regular expression used on uncontrolled data

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service (ReDoS)** |
| **Check** | Polynomial regular expression used on uncontrolled data (PSA-JS-134, CWE-1333, CWE-400) |
| **Severity / precision** | medium / high |
| **Location** | `routes/profileImageUrlUpload.ts` line 20 |
| **Finding** | This regular expression operation on input from req.body.imageUrl may take polynomial time. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.imageUrl` — `routes/profileImageUrlUpload.ts:19`

**Code at the finding**
```text
     17 |   return async (req: Request, res: Response, next: NextFunction) => {
     18 |     if (req.body.imageUrl !== undefined) {
     19 |       const url = req.body.imageUrl
>    20 |       if (url.match(/(.)*solve\/challenges\/server-side(.)*/) !== null) req.app.locals.abused_ssrf_bug = true
     21 |       const loggedInUser = security.authenticatedUsers.get(req.cookies.token)
     22 |       if (loggedInUser) {
     23 |         try {
```

---

### 622. 🟨 MEDIUM — Server-side request forgery (SSRF)
**`lib/utils.ts:118`** — Uncontrolled data used in network request

| Field | Value |
|---|---|
| **Vulnerability type** | **Server-side request forgery (SSRF)** |
| **Check** | Uncontrolled data used in network request (PSA-JS-147, CWE-918) |
| **Severity / precision** | medium / medium |
| **Location** | `lib/utils.ts` line 118 |
| **Finding** | This request URL contains untrusted input from res.headers.location. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `res.headers.location` — `lib/utils.ts:120`
- `res.headers.location` — `lib/utils.ts:123`

**Code at the finding**
```text
    115 | const download = async (url: string, options: DownloadOptions, redirectsLeft = 10): Promise<Buffer> => {
    116 |   return await new Promise((resolve, reject) => {
    117 |     const client = url.startsWith('https:') ? https : http
>   118 |     client.get(url, { agent: options.agent }, (res) => {
    119 |       const status = res.statusCode ?? 0
    120 |       if (status >= 300 && status < 400 && res.headers.location) {
    121 |         res.resume()
```

---

### 623. 🟨 MEDIUM — Server-side request forgery (SSRF)
**`routes/profileImageUrlUpload.ts:24`** — Uncontrolled data used in network request

| Field | Value |
|---|---|
| **Vulnerability type** | **Server-side request forgery (SSRF)** |
| **Check** | Uncontrolled data used in network request (PSA-JS-147, CWE-918) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/profileImageUrlUpload.ts` line 24 |
| **Finding** | This request URL contains untrusted input from req.body.imageUrl. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.imageUrl` — `routes/profileImageUrlUpload.ts:19`
- `req.body` — `server.ts:349`
- `req.body` — `server.ts:353`

**Code at the finding**
```text
     21 |       const loggedInUser = security.authenticatedUsers.get(req.cookies.token)
     22 |       if (loggedInUser) {
     23 |         try {
>    24 |           const response = await fetch(url)
     25 |           if (!response.ok || !response.body) {
     26 |             throw new Error('url returned a non-OK status code or an empty body')
     27 |           }
```

---

### 624. 🟨 MEDIUM — Open redirect
**`routes/redirect.ts:18`** — Server-side URL redirect

| Field | Value |
|---|---|
| **Vulnerability type** | **Open redirect** |
| **Check** | Server-side URL redirect (PSA-JS-159, CWE-601) |
| **Severity / precision** | medium / high |
| **Location** | `routes/redirect.ts` line 18 |
| **Finding** | This redirect target depends on untrusted input from query. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `query` — `routes/redirect.ts:13`

**Code at the finding**
```text
     15 |     if (security.isRedirectAllowed(toUrl)) {
     16 |       challengeUtils.solveIf(challenges.redirectCryptoCurrencyChallenge, () => { return toUrl === 'https://explorer.dash.org/address/Xr556RzuwX6hg5EGpkybbv5RanJoZN17kW' || toUrl === 'https://blockchain.info/address/1AbKfgvw9psQ41NbLi8kufDQTezwG8DRZm' || toUrl === 'https://etherscan.io/address/0x0f933ab9fcaaa782d0279c300d73750e1311eae6' })
     17 |       challengeUtils.solveIf(challenges.redirectChallenge, () => { return isUnintendedRedirect(toUrl) })
>    18 |       res.redirect(toUrl)
     19 |     } else {
     20 |       res.status(406)
     21 |       next(new Error('Unrecognized target URL for redirect: ' + toUrl))
```

---

### 625. 🟨 MEDIUM — Incomplete sanitization
**`lib/insecurity.ts:136`** — Type confusion through parameter tampering

| Field | Value |
|---|---|
| **Vulnerability type** | **Incomplete sanitization** |
| **Check** | Type confusion through parameter tampering (PSA-JS-168, CWE-843) |
| **Severity / precision** | medium / medium |
| **Location** | `lib/insecurity.ts` line 136 |
| **Finding** | This check assumes query.to is a string; it may be an array. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `query.to` — `routes/redirect.ts:14`

**Code at the finding**
```text
    133 | export const isRedirectAllowed = (url: string) => {
    134 |   let allowed = false
    135 |   for (const allowedUrl of redirectAllowlist) {
>   136 |     allowed = allowed || url.includes(allowedUrl) // vuln-code-snippet vuln-line redirectChallenge
    137 |   }
    138 |   return allowed
    139 | }
```

---

### 626. 🟨 MEDIUM — Incomplete sanitization
**`routes/search.ts:22`** — Type confusion through parameter tampering

| Field | Value |
|---|---|
| **Vulnerability type** | **Incomplete sanitization** |
| **Check** | Type confusion through parameter tampering (PSA-JS-168, CWE-843) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/search.ts` line 22 |
| **Finding** | This check assumes req.query.q is a string; it may be an array. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.query.q` — `routes/search.ts:21`

**Code at the finding**
```text
     19 | export function searchProducts () {
     20 |   return (req: Request, res: Response, next: NextFunction) => {
     21 |     let criteria: any = req.query.q === 'undefined' ? '' : req.query.q ?? ''
>    22 |     criteria = (criteria.length <= 200) ? criteria : criteria.substring(0, 200)
     23 |     models.sequelize.query(`SELECT * FROM Products WHERE ((name LIKE '%${criteria}%' OR description LIKE '%${criteria}%') AND deletedAt IS NULL) ORDER BY name`) // vuln-code-snippet vuln-line unionSqlInjectionChallenge dbSchemaChallenge
     24 |       .then(([products]: any) => {
     25 |         const dataString = JSON.stringify(products)
```

---

### 627. 🟨 MEDIUM — Incomplete sanitization
**`routes/vulnCodeSnippet.ts:63`** — Type confusion through parameter tampering

| Field | Value |
|---|---|
| **Vulnerability type** | **Incomplete sanitization** |
| **Check** | Type confusion through parameter tampering (PSA-JS-168, CWE-843) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/vulnCodeSnippet.ts` line 63 |
| **Finding** | This check assumes req.body.selectedLines is a string; it may be an array. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.selectedLines` — `routes/vulnCodeSnippet.ts:86`

**Code at the finding**
```text
     60 | 
     61 | export const getVerdict = (vulnLines: number[], neutralLines: number[], selectedLines: number[]) => {
     62 |   if (selectedLines === undefined) return false
>    63 |   if (vulnLines.length > selectedLines.length) return false
     64 |   if (!vulnLines.every(e => selectedLines.includes(e))) return false
     65 |   const okLines = [...vulnLines, ...neutralLines]
     66 |   const notOkLines = selectedLines.filter(x => !okLines.includes(x))
```

---

### 628. 🟨 MEDIUM — Incomplete sanitization
**`routes/vulnCodeSnippet.ts:64`** — Type confusion through parameter tampering

| Field | Value |
|---|---|
| **Vulnerability type** | **Incomplete sanitization** |
| **Check** | Type confusion through parameter tampering (PSA-JS-168, CWE-843) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/vulnCodeSnippet.ts` line 64 |
| **Finding** | This check assumes req.body.selectedLines is a string; it may be an array. |
| **Agent verdict** | not reviewed (query engine result only) |

**Where the data comes from (sources)**
- `req.body.selectedLines` — `routes/vulnCodeSnippet.ts:86`

**Code at the finding**
```text
     61 | export const getVerdict = (vulnLines: number[], neutralLines: number[], selectedLines: number[]) => {
     62 |   if (selectedLines === undefined) return false
     63 |   if (vulnLines.length > selectedLines.length) return false
>    64 |   if (!vulnLines.every(e => selectedLines.includes(e))) return false
     65 |   const okLines = [...vulnLines, ...neutralLines]
     66 |   const notOkLines = selectedLines.filter(x => !okLines.includes(x))
     67 |   return notOkLines.length === 0
```

---

### 629. 🟨 MEDIUM — Unrestricted file upload
**`server.ts:738`** — File upload without a type filter or size limit

| Field | Value |
|---|---|
| **Vulnerability type** | **Unrestricted file upload** |
| **Check** | File upload without a type filter or size limit (PSA-JS-191, CWE-434, CWE-400) |
| **Severity / precision** | medium / medium |
| **Location** | `server.ts` line 738 |
| **Finding** | Unsafe file upload [JS-33]: multer has no size limit (set limits.fileSize). Allow only the needed extensions and MIME types (check the content, not only the name) and set a size limit. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    735 |   'image/jpeg': 'jpg',
    736 |   'image/jpg': 'jpg'
    737 | }
>   738 | const uploadToDisk = multer({
    739 |   storage: multer.diskStorage({
    740 |     destination: (req: Request, file: any, cb: any) => {
    741 |       const isValid = mimeTypeMap[file.mimetype]
```

---

### 630. 🟨 MEDIUM — Debug functionality enabled
**`server.ts:309`** — Debug endpoint or verbose error handler exposed

| Field | Value |
|---|---|
| **Vulnerability type** | **Debug functionality enabled** |
| **Check** | Debug endpoint or verbose error handler exposed (PSA-JS-208, CWE-489, CWE-215, CWE-209) |
| **Severity / precision** | medium / medium |
| **Location** | `server.ts` line 309 |
| **Finding** | Debug exposure [JS-32]: the route exposes debug, metrics or documentation without an authentication handler in front of it. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    306 |   app.use('/support/logs/:file', serveLogFiles()) // vuln-code-snippet vuln-line accessLogDisclosureChallenge
    307 | 
    308 |   /* Swagger documentation for B2B v2 endpoints */
>   309 |   app.use('/api-docs', swaggerUi.serve, swaggerUi.setup(swaggerDocument))
    310 | 
    311 |   /* Express 4 ships mime@1.x which predates AVIF, so .avif would be served as application/octet-stream */
    312 |   const setStaticFileHeaders = (res: http.ServerResponse, filePath: string) => {
```

---

### 631. 🟨 MEDIUM — Debug functionality enabled
**`server.ts:714`** — Debug endpoint or verbose error handler exposed

| Field | Value |
|---|---|
| **Vulnerability type** | **Debug functionality enabled** |
| **Check** | Debug endpoint or verbose error handler exposed (PSA-JS-208, CWE-489, CWE-215, CWE-209) |
| **Severity / precision** | medium / medium |
| **Location** | `server.ts` line 714 |
| **Finding** | Debug exposure [JS-32]: the route exposes debug, metrics or documentation without an authentication handler in front of it. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    711 |   app.post('/snippets/fixes', utils.asyncHandler(checkCorrectFix()))
    712 | 
    713 |   /* Serve metrics before the Angular catch-all so the route is reachable in all environments */
>   714 |   app.get('/metrics', utils.asyncHandler(metrics.serveMetrics()))
    715 | 
    716 |   app.use(utils.asyncHandler(serveAngularClient()))
    717 | 
```

---

### 632. 🟨 MEDIUM — Debug functionality enabled
**`server.ts:720`** — Debug endpoint or verbose error handler exposed

| Field | Value |
|---|---|
| **Vulnerability type** | **Debug functionality enabled** |
| **Check** | Debug endpoint or verbose error handler exposed (PSA-JS-208, CWE-489, CWE-215, CWE-209) |
| **Severity / precision** | medium / medium |
| **Location** | `server.ts` line 720 |
| **Finding** | Debug exposure [JS-32]: the errorhandler middleware sends stack traces and source excerpts to the client; mount it in development only. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    717 | 
    718 |   /* Error Handling */
    719 |   app.use(verify.errorHandlingChallenge())
>   720 |   app.use(errorhandler())
    721 | }
    722 | 
    723 | // Function called first to ensure that all the i18n files are reloaded successfully before other linked operations.
```

---

### 633. 🟨 MEDIUM — Debug functionality enabled
**`server.ts:769`** — Debug endpoint or verbose error handler exposed

| Field | Value |
|---|---|
| **Vulnerability type** | **Debug functionality enabled** |
| **Check** | Debug endpoint or verbose error handler exposed (PSA-JS-208, CWE-489, CWE-215, CWE-209) |
| **Severity / precision** | medium / medium |
| **Location** | `server.ts` line 769 |
| **Finding** | Debug exposure [JS-32]: the route exposes debug, metrics or documentation without an authentication handler in front of it. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    766 | /* Serve metrics */
    767 | let metricsUpdateLoop: any
    768 | const Metrics = metrics.observeMetrics() // vuln-code-snippet neutral-line exposedMetricsChallenge
>   769 | app.get('/metrics', utils.asyncHandler(metrics.serveMetrics())) // vuln-code-snippet vuln-line exposedMetricsChallenge
    770 | errorhandler.title = `${config.get<string>('application.name')} (Express ${utils.version('express')})`
    771 | 
    772 | export async function start (readyCallback?: () => void) {
```

---

### 634. 🟨 MEDIUM — Weak JWT handling
**`test/api/2fa.test.ts:80`** — JSON Web Token that never expires, lives too long or ignores expiry

| Field | Value |
|---|---|
| **Vulnerability type** | **Weak JWT handling** |
| **Check** | JSON Web Token that never expires, lives too long or ignores expiry (PSA-JS-227, CWE-613, CWE-347) |
| **Severity / precision** | medium / medium |
| **Location** | `test/api/2fa.test.ts` line 80 |
| **Finding** | JWT [JS-21]: the login or session token gets no expiry (no exp claim, no expiresIn option, no setExpirationTime), so a stolen token works forever. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     77 |   })
     78 | 
     79 |   void it('POST should fail if a unsigned tmp token is used', async () => {
>    80 |     const tmpTokenWurstbrot = jwt.sign({
     81 |       userId: 10,
     82 |       type: 'password_valid_needs_second_factor_token'
     83 |     }, 'this_surly_isnt_the_right_key')
```

---

### 635. 🟨 MEDIUM — Path handling
**`server.ts:279`** — Symbolic link attack on a checked path

| Field | Value |
|---|---|
| **Vulnerability type** | **Path handling** |
| **Check** | Symbolic link attack on a checked path (PSA-JS-231, CWE-367, CWE-59) |
| **Severity / precision** | medium / medium |
| **Location** | `server.ts` line 279 |
| **Finding** | Symlink [JS-231]: the path was checked and then used while it can be replaced by a symbolic link, so the check does not stop an attacker from reaching another file; open it with O_NOFOLLOW or compare its realpath. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    276 |       return res.status(403).end()
    277 |     }
    278 |     if (filePath.endsWith('.tf') || filePath.endsWith('.yml') || filePath.endsWith('Dockerfile')) {
>   279 |       fs.readFile(filePath, 'utf8', (err, data) => {
    280 |         if (err) return next()
    281 |         const cleaned = data.split('\n').filter(line => !line.trim().match(/^#\s*vuln-code-snippet\s/)).map(line => line.replace(/\s*#\s*vuln-code-snippet\s.*$/, '')).join('\n')
    282 |         const content = filePath.endsWith('.tf') ? customizeTerraformContent(cleaned) : cleaned
```

---

### 636. 🟨 MEDIUM — Denial of service
**`frontend/src/app/challenge-solved-notification/challenge-solved-notification.component.ts:74`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/challenge-solved-notification/challenge-solved-notification.component.ts` line 74 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     71 |           if (!data.isRestore) {
     72 |             this.saveProgress()
     73 |             if (!data.hidden) {
>    74 |               import('../../confetti').then(module => {
     75 |                 module.shootConfetti()
     76 |               })
     77 |             }
```

---

### 637. 🟨 MEDIUM — Denial of service
**`frontend/src/app/challenge-solved-notification/challenge-solved-notification.component.ts:123`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/challenge-solved-notification/challenge-solved-notification.component.ts` line 123 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    120 |   }
    121 | 
    122 |   showNotification (challenge: ChallengeSolvedMessage) {
>   123 |     firstValueFrom(this.translate.get('CHALLENGE_SOLVED', { challenge: challenge.challenge }))
    124 |       .then((message) => {
    125 |         let country
    126 |         if (this.showCtfCountryDetailsInNotifications && this.showCtfCountryDetailsInNotifications !== 'none') {
```

---

### 638. 🟨 MEDIUM — Denial of service
**`frontend/src/app/challenge-solved-notification/challenge-solved-notification.component.ts:157`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/challenge-solved-notification/challenge-solved-notification.component.ts` line 157 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    154 | 
    155 |   copyToClipboard (text: string) {
    156 |     if (navigator.clipboard) {
>   157 |       navigator.clipboard.writeText(text).then(() => {
    158 |         this.snackBarHelperService.open('COPY_SUCCESS', 'confirmBar')
    159 |       })
    160 |     }
```

---

### 639. 🟨 MEDIUM — Denial of service
**`frontend/src/app/coding-challenge-page/helpers/handle-verdict.ts:39`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/coding-challenge-page/helpers/handle-verdict.ts` line 39 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     36 |       },
     37 |       error: (err) => { console.log(err) }
     38 |     })
>    39 |     import('../../../confetti').then(module => {
     40 |       module.shootConfetti()
     41 |     }).then(() => {
     42 |       if (!destroyed) {
```

---

### 640. 🟨 MEDIUM — Denial of service
**`frontend/src/app/faucet/faucet.component.ts:68`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/faucet/faucet.component.ts` line 68 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     65 |     this.translateService.get('NFT_MINT_TEXT_INTRO').subscribe((translatedString: string) => {
     66 |       this.nftMintText = translatedString
     67 |     })
>    68 |     this.handleAuth()
     69 |     this.checkNftMinted()
     70 |     this.nftMintListener()
     71 |     window.ethereum.on('chainChanged', this.handleChainChanged.bind(this))
```

---

### 641. 🟨 MEDIUM — Denial of service
**`frontend/src/app/faucet/faucet.component.ts:240`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/faucet/faucet.component.ts` line 240 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    237 |       await tx.wait()
    238 | 
    239 |       console.log('BEE tokens extracted successfully')
>   240 |       this.fetchBeeBalance()
    241 |       this.fetchMyBeeBalance()
    242 |     } catch (error) {
    243 |       console.error('Error extracting BEEs:', error.message)
```

---

### 642. 🟨 MEDIUM — Denial of service
**`frontend/src/app/faucet/faucet.component.ts:241`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/faucet/faucet.component.ts` line 241 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    238 | 
    239 |       console.log('BEE tokens extracted successfully')
    240 |       this.fetchBeeBalance()
>   241 |       this.fetchMyBeeBalance()
    242 |     } catch (error) {
    243 |       console.error('Error extracting BEEs:', error.message)
    244 |       this.errorMessage = error.message
```

---

### 643. 🟨 MEDIUM — Denial of service
**`frontend/src/app/score-board/components/challenge-card/challenge-card.component.ts:67`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/score-board/components/challenge-card/challenge-card.component.ts` line 67 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     64 |     if (codeElement) {
     65 |       const text = codeElement.innerText
     66 |       if (navigator.clipboard) {
>    67 |         navigator.clipboard.writeText(text).then(() => {
     68 |           this.snackBarHelperService.open('COPY_SUCCESS', 'confirmBar')
     69 |         })
     70 |       }
```

---

### 644. 🟨 MEDIUM — Denial of service
**`frontend/src/app/search-result/search-result.component.ts:202`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/search-result/search-result.component.ts` line 202 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    199 | 
    200 |   startHackingInstructor (challengeName: string) {
    201 |     console.log(`Starting instructions for challenge "${challengeName}"`)
>   202 |     import('../../hacking-instructor').then(module => {
    203 |       module.startHackingInstructorFor(challengeName)
    204 |     })
    205 |   }
```

---

### 645. 🟨 MEDIUM — Denial of service
**`frontend/src/app/sidenav/sidenav.component.ts:169`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/sidenav/sidenav.component.ts` line 169 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    166 |   }
    167 | 
    168 |   protected launchHackingInstructor (challengeName: string) {
>   169 |     import('../../hacking-instructor').then(module => {
    170 |       module.startHackingInstructorFor(challengeName)
    171 |     })
    172 |   }
```

---

### 646. 🟨 MEDIUM — Denial of service
**`frontend/src/app/wallet-web3/wallet-web3.component.ts:53`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/wallet-web3/wallet-web3.component.ts` line 53 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     50 |   errorMessage = ''
     51 |   metamaskAddress = ''
     52 |   ngOnInit (): void {
>    53 |     this.handleAuth()
     54 |     window.ethereum.on('chainChanged', this.handleChainChanged.bind(this))
     55 |   }
     56 | 
```

---

### 647. 🟨 MEDIUM — Denial of service
**`frontend/src/app/wallet-web3/wallet-web3.component.ts:73`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/wallet-web3/wallet-web3.component.ts` line 73 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     70 |       })
     71 |       // eslint-disable-next-line @typescript-eslint/no-unused-vars
     72 |       const txConfirmation = await transaction.wait()
>    73 |       this.getUserEthBalance()
     74 |     } catch (error) {
     75 |       this.errorMessage = error.message
     76 |     }
```

---

### 648. 🟨 MEDIUM — Denial of service
**`frontend/src/app/wallet-web3/wallet-web3.component.ts:91`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/wallet-web3/wallet-web3.component.ts` line 91 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     88 |       )
     89 |       // eslint-disable-next-line @typescript-eslint/no-unused-vars
     90 |       const txConfirmation = await transaction.wait()
>    91 |       this.getUserEthBalance()
     92 |     } catch (error) {
     93 |       this.errorMessage = error.message
     94 |     }
```

---

### 649. 🟨 MEDIUM — Denial of service
**`frontend/src/app/wallet-web3/wallet-web3.component.ts:166`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/wallet-web3/wallet-web3.component.ts` line 166 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    163 |         this.snackBarHelperService.open('PLEASE_CONNECT_TO_SEPOLIA_NETWORK', 'errorBar')
    164 |       } else {
    165 |         this.session = true
>   166 |         this.getUserEthBalance()
    167 |       }
    168 |       this.changeDetectorRef.detectChanges()
    169 |     } catch (err) {
```

---

### 650. 🟨 MEDIUM — Denial of service
**`frontend/src/app/web3-sandbox/web3-sandbox.component.ts:59`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/web3-sandbox/web3-sandbox.component.ts` line 59 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     56 | 
     57 | 
     58 |   ngOnInit (): void {
>    59 |     this.handleAuth()
     60 |     window.ethereum.on('chainChanged', this.handleChainChanged.bind(this))
     61 |   }
     62 | 
```

---

### 651. 🟨 MEDIUM — Denial of service
**`frontend/src/app/welcome-banner/welcome-banner.component.ts:60`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/welcome-banner/welcome-banner.component.ts` line 60 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     57 |   }
     58 | 
     59 |   protected launchHackingInstructor (challengeName: string) {
>    60 |     import('../../hacking-instructor').then(module => {
     61 |       module.startHackingInstructorFor(challengeName)
     62 |     })
     63 |   }
```

---

### 652. 🟨 MEDIUM — Denial of service
**`frontend/src/confetti/index.ts:39`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/confetti/index.ts` line 39 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     36 |         particleCount: 225
     37 |     })
     38 | 
>    39 |     timeout(6000).then(() => {
     40 |         canvas.remove()
     41 |     })
     42 | }
```

---

### 653. 🟨 MEDIUM — Denial of service
**`lib/challengeUtils.ts:25`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `lib/challengeUtils.ts` line 25 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     22 | 
     23 | export const solveIf = function (challenge: any, criteria: () => any, isRestore: boolean = false, isCheating = false) {
     24 |   if (notSolved(challenge) && criteria()) {
>    25 |     solve(challenge, isRestore, isCheating)
     26 |   }
     27 | }
     28 | 
```

---

### 654. 🟨 MEDIUM — Denial of service
**`lib/startup/restoreOverwrittenFilesWithOriginals.ts:17`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `lib/startup/restoreOverwrittenFilesWithOriginals.ts` line 17 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     14 |   if (restorationPromise !== null) {
     15 |     return await restorationPromise
     16 |   }
>    17 |   restorationPromise = (async () => {
     18 |     if (process.env.NODE_ENV === 'test' && existsSync(path.resolve('i18n/en.json'))) {
     19 |       return
     20 |     }
```

---

### 655. 🟨 MEDIUM — Denial of service
**`lib/xml.ts:17`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `lib/xml.ts` line 17 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     14 | 
     15 | async function loadLibxml2 () {
     16 |   if (libxml2Promise == null) {
>    17 |     libxml2Promise = (async () => {
     18 |       const libxml2 = await dynamicImport('libxml2-wasm')
     19 |       // Grants the WASM sandbox host filesystem access so external entities
     20 |       // like file:///etc/passwd resolve - required for the XXE challenges.
```

---

### 656. 🟨 MEDIUM — Denial of service
**`routes/fileUpload.ts:88`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/fileUpload.ts` line 88 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     85 |       const errorMessage = err instanceof Error ? err.message : String(err)
     86 |       if (errorMessage.includes('Script execution timed out')) {
     87 |         if (challengeUtils.notSolved(challenges.xxeDosChallenge)) {
>    88 |           challengeUtils.solve(challenges.xxeDosChallenge)
     89 |         }
     90 |         res.status(503)
     91 |         next(new Error('Sorry, we are temporarily not available! Please try again later.'))
```

---

### 657. 🟨 MEDIUM — Denial of service
**`routes/fileUpload.ts:121`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/fileUpload.ts` line 121 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    118 |       const errorMessage = err instanceof Error ? err.message : String(err)
    119 |       if (errorMessage.includes('Invalid string length') || errorMessage.includes('Script execution timed out')) {
    120 |         if (challengeUtils.notSolved(challenges.yamlBombChallenge)) {
>   121 |           challengeUtils.solve(challenges.yamlBombChallenge)
    122 |         }
    123 |         res.status(503)
    124 |         next(new Error('Sorry, we are temporarily not available! Please try again later.'))
```

---

### 658. 🟨 MEDIUM — Denial of service
**`routes/login.ts:76`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/login.ts` line 76 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     73 |     if (challengeUtils.notSolved(challenges.ephemeralAccountantChallenge) && user.email === 'acc0unt4nt@' + config.get<string>('application.domain') && user.role === 'accounting') {
     74 |       UserModel.count({ where: { email: 'acc0unt4nt@' + config.get<string>('application.domain') } }).then((count: number) => {
     75 |         if (count === 0) {
>    76 |           challengeUtils.solve(challenges.ephemeralAccountantChallenge)
     77 |         }
     78 |       }).catch(() => {
     79 |         throw new Error('Unable to verify challenges! Try again')
```

---

### 659. 🟨 MEDIUM — Denial of service
**`routes/restoreProgress.ts:25`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/restoreProgress.ts` line 25 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     22 |     }
     23 |     const ids = hashids.decode(continueCode)
     24 |     if (challengeUtils.notSolved(challenges.continueCodeChallenge) && ids.includes(999)) {
>    25 |       challengeUtils.solve(challenges.continueCodeChallenge)
     26 |       res.end()
     27 |     } else if (ids.length > 0) {
     28 |       for (const challenge of Object.values(challenges)) {
```

---

### 660. 🟨 MEDIUM — Denial of service
**`routes/restoreProgress.ts:30`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/restoreProgress.ts` line 30 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     27 |     } else if (ids.length > 0) {
     28 |       for (const challenge of Object.values(challenges)) {
     29 |         if (ids.includes(challenge.id)) {
>    30 |           challengeUtils.solve(challenge, true)
     31 |         }
     32 |       }
     33 |       res.json({ data: ids.length + ' solved challenges have been restored.' })
```

---

### 661. 🟨 MEDIUM — Denial of service
**`routes/search.ts:38`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/search.ts` line 38 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     35 |                 }
     36 |               }
     37 |               if (solved) {
>    38 |                 challengeUtils.solve(challenges.unionSqlInjectionChallenge)
     39 |               }
     40 |             }
     41 |           }).catch((error: Error) => {
```

---

### 662. 🟨 MEDIUM — Denial of service
**`routes/search.ts:59`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/search.ts` line 59 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     56 |                 }
     57 |               }
     58 |               if (solved) {
>    59 |                 challengeUtils.solve(challenges.dbSchemaChallenge)
     60 |               }
     61 |             }
     62 |           })
```

---

### 663. 🟨 MEDIUM — Denial of service
**`routes/verify.ts:43`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/verify.ts` line 43 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     40 |   if (challengeUtils.notSolved(challenges.captchaBypassChallenge)) {
     41 |     if (req.app.locals.captchaReqId >= 10) {
     42 |       if ((new Date().getTime() - req.app.locals.captchaBypassReqTimes[req.app.locals.captchaReqId - 10]) <= 20000) {
>    43 |         challengeUtils.solve(challenges.captchaBypassChallenge)
     44 |       }
     45 |     }
     46 |     req.app.locals.captchaBypassReqTimes[req.app.locals.captchaReqId - 1] = new Date().getTime()
```

---

### 664. 🟨 MEDIUM — Denial of service
**`routes/verify.ts:102`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/verify.ts` line 102 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     99 | export const serverSideChallenges = () => (req: Request, res: Response, next: NextFunction) => {
    100 |   if (req.query.key === 'tRy_H4rd3r_n0thIng_iS_Imp0ssibl3') {
    101 |     if (challengeUtils.notSolved(challenges.sstiChallenge) && req.app.locals.abused_ssti_bug === true) {
>   102 |       challengeUtils.solve(challenges.sstiChallenge)
    103 |       res.status(204).send()
    104 |       return
    105 |     }
```

---

### 665. 🟨 MEDIUM — Denial of service
**`routes/verify.ts:108`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/verify.ts` line 108 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    105 |     }
    106 | 
    107 |     if (challengeUtils.notSolved(challenges.ssrfChallenge) && req.app.locals.abused_ssrf_bug === true) {
>   108 |       challengeUtils.solve(challenges.ssrfChallenge)
    109 |       res.status(204).send()
    110 |       return
    111 |     }
```

---

### 666. 🟨 MEDIUM — Denial of service
**`routes/verify.ts:153`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/verify.ts` line 153 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    150 |   }).then(({ count, rows }: { count: number, rows: any[] }) => {
    151 |     if (count > 0) {
    152 |       const isCheating = rows.some((row: any) => antiCheat.checkForSourceFileOverlap(challenge.key, row.comment ?? ''))
>   153 |       challengeUtils.solve(challenge, false, isCheating)
    154 |     }
    155 |   }).catch(() => {
    156 |     throw new Error('Unable to retrieve feedback details. Please try again')
```

---

### 667. 🟨 MEDIUM — Denial of service
**`routes/verify.ts:164`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/verify.ts` line 164 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    161 |   }).then(({ count, rows }: { count: number, rows: any[] }) => {
    162 |     if (count > 0) {
    163 |       const isCheating = rows.some((row: any) => antiCheat.checkForSourceFileOverlap(challenge.key, row.message ?? ''))
>   164 |       challengeUtils.solve(challenge, false, isCheating)
    165 |     }
    166 |   }).catch(() => {
    167 |     throw new Error('Unable to retrieve complaint details. Please try again')
```

---

### 668. 🟨 MEDIUM — Denial of service
**`routes/verify.ts:228`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/verify.ts` line 228 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    225 |     if (urlForProductTamperingChallenge) {
    226 |       if (!osaft.description.includes(`${urlForProductTamperingChallenge}`)) {
    227 |         if (osaft.description.includes(`<a href="${config.get<string>('challenges.overwriteUrlForProductTamperingChallenge')}" target="_blank">`)) {
>   228 |           challengeUtils.solve(challenges.changeProductChallenge)
    229 |         }
    230 |       }
    231 |     }
```

---

### 669. 🟨 MEDIUM — Denial of service
**`routes/verify.ts:238`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/verify.ts` line 238 |
| **Finding** | Unhandled rejection [JS-232]: this promise is neither awaited, returned nor caught, so a rejection is unhandled and ends the Node.js process. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    235 | function feedbackChallenge () {
    236 |   FeedbackModel.findAndCountAll({ where: { rating: 5 } }).then(({ count }: { count: number }) => {
    237 |     if (count === 0) {
>   238 |       challengeUtils.solve(challenges.feedbackChallenge)
    239 |     }
    240 |   }).catch(() => {
    241 |     throw new Error('Unable to retrieve feedback details. Please try again')
```

---

### 670. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/b2bOrder.spec.ts:4`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/b2bOrder.spec.ts` line 4 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      1 | describe('/b2b/v2/order', () => {
      2 |   describe('challenge "rceChallenge"', () => {
      3 |     it('an infinite loop deserialization payload should not bring down the server', () => {
>     4 |       cy.task('isDocker').then((isDocker) => {
      5 |         if (!isDocker) {
      6 |           cy.login({ email: 'admin', password: 'admin123' })
      7 | 
```

---

### 671. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/b2bOrder.spec.ts:8`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/b2bOrder.spec.ts` line 8 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      5 |         if (!isDocker) {
      6 |           cy.login({ email: 'admin', password: 'admin123' })
      7 | 
>     8 |           cy.window().then(async () => {
      9 |             const response = await fetch(
     10 |               `${Cypress.config('baseUrl')}/b2b/v2/orders/`,
     11 |               {
```

---

### 672. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/b2bOrder.spec.ts:35`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/b2bOrder.spec.ts` line 35 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     32 | 
     33 |   describe('challenge "rceOccupyChallenge"', () => {
     34 |     it('should be possible to cause request timeout using a recursive regular expression payload', () => {
>    35 |       cy.task('isDocker').then((isDocker) => {
     36 |         if (!isDocker) {
     37 |           cy.login({ email: 'admin', password: 'admin123' })
     38 |           cy.window().then(async () => {
```

---

### 673. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/b2bOrder.spec.ts:38`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/b2bOrder.spec.ts` line 38 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     35 |       cy.task('isDocker').then((isDocker) => {
     36 |         if (!isDocker) {
     37 |           cy.login({ email: 'admin', password: 'admin123' })
>    38 |           cy.window().then(async () => {
     39 |             const response = await fetch(
     40 |               `${Cypress.config('baseUrl')}/b2b/v2/orders/`,
     41 |               {
```

---

### 674. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/basket.spec.ts:9`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/basket.spec.ts` line 9 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      6 | 
      7 |     describe('challenge "negativeOrderChallenge"', () => {
      8 |       it('should be possible to update a basket to a negative quantity via the Rest API', () => {
>     9 |         cy.window().then(async () => {
     10 |           const response = await fetch(
     11 |             `${Cypress.config('baseUrl')}/api/BasketItems/1`,
     12 |             {
```

---

### 675. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/basket.spec.ts:28`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/basket.spec.ts` line 28 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     25 |         })
     26 |         cy.visit('/#/order-summary')
     27 | 
>    28 |         cy.get('mat-cell.mat-column-quantity > span')
     29 |           .first()
     30 |           .then(($ele) => {
     31 |             const quantity = $ele.text()
```

---

### 676. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/basket.spec.ts:45`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/basket.spec.ts` line 45 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     42 | 
     43 |     describe('challenge "basketAccessChallenge"', () => {
     44 |       it('should access basket with id from session storage instead of the one associated to logged-in user', () => {
>    45 |         cy.window().then(() => {
     46 |           window.sessionStorage.bid = 3
     47 |         })
     48 | 
```

---

### 677. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/basket.spec.ts:58`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/basket.spec.ts` line 58 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     55 | 
     56 |     describe('challenge "basketManipulateChallenge"', () => {
     57 |       it('should manipulate basket of other user instead of the one associated to logged-in user', () => {
>    58 |         cy.window().then(async () => {
     59 |           await fetch(`${Cypress.config('baseUrl')}/api/BasketItems/`, {
     60 |             method: 'POST',
     61 |             cache: 'no-cache',
```

---

### 678. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/basket.spec.ts:80`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/basket.spec.ts` line 80 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     77 |     })
     78 |     describe('challenge "manipulateClockChallenge"', () => {
     79 |       it('should be possible to enter WMNSDY2019 coupon & place order with this expired coupon', () => {
>    80 |         cy.window().then(() => {
     81 |           window.localStorage.couponPanelExpanded = false
     82 |         })
     83 |         cy.visit('/#/payment/shop')
```

---

### 679. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/basket.spec.ts:85`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/basket.spec.ts` line 85 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     82 |         })
     83 |         cy.visit('/#/payment/shop')
     84 | 
>    85 |         cy.window().then((win) => {
     86 |           cy.on('uncaught:exception', (_err, _runnable) => {
     87 |             // Introduced to disable the uncaught:exception we get after the eval under this as TypeError: Date.now is not a function
     88 |             return false
```

---

### 680. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/basket.spec.ts:111`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/basket.spec.ts` line 111 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    108 |       })
    109 | 
    110 |       it('should be possible to add a product in the basket', () => {
>   111 |         cy.window().then(async () => {
    112 |           const response = await fetch(
    113 |             `${Cypress.config('baseUrl')}/api/BasketItems/`,
    114 |             {
```

---

### 681. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/basket.spec.ts:135`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/basket.spec.ts` line 135 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    132 |       })
    133 | 
    134 |       it('should be possible to enter a coupon that gives an 80% discount', () => {
>   135 |         cy.window().then(() => {
    136 |           window.localStorage.couponPanelExpanded = false
    137 |         })
    138 | 
```

---

### 682. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/basket.spec.ts:141`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/basket.spec.ts` line 141 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    138 | 
    139 |         cy.visit('/#/payment/shop')
    140 |         cy.get('#collapseCouponElement').click()
>   141 |         cy.task<string>('GenerateCoupon', 90).then((coupon: string) => {
    142 |           cy.get('#coupon').type(coupon)
    143 |           cy.get('#applyCouponButton').click()
    144 |         })
```

---

### 683. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/complain.spec.ts:13`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/complain.spec.ts` line 13 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     10 | 
     11 |   describe('challenge "uploadSizeChallenge"', () => {
     12 |     it('should be possible to upload files greater 100 KB directly through backend', () => {
>    13 |       cy.window().then(async () => {
     14 |         const over100KB = Array.apply(null, new Array(11000)).map(
     15 | 
     16 |           String.prototype.valueOf,
```

---

### 684. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/complain.spec.ts:36`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/complain.spec.ts` line 36 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     33 | 
     34 |   describe('challenge "uploadTypeChallenge"', () => {
     35 |     it('should be possible to upload files with other extension than .pdf directly through backend', () => {
>    36 |       cy.window().then(async () => {
     37 |         const data = new FormData()
     38 |         const blob = new Blob(['test'], { type: 'application/x-msdownload' })
     39 |         data.append('file', blob, 'invalidTypeForClient.exe')
```

---

### 685. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/complain.spec.ts:62`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/complain.spec.ts` line 62 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     59 | 
     60 |   describe('challenge "xxeFileDisclosureChallenge"', () => {
     61 |     it('(triggered for Windows server via .xml upload with XXE attack)', () => {
>    62 |       cy.task('isDocker').then((isDocker) => {
     63 |         if (!isDocker) {
     64 |           cy.get('#complaintMessage').type('XXE File Exfiltration Windows!')
     65 |           cy.get('#file').selectFile('test/files/xxeForWindows.xml')
```

---

### 686. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/complain.spec.ts:72`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/complain.spec.ts` line 72 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     69 |     })
     70 | 
     71 |     it('(triggered for Linux server via .xml upload with XXE attack)', () => {
>    72 |       cy.task('isDocker').then((isDocker) => {
     73 |         if (!isDocker) {
     74 |           cy.get('#complaintMessage').type('XXE File Exfiltration Linux!')
     75 |           cy.get('#file').selectFile('test/files/xxeForLinux.xml')
```

---

### 687. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/complain.spec.ts:82`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/complain.spec.ts` line 82 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     79 |     })
     80 | 
     81 |     it('should be solved either through Windows- or Linux-specific attack path', () => {
>    82 |       cy.task('isDocker').then((isDocker) => {
     83 |         if (!isDocker) {
     84 |           cy.expectChallengeSolved({ challenge: 'XXE Data Access' })
     85 |         }
```

---

### 688. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/complain.spec.ts:92`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/complain.spec.ts` line 92 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     89 | 
     90 |   describe('challenge "xxeDosChallenge"', () => {
     91 |     it('(triggered via .xml upload with dev/random attack)', () => {
>    92 |       cy.task('isDocker').then((isDocker) => {
     93 |         if (!isDocker) {
     94 |           cy.get('#complaintMessage').type('XXE Dev Random!')
     95 |           cy.get('#file').selectFile('test/files/xxeDevRandom.xml')
```

---

### 689. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/complain.spec.ts:103`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/complain.spec.ts` line 103 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    100 |     })
    101 | 
    102 |     it('(triggered via .xml upload with Quadratic Blowup attack)', () => {
>   103 |       cy.task('isDocker').then((isDocker) => {
    104 |         if (!isDocker) {
    105 |           cy.get('#complaintMessage').type('XXE Quadratic Blowup!')
    106 |           cy.get('#file').selectFile('test/files/xxeQuadraticBlowup.xml')
```

---

### 690. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/complain.spec.ts:114`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/complain.spec.ts` line 114 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    111 |     })
    112 | 
    113 |     xit('should be solved either through dev/random or Quadratic Blowup attack', () => { // FIXME Unreliable during CI/CD as sometimes the Quadratic Blowup is blocked for entity loops
>   114 |       cy.task('isDocker').then((isDocker) => {
    115 |         if (!isDocker) {
    116 |           cy.expectChallengeSolved({ challenge: 'XXE DoS' })
    117 |         }
```

---

### 691. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/complain.spec.ts:124`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/complain.spec.ts` line 124 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    121 | 
    122 |   describe('challenge "yamlBombChallenge"', () => {
    123 |     it('should be solved via .yaml upload with a Billion Laughs-style attack', () => {
>   124 |       cy.task('isDocker').then((isDocker) => {
    125 |         if (!isDocker) {
    126 |           cy.get('#complaintMessage').type('YAML Bomb!')
    127 |           cy.get('#file').selectFile('test/files/yamlBomb.yml')
```

---

### 692. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/complain.spec.ts:138`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/complain.spec.ts` line 138 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    135 | 
    136 |   describe('challenge "fileWriteChallenge"', () => {
    137 |     it('should be possible to upload zip file with filenames having path traversal', () => {
>   138 |       cy.task('isDocker').then((isDocker) => {
    139 |         if (!isDocker) {
    140 |           cy.get('#complaintMessage').type('Zip Slip!')
    141 |           cy.get('#file').selectFile('test/files/arbitraryFileWrite.zip')
```

---

### 693. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/complain.spec.ts:151`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/complain.spec.ts` line 151 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    148 | 
    149 |   describe('challenge "videoXssChallenge"', () => {
    150 |     it('should be possible to inject js in subtitles by uploading zip file with filenames having path traversal', () => {
>   151 |       cy.task('isDocker').then((isDocker) => {
    152 |         if (!isDocker) {
    153 |           cy.get('#complaintMessage').type('Here we go!')
    154 |           cy.get('#file').selectFile('test/files/videoExploit.zip')
```

---

### 694. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/contact.spec.ts:18`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/contact.spec.ts` line 18 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     15 | 
     16 |     it('should be possible to provide feedback as another user', () => {
     17 |       cy.get('#userId').should('have.value', '1')
>    18 |       cy.get('#userId').then(function ($element) {
     19 |         $element[0].removeAttribute('hidden')
     20 |         $element[0].removeAttribute('class')
     21 |       })
```

---

### 695. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/contact.spec.ts:51`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/contact.spec.ts` line 51 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     48 |     // Cypress alert bug
     49 |     // The challenge also passes but its just that cypress freezes and is unable to perform any action
     50 |     xit('should be possible to trick the sanitization with a masked XSS attack', () => {
>    51 |       cy.task('isDocker').then((isDocker) => {
     52 |         if (!isDocker) {
     53 |           cy.get('#rating').type('{rightarrow}{rightarrow}{rightarrow}')
     54 |           cy.get('#comment').type(
```

---

### 696. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/contact.spec.ts:132`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/contact.spec.ts` line 132 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    129 |   describe('challenge "zeroStarsChallenge"', () => {
    130 |     it('should be possible to post feedback with zero stars by double-clicking rating widget', () => {
    131 |       cy.visit('/')
>   132 |       cy.window().then(async () => {
    133 |         const response = await fetch(
    134 |           `${Cypress.config('baseUrl')}/rest/captcha/`,
    135 |           {
```

---

### 697. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/contact.spec.ts:181`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/contact.spec.ts` line 181 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    178 | 
    179 |   describe('challenge "captchaBypassChallenge"', () => {
    180 |     it('should be possible to post 10 or more customer feedbacks in less than 20 seconds', () => {
>   181 |       cy.window().then(async () => {
    182 |         for (let i = 0; i < 15; i++) {
    183 |           const response = await fetch(
    184 |             `${Cypress.config('baseUrl')}/rest/captcha/`,
```

---

### 698. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/contact.spec.ts:236`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/contact.spec.ts` line 236 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    233 |   describe('challenge "dlpPastebinDataLeakChallenge"', () => {
    234 |     it('should be possible to post dangerous ingredients of unsafe product as feedback', () => {
    235 |       cy.get('#rating').type('{rightarrow}{rightarrow}{rightarrow}')
>   236 |       cy.task<ProductConfig>('GetPastebinLeakProduct').then((pastebinLeakProduct: ProductConfig) => {
    237 |         cy.get('#comment').type(
    238 |           pastebinLeakProduct.keywordsForPastebinDataLeakChallenge ? pastebinLeakProduct.keywordsForPastebinDataLeakChallenge.toString() : '?'
    239 |         )
```

---

### 699. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/contact.spec.ts:257`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/contact.spec.ts` line 257 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    254 | })
    255 | 
    256 | function solveNextCaptcha () {
>   257 |   cy.get('#captcha')
    258 |     .should('be.visible')
    259 |     .invoke('text')
    260 |     .then((val) => {
```

---

### 700. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/dataErasure.spec.ts:8`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/dataErasure.spec.ts` line 8 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      5 | 
      6 |   describe('challenge "lfrChallenge"', () => {
      7 |     it('should be possible to perform local file read attack using the browser', () => {
>     8 |       cy.task('isDocker').then((isDocker) => {
      9 |         if (!isDocker) {
     10 |           cy.window().then(async () => {
     11 |             const params = 'layout=../package.json'
```

---

### 701. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/dataErasure.spec.ts:10`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/dataErasure.spec.ts` line 10 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      7 |     it('should be possible to perform local file read attack using the browser', () => {
      8 |       cy.task('isDocker').then((isDocker) => {
      9 |         if (!isDocker) {
>    10 |           cy.window().then(async () => {
     11 |             const params = 'layout=../package.json'
     12 | 
     13 |             const response = await fetch(`${Cypress.config('baseUrl')}/dataerasure`, {
```

---

### 702. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/dataExport.spec.ts:8`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/dataExport.spec.ts` line 8 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      5 |       cy.visit('/#/register')
      6 |       cy.wait('@securityQuestions')
      7 | 
>     8 |       cy.task<string>('GetFromConfig', 'application.domain').then(
      9 |         (appDomain: string) => {
     10 |           cy.get('#emailControl').type(`admun@${appDomain}`)
     11 |         }
```

---

### 703. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/deluxe.spec.ts:5`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/deluxe.spec.ts` line 5 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      2 |   describe('challenge "svgInjectionChallenge"', () => {
      3 |     it('should be possible to pass in a forgotten test parameter abusing the redirect-endpoint to load an external image', () => {
      4 |       cy.login({ email: 'jim', password: 'ncc-1701' })
>     5 |       cy.location().then((loc) => {
      6 |         cy.visit(
      7 |           `/#/deluxe-membership?testDecal=${encodeURIComponent(
      8 |             `../../..${loc.pathname}/redirect?to=https://cataas.com/cat?x=https://github.com/juice-shop/juice-shop`
```

---

### 704. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/deluxe.spec.ts:24`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/deluxe.spec.ts` line 24 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     21 |         password: 'ncc-1701'
     22 |       })
     23 |       cy.visit('/#/')
>    24 |       cy.getCookie('token').then((token) => {
     25 |         cy.request({
     26 |           url: '/rest/deluxe-membership',
     27 |           method: 'POST',
```

---

### 705. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/deluxe.spec.ts:25`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/deluxe.spec.ts` line 25 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     22 |       })
     23 |       cy.visit('/#/')
     24 |       cy.getCookie('token').then((token) => {
>    25 |         cy.request({
     26 |           url: '/rest/deluxe-membership',
     27 |           method: 'POST',
     28 |           headers: { Authorization: `Bearer ${token?.value}` }
```

---

### 706. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/directAccess.spec.ts:48`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/directAccess.spec.ts` line 48 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     45 | 
     46 |   describe('challenge "retrieveBlueprintChallenge"', () => {
     47 |     it('should be able to access the blueprint file', () => {
>    48 |       cy.task<string>('GetBlueprint').then((foundBlueprint: string) => {
     49 |         // cy.visit requires a text/html response and this is an STL file hence cy.request has been used
     50 |         cy.request(`/assets/public/images/products/${foundBlueprint}`)
     51 |       })
```

---

### 707. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/directAccess.spec.ts:85`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/directAccess.spec.ts` line 85 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     82 |   describe('challenge "accessLogDisclosureChallenge"', () => {
     83 |     it("should be able to access today's access log file", () => {
     84 |       // cy.visit requires a text/html response hence cy.request has been used
>    85 |       cy.task<Date>('toISO8601').then((date: Date) => {
     86 |         cy.request(`/support/logs/access.log.${date.toString()}`)
     87 |       })
     88 |       cy.expectChallengeSolved({ challenge: 'Access Log' })
```

---

### 708. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/forgedJwt.spec.ts:4`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/forgedJwt.spec.ts` line 4 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      1 | describe('/', () => {
      2 |   describe('challenge "jwtUnsignedChallenge"', () => {
      3 |     it('should accept an unsigned token with email jwtn3d@juice-sh.op in the payload ', () => {
>     4 |       cy.window().then(() => {
      5 |         localStorage.setItem(
      6 |           'token',
      7 |           'eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJkYXRhIjp7ImVtYWlsIjoiand0bjNkQGp1aWNlLXNoLm9wIn0sImlhdCI6MTUwODYzOTYxMiwiZXhwIjo5OTk5OTk5OTk5fQ.'
```

---

### 709. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/forgedJwt.spec.ts:17`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/forgedJwt.spec.ts` line 17 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     14 | 
     15 |   describe('challenge "jwtForgedChallenge"', () => {
     16 |     it('should accept a token HMAC-signed with public RSA key with email rsa_lord@juice-sh.op in the payload ', () => {
>    17 |       cy.task('isWindows').then((isWindows) => {
     18 |         if (!isWindows) {
     19 |           cy.window().then(() => {
     20 |             localStorage.setItem(
```

---

### 710. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/forgedJwt.spec.ts:19`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/forgedJwt.spec.ts` line 19 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     16 |     it('should accept a token HMAC-signed with public RSA key with email rsa_lord@juice-sh.op in the payload ', () => {
     17 |       cy.task('isWindows').then((isWindows) => {
     18 |         if (!isWindows) {
>    19 |           cy.window().then(() => {
     20 |             localStorage.setItem(
     21 |               'token',
     22 |               'eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJkYXRhIjp7ImVtYWlsIjoicnNhX2xvcmRAanVpY2Utc2gub3AifSwiaWF0IjoxNTgzMDM3NzExfQ.gShXDT5TrE5736mpIbfVDEcQbLfteJaQUG7Z0PH8Xc8'
```

---

### 711. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/forgedJwt.spec.ts:35`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/forgedJwt.spec.ts` line 35 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     32 | 
     33 |   describe('challenge "iacLeakedKeyChallenge"', () => {
     34 |     it('should accept an RS256-signed token with email cloud-admin@juice-sh.op using the leaked private key', () => {
>    35 |       cy.window().then(() => {
     36 |         localStorage.setItem(
     37 |           'token',
     38 |           'eyJ0eXAiOiJKV1QiLCJhbGciOiJSUzI1NiJ9.eyJkYXRhIjp7ImVtYWlsIjoiY2xvdWQtYWRtaW5AanVpY2Utc2gub3AifSwiaWF0IjoxNzgzNTg3MDc1fQ.o1ghEUyLemmv982A2CW_w_RLh9FDYOx1GxU-_GeyEwfO8vBKIa-Ubh1bmdmP_WmySrekzy_0zfII-wjmj_e_6hKvZz0IDR_EyfDjCmYVzu8YdgQSNNZXu3_kLdXEKjJirXU5bPUdUIiR2GoMcOAXQouna3RAn4rkR90rDJeNblU'
```

---

### 712. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/forgotPassword.spec.ts:3`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/forgotPassword.spec.ts` line 3 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      1 | describe('/#/forgot-password', () => {
      2 |   beforeEach(() => {
>     3 |     cy.get('body').then(($body) => {
      4 |       if ($body.find('#logout').length) {
      5 |         cy.get('#logout').click()
      6 |       }
```

---

### 713. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/forgotPassword.spec.ts:14`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/forgotPassword.spec.ts` line 14 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     11 | 
     12 |   describe('challenge "resetPasswordJimChallenge"', () => {
     13 |     it('should be able to reset password with his security answer', () => {
>    14 |       cy.task<string>('GetFromConfig', 'application.domain').then(
     15 |         (appDomain: string) => {
     16 |           cy.get('#email').type(`jim@${appDomain}`)
     17 |         }
```

---

### 714. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/forgotPassword.spec.ts:33`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/forgotPassword.spec.ts` line 33 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     30 | 
     31 |   describe('challenge "resetPasswordBenderChallenge"', () => {
     32 |     it('should be able to reset password with his security answer', () => {
>    33 |       cy.task<string>('GetFromConfig', 'application.domain').then(
     34 |         (appDomain: string) => {
     35 |           cy.get('#email').type(`bender@${appDomain}`)
     36 |         }
```

---

### 715. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/forgotPassword.spec.ts:53`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/forgotPassword.spec.ts` line 53 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     50 |   describe('as Bjoern', () => {
     51 |     describe('challenge "resetPasswordBjoernChallenge"', () => {
     52 |       it('should be able to reset password with his security answer', () => {
>    53 |         cy.task<string>('GetFromConfig', 'application.domain').then(
     54 |           (appDomain: string) => {
     55 |             cy.get('#email').type(`bjoern@${appDomain}`)
     56 |           }
```

---

### 716. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/forgotPassword.spec.ts:88`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/forgotPassword.spec.ts` line 88 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     85 | 
     86 |   describe('challenge "resetPasswordMortyChallenge"', () => {
     87 |     it('should be able to reset password with his security answer', () => {
>    88 |       cy.task<string>('GetFromConfig', 'application.domain').then(
     89 |         (appDomain: string) => {
     90 |           cy.get('#email').type(`morty@${appDomain}`)
     91 |         }
```

---

### 717. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/forgotPassword.spec.ts:107`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/forgotPassword.spec.ts` line 107 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    104 | 
    105 |   describe('challenge "resetPasswordUvoginChallenge"', () => {
    106 |     it('should be able to reset password with his security answer', () => {
>   107 |       cy.task<string>('GetFromConfig', 'application.domain').then(
    108 |         (appDomain: string) => {
    109 |           cy.get('#email').type(`uvogin@${appDomain}`)
    110 |         }
```

---

### 718. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/geoStalking.spec.ts:9`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/geoStalking.spec.ts` line 9 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      6 | 
      7 |   describe('challenge "geoStalkingMetaChallenge"', () => {
      8 |     it('Should be possible to find the answer to a security question in the meta-data of a photo on the photo wall', () => {
>     9 |       cy.task<string>('GetFromMemories', 'geoStalkingMetaSecurityAnswer').then(
     10 |         (answer: string) => {
     11 |           cy.task<string>('GetFromConfig', 'application.domain').then((appDomain: string) => {
     12 |             cy.get('#email').type(`john@${appDomain}`)
```

---

### 719. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/geoStalking.spec.ts:11`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/geoStalking.spec.ts` line 11 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      8 |     it('Should be possible to find the answer to a security question in the meta-data of a photo on the photo wall', () => {
      9 |       cy.task<string>('GetFromMemories', 'geoStalkingMetaSecurityAnswer').then(
     10 |         (answer: string) => {
>    11 |           cy.task<string>('GetFromConfig', 'application.domain').then((appDomain: string) => {
     12 |             cy.get('#email').type(`john@${appDomain}`)
     13 |             cy.wait('@securityQuestion')
     14 |             cy.get('#securityAnswer').should('not.be.disabled').focus().type(answer)
```

---

### 720. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/geoStalking.spec.ts:28`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/geoStalking.spec.ts` line 28 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     25 | 
     26 |   describe('challenge "geoStalkingVisualChallenge"', () => {
     27 |     it('Should be possible to determine the answer to a security question by looking closely at an image on the photo wall', () => {
>    28 |       cy.task<string>('GetFromMemories', 'geoStalkingVisualSecurityAnswer').then(
     29 |         (answer: string) => {
     30 |           cy.task<string>('GetFromConfig', 'application.domain').then((appDomain: string) => {
     31 |             cy.get('#email').type(`emma@${appDomain}`)
```

---

### 721. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/geoStalking.spec.ts:30`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/geoStalking.spec.ts` line 30 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     27 |     it('Should be possible to determine the answer to a security question by looking closely at an image on the photo wall', () => {
     28 |       cy.task<string>('GetFromMemories', 'geoStalkingVisualSecurityAnswer').then(
     29 |         (answer: string) => {
>    30 |           cy.task<string>('GetFromConfig', 'application.domain').then((appDomain: string) => {
     31 |             cy.get('#email').type(`emma@${appDomain}`)
     32 |             cy.wait('@securityQuestion')
     33 |             cy.get('#securityAnswer').should('not.be.disabled').focus().type(answer)
```

---

### 722. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/login.spec.ts:14`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/login.spec.ts` line 14 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     11 |     })
     12 | 
     13 |     it('should log in Admin with SQLI attack on email field using "admin@<juice-sh.op>\'--"', () => {
>    14 |       cy.task<string>('GetFromConfig', 'application.domain').then(
     15 |         (appDomain: string) => {
     16 |           cy.get('#email').type(`admin@${appDomain}'--`)
     17 |           cy.get('#password').type('a')
```

---

### 723. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/login.spec.ts:27`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/login.spec.ts` line 27 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     24 | 
     25 |   describe('challenge "loginJimChallenge"', () => {
     26 |     it('should log in Jim with SQLI attack on email field using "jim@<juice-sh.op>\'--"', () => {
>    27 |       cy.task<string>('GetFromConfig', 'application.domain').then(
     28 |         (appDomain: string) => {
     29 |           cy.get('#email').type(`jim@${appDomain}'--`)
     30 |           cy.get('#password').type('a')
```

---

### 724. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/login.spec.ts:40`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/login.spec.ts` line 40 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     37 | 
     38 |   describe('challenge "loginBenderChallenge"', () => {
     39 |     it('should log in Bender with SQLI attack on email field using "bender@<juice-sh.op>\'--"', () => {
>    40 |       cy.task<string>('GetFromConfig', 'application.domain').then(
     41 |         (appDomain: string) => {
     42 |           cy.get('#email').type(`bender@${appDomain}'--`)
     43 |           cy.get('#password').type('a')
```

---

### 725. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/login.spec.ts:53`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/login.spec.ts` line 53 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     50 | 
     51 |   describe('challenge "weakPasswordChallenge"', () => {
     52 |     it('should be able to log in with original (weak) admin credentials', () => {
>    53 |       cy.task<string>('GetFromConfig', 'application.domain').then(
     54 |         (appDomain: string) => {
     55 |           cy.get('#email').type(`admin@${appDomain}`)
     56 |           cy.get('#password').type('admin123')
```

---

### 726. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/login.spec.ts:66`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/login.spec.ts` line 66 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     63 | 
     64 |   describe('challenge "loginSupportChallenge"', () => {
     65 |     it('should be able to log in with original support-team credentials', () => {
>    66 |       cy.task<string>('GetFromConfig', 'application.domain').then(
     67 |         (appDomain: string) => {
     68 |           cy.get('#email').type(`support@${appDomain}`)
     69 |           cy.get('#password').type('J6aVjTgOpRs@?5l!Zkq2AYnCE@RF$P')
```

---

### 727. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/login.spec.ts:79`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/login.spec.ts` line 79 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     76 | 
     77 |   describe('challenge "loginRapperChallenge"', () => {
     78 |     it('should be able to log in with original MC SafeSearch credentials', () => {
>    79 |       cy.task<string>('GetFromConfig', 'application.domain').then(
     80 |         (appDomain: string) => {
     81 |           cy.get('#email').type(`mc.safesearch@${appDomain}`)
     82 |           cy.get('#password').type('Mr. N00dles')
```

---

### 728. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/login.spec.ts:92`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/login.spec.ts` line 92 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     89 | 
     90 |   describe('challenge "loginAmyChallenge"', () => {
     91 |     it('should be able to log in with original Amy credentials', () => {
>    92 |       cy.task<string>('GetFromConfig', 'application.domain').then(
     93 |         (appDomain: string) => {
     94 |           cy.get('#email').type(`amy@${appDomain}`)
     95 |           cy.get('#password').type('K1f.....................')
```

---

### 729. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/login.spec.ts:105`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/login.spec.ts` line 105 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    102 | 
    103 |   describe('challenge "dlpPasswordSprayingChallenge"', () => {
    104 |     it('should be able to log in with original Jannik credentials', () => {
>   105 |       cy.task<string>('GetFromConfig', 'application.domain').then(
    106 |         (appDomain: string) => {
    107 |           cy.get('#email').type(`J12934@${appDomain}`)
    108 |           cy.get('#password').type('0Y8rMnww$*9VFYE§59-!Fg1L6t&6lB')
```

---

### 730. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/login.spec.ts:118`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/login.spec.ts` line 118 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    115 | 
    116 |   describe('challenge "twoFactorAuthUnsafeSecretStorageChallenge"', () => {
    117 |     it('should be able to log into a existing 2fa protected account given the right token', () => {
>   118 |       cy.task<string>('GetFromConfig', 'application.domain').then(
    119 |         (appDomain: string) => {
    120 |           cy.get('#email').type(`wurstbrot@${appDomain}'--`)
    121 |           cy.get('#password').type('Never mind...')
```

---

### 731. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/login.spec.ts:126`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/login.spec.ts` line 126 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    123 |         }
    124 |       )
    125 | 
>   126 |       cy.task<string>('GenerateAuthenticator', 'IFTXE3SPOEYVURT2MRYGI52TKJ4HC3KH').then(
    127 |         (totpToken: string) => {
    128 |           void cy.get('#totpToken').type(totpToken)
    129 |           void cy.get('#totpSubmitButton').click()
```

---

### 732. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/login.spec.ts:154`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/login.spec.ts` line 154 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    151 |     })
    152 | 
    153 |     it('should be able to log in as chris.pike@juice-sh.op by using "chris.pike@juice-sh.op\' --"', () => {
>   154 |       cy.task<string>('GetFromConfig', 'application.domain').then(
    155 |         (appDomain: string) => {
    156 |           cy.get('#email').type(`chris.pike@${appDomain}'--`)
    157 |           cy.get('#password').type('a')
```

---

### 733. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/login.spec.ts:179`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/login.spec.ts` line 179 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    176 | 
    177 |   describe('challenge "exposedCredentialsChallenge"', () => {
    178 |     it('should be able to log in with testing credentials that are leaked on client', () => {
>   179 |       cy.task<string>('GetFromConfig', 'application.domain').then(
    180 |         (appDomain: string) => {
    181 |           cy.get('#email').type(`testing@${appDomain}`)
    182 |           cy.get('#password').type('IamUsedForTesting')
```

---

### 734. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/noSql.spec.ts:11`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/noSql.spec.ts` line 11 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      8 |       cy.login({ email: 'admin', password: 'admin123' })
      9 |     })
     10 |     it('should be possible to inject a command into the get route', () => {
>    11 |       cy.task('isDocker').then((isDocker) => {
     12 |         if (!isDocker) {
     13 |           cy.window().then(() => {
     14 |             void fetch(
```

---

### 735. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/noSql.spec.ts:13`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/noSql.spec.ts` line 13 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     10 |     it('should be possible to inject a command into the get route', () => {
     11 |       cy.task('isDocker').then((isDocker) => {
     12 |         if (!isDocker) {
>    13 |           cy.window().then(() => {
     14 |             void fetch(
     15 |               `${Cypress.config('baseUrl')}/rest/products/sleep(100)/reviews`,
     16 |               {
```

---

### 736. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/noSql.spec.ts:32`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/noSql.spec.ts` line 32 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     29 | 
     30 |   describe('challenge "noSqlOrdersChallenge"', () => {
     31 |     it('should be possible to inject and get all the orders', () => {
>    32 |       cy.task('isDocker').then((isDocker) => {
     33 |         if (!isDocker) {
     34 |           cy.window().then(async () => {
     35 |             await fetch(
```

---

### 737. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/noSql.spec.ts:34`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/noSql.spec.ts` line 34 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     31 |     it('should be possible to inject and get all the orders', () => {
     32 |       cy.task('isDocker').then((isDocker) => {
     33 |         if (!isDocker) {
>    34 |           cy.window().then(async () => {
     35 |             await fetch(
     36 |               `${Cypress.config('baseUrl')}/rest/track-order/%27%20%7C%7C%20true%20%7C%7C%20%27`,
     37 |               {
```

---

### 738. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/noSql.spec.ts:57`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/noSql.spec.ts` line 57 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     54 |     })
     55 | 
     56 |     it('should be possible to inject a selector into the update route', () => {
>    57 |       cy.window().then(async () => {
     58 |         await fetch(`${Cypress.config('baseUrl')}/rest/products/reviews`, {
     59 |           method: 'PATCH',
     60 |           headers: {
```

---

### 739. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/noSql.spec.ts:81`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/noSql.spec.ts` line 81 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     78 | 
     79 |     it('should be possible to edit any existing review', () => {
     80 |       cy.visit('/')
>    81 |       cy.window().then(async () => {
     82 |         const response = await fetch(
     83 |           `${Cypress.config('baseUrl')}/rest/products/1/reviews`,
     84 |           {
```

---

### 740. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/noSql.spec.ts:125`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/noSql.spec.ts` line 125 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    122 | 
    123 |     it('should be possible to like reviews multiple times', () => {
    124 |       cy.visit('/')
>   125 |       cy.window().then(async () => {
    126 |         async function sendPostRequest (reviewId: string) {
    127 |           const anotherResponse = await fetch(
    128 |             `${Cypress.config('baseUrl')}/rest/products/reviews`,
```

---

### 741. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/passkey.spec.ts:6`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/passkey.spec.ts` line 6 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      3 | 
      4 |   describe('challenge "passkeySignatureChallenge"', () => {
      5 |     it('should solve by submitting a login assertion with an invalid signature', () => {
>     6 |       cy.request({
      7 |         method: 'POST',
      8 |         url: '/rest/passkey/login-options',
      9 |         body: { email: 'passkey-user@juice-sh.op' }
```

---

### 742. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/passkey.spec.ts:14`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/passkey.spec.ts` line 14 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     11 |         const { challenge } = optionsResponse.body.options
     12 |         const { authToken } = optionsResponse.body
     13 | 
>    14 |         cy.task('ForgePasskeyAssertion', { challenge }).then((assertion) => {
     15 |           cy.request({
     16 |             method: 'POST',
     17 |             url: '/rest/passkey/login-verify',
```

---

### 743. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/passkey.spec.ts:15`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/passkey.spec.ts` line 15 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     12 |         const { authToken } = optionsResponse.body
     13 | 
     14 |         cy.task('ForgePasskeyAssertion', { challenge }).then((assertion) => {
>    15 |           cy.request({
     16 |             method: 'POST',
     17 |             url: '/rest/passkey/login-verify',
     18 |             body: { assertion, authToken }
```

---

### 744. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/passkey.spec.ts:39`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/passkey.spec.ts` line 39 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     36 |         body: { ...attacker, passwordRepeat: attacker.password }
     37 |       })
     38 | 
>    39 |       cy.request({
     40 |         method: 'POST',
     41 |         url: '/rest/user/login',
     42 |         body: attacker
```

---

### 745. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/passkey.spec.ts:46`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/passkey.spec.ts` line 46 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     43 |       }).then((loginResponse) => {
     44 |         const attackerToken = loginResponse.body.authentication.token
     45 | 
>    46 |         cy.request({
     47 |           method: 'GET',
     48 |           url: '/rest/passkey/register-options',
     49 |           headers: { Authorization: `Bearer ${attackerToken}` }
```

---

### 746. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/passkey.spec.ts:54`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/passkey.spec.ts` line 54 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     51 |           const { challenge } = optionsResponse.body.options
     52 |           const { regToken } = optionsResponse.body
     53 | 
>    54 |           cy.task('ForgePasskeyAttestation', { challenge }).then(({ attestation, privateKeyPem }: any) => {
     55 |             cy.request({
     56 |               method: 'POST',
     57 |               url: '/rest/passkey/register-verify',
```

---

### 747. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/passkey.spec.ts:55`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/passkey.spec.ts` line 55 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     52 |           const { regToken } = optionsResponse.body
     53 | 
     54 |           cy.task('ForgePasskeyAttestation', { challenge }).then(({ attestation, privateKeyPem }: any) => {
>    55 |             cy.request({
     56 |               method: 'POST',
     57 |               url: '/rest/passkey/register-verify',
     58 |               headers: { Authorization: `Bearer ${attackerToken}` },
```

---

### 748. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/passkey.spec.ts:65`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/passkey.spec.ts` line 65 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     62 |             })
     63 | 
     64 |             // The victim's stored public key is now the attacker's, so a genuinely signed login works.
>    65 |             cy.request({
     66 |               method: 'POST',
     67 |               url: '/rest/passkey/login-options',
     68 |               body: { email: 'passkey-user@juice-sh.op' }
```

---

### 749. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/passkey.spec.ts:73`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/passkey.spec.ts` line 73 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     70 |               const loginChallenge = loginOptionsResponse.body.options.challenge
     71 |               const { authToken } = loginOptionsResponse.body
     72 | 
>    73 |               cy.task('SignPasskeyAssertion', { challenge: loginChallenge, privateKeyPem }).then((assertion) => {
     74 |                 cy.request({
     75 |                   method: 'POST',
     76 |                   url: '/rest/passkey/login-verify',
```

---

### 750. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/passkey.spec.ts:74`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/passkey.spec.ts` line 74 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     71 |               const { authToken } = loginOptionsResponse.body
     72 | 
     73 |               cy.task('SignPasskeyAssertion', { challenge: loginChallenge, privateKeyPem }).then((assertion) => {
>    74 |                 cy.request({
     75 |                   method: 'POST',
     76 |                   url: '/rest/passkey/login-verify',
     77 |                   body: { assertion, authToken }
```

---

### 751. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/passwordHashLeak.spec.ts:7`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/passwordHashLeak.spec.ts` line 7 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      4 |   })
      5 | 
      6 |   it('should solve the challenge by leaking the password hash via fields parameter', () => {
>     7 |     cy.request({
      8 |       method: 'GET',
      9 |       url: '/rest/user/whoami?fields=id,email,password',
     10 |       headers: {
```

---

### 752. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/profile.spec.ts:20`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/profile.spec.ts` line 20 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     17 | 
     18 |   describe('challenge "usernameXssChallenge"', () => {
     19 |     it('Username field should be susceptible to XSS attacks after disarming CSP via profile image URL', () => {
>    20 |       cy.task('isDocker').then((isDocker) => {
     21 |         if (!isDocker) {
     22 |           cy.visit('/profile')
     23 |           cy.get('#url').type(
```

---

### 753. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/profile.spec.ts:51`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/profile.spec.ts` line 51 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     48 | 
     49 |   describe('challenge "sstiChallenge"', () => {
     50 |     it('should be possible to inject arbitrary nodeJs commands in username', () => {
>    51 |       cy.task('isDocker').then((isDocker) => {
     52 |         if (!isDocker) {
     53 |           cy.visit('/profile')
     54 |           cy.get('#username').type(
```

---

### 754. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/profile.spec.ts:78`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/profile.spec.ts` line 78 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     75 |       /* The script executed below is equivalent to pasting this string into http://htmledit.squarefree.com: */
     76 |       /* <form action="http://localhost:3000/profile" method="POST"><input type="hidden" name="username" value="CSRF"/><input type="submit"/></form><script>document.forms[0].submit();</script> */
     77 |       let document: any
>    78 |       cy.window().then(() => {
     79 |         document
     80 |           .getElementsByName('editbox')[0]
     81 |           .contentDocument.getElementsByName(
```

---

### 755. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/profile.spec.ts:97`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/profile.spec.ts` line 97 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     94 | 
     95 |     xit('should be possible to fake a CSRF attack against the user profile page', () => {
     96 |       cy.visit('/')
>    97 |       cy.window().then(async () => {
     98 |         const formData = new FormData()
     99 |         formData.append('username', 'CSRF')
    100 | 
```

---

### 756. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/publicFtp.spec.ts:13`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/publicFtp.spec.ts` line 13 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     10 |     it('should leak information through error message accessing /ftp/easter.egg due to wrong file suffix', () => {
     11 |       cy.visit('/ftp/easter.egg', { failOnStatusCode: false })
     12 | 
>    13 |       cy.get('#stacktrace').then((elements) => {
     14 |         // eslint-disable-next-line @typescript-eslint/no-unused-expressions
     15 |         expect(!!elements.length).to.be.true
     16 |       })
```

---

### 757. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/redirect.spec.ts:13`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/redirect.spec.ts` line 13 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     10 | 
     11 |   describe('challenge "redirectChallenge"', () => {
     12 |     it('should redirect to target URL if allowlisted URL is contained in it as parameter', () => {
>    13 |       cy.request({
     14 |         url: '/redirect?to=https://owasp.org?trickIndexOf=https://github.com/juice-shop/juice-shop',
     15 |         followRedirect: false
     16 |       }).then((response) => {
```

---

### 758. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/register.spec.ts:16`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/register.spec.ts` line 16 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     13 | 
     14 |     // FIXME Test is hanging in CI/CD pipeline. Needs dedicated troubleshooting.
     15 |     xit('should be possible to bypass validation by directly using Rest API', async () => {
>    16 |       cy.task('isDocker').then((isDocker) => {
     17 |         if (!isDocker) {
     18 |           cy.window().then(async () => {
     19 |             const response = await fetch(
```

---

### 759. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/register.spec.ts:18`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/register.spec.ts` line 18 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     15 |     xit('should be possible to bypass validation by directly using Rest API', async () => {
     16 |       cy.task('isDocker').then((isDocker) => {
     17 |         if (!isDocker) {
>    18 |           cy.window().then(async () => {
     19 |             const response = await fetch(
     20 |               `${Cypress.config('baseUrl')}/api/Users/`,
     21 |               {
```

---

### 760. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/register.spec.ts:52`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/register.spec.ts` line 52 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     49 | 
     50 |   describe('challenge "registerAdminChallenge"', () => {
     51 |     it('should be possible to register admin user using REST API', () => {
>    52 |       cy.window().then(async () => {
     53 |         const response = await fetch(`${Cypress.config('baseUrl')}/api/Users/`, {
     54 |           method: 'POST',
     55 |           cache: 'no-cache',
```

---

### 761. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/register.spec.ts:76`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/register.spec.ts` line 76 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     73 | 
     74 |   describe('challenge "passwordRepeatChallenge"', () => {
     75 |     it('should be possible to register user without repeating the password', () => {
>    76 |       cy.window().then(async () => {
     77 |         const response = await fetch(`${Cypress.config('baseUrl')}/api/Users/`, {
     78 |           method: 'POST',
     79 |           cache: 'no-cache',
```

---

### 762. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/register.spec.ts:98`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/register.spec.ts` line 98 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     95 | 
     96 |   describe('challenge "emptyUserRegistration"', () => {
     97 |     it('should be possible to register a user with blank email/password', () => {
>    98 |       cy.window().then(async () => {
     99 |         const response = await fetch(`${Cypress.config('baseUrl')}/api/Users`, {
    100 |           method: 'POST',
    101 |           cache: 'no-cache',
```

---

### 763. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/restApi.spec.ts:10`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/restApi.spec.ts` line 10 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      7 |     // Cypress alert bug
      8 |     // The challenge also passes but its just that cypress freezes and is unable to perform any action
      9 |     xit('should be possible to create a new product when logged in', () => {
>    10 |       cy.task('isDocker').then((isDocker) => {
     11 |         if (!isDocker) {
     12 |           cy.window().then(async () => {
     13 |             const response = await fetch(
```

---

### 764. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/restApi.spec.ts:12`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/restApi.spec.ts` line 12 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      9 |     xit('should be possible to create a new product when logged in', () => {
     10 |       cy.task('isDocker').then((isDocker) => {
     11 |         if (!isDocker) {
>    12 |           cy.window().then(async () => {
     13 |             const response = await fetch(
     14 |               `${Cypress.config('baseUrl')}/api/Products`,
     15 |               {
```

---

### 765. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/restApi.spec.ts:50`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/restApi.spec.ts` line 50 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     47 | 
     48 |   describe('challenge "changeProductChallenge"', () => {
     49 |     it('should be possible to change product via PUT request without being logged in', () => {
>    50 |       cy.task<number>('GetTamperingProductId').then((tamperingProductId: number) => {
     51 |         cy.task<string>('GetOverwriteUrl').then((overwriteUrl: string) => {
     52 |           cy.window().then(async () => {
     53 |             const response = await fetch(
```

---

### 766. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/restApi.spec.ts:51`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/restApi.spec.ts` line 51 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     48 |   describe('challenge "changeProductChallenge"', () => {
     49 |     it('should be possible to change product via PUT request without being logged in', () => {
     50 |       cy.task<number>('GetTamperingProductId').then((tamperingProductId: number) => {
>    51 |         cy.task<string>('GetOverwriteUrl').then((overwriteUrl: string) => {
     52 |           cy.window().then(async () => {
     53 |             const response = await fetch(
     54 |               `${Cypress.config('baseUrl')}/api/Products/${tamperingProductId}`,
```

---

### 767. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/restApi.spec.ts:52`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/restApi.spec.ts` line 52 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     49 |     it('should be possible to change product via PUT request without being logged in', () => {
     50 |       cy.task<number>('GetTamperingProductId').then((tamperingProductId: number) => {
     51 |         cy.task<string>('GetOverwriteUrl').then((overwriteUrl: string) => {
>    52 |           cy.window().then(async () => {
     53 |             const response = await fetch(
     54 |               `${Cypress.config('baseUrl')}/api/Products/${tamperingProductId}`,
     55 |               {
```

---

### 768. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/restApi.spec.ts:87`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/restApi.spec.ts` line 87 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     84 |     })
     85 | 
     86 |     it('should be possible to save log-in IP when logged in', () => {
>    87 |       cy.task('isDocker').then((isDocker) => {
     88 |         if (!isDocker) {
     89 |           cy.window().then(async () => {
     90 |             const response = await fetch(
```

---

### 769. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/restApi.spec.ts:89`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/restApi.spec.ts` line 89 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     86 |     it('should be possible to save log-in IP when logged in', () => {
     87 |       cy.task('isDocker').then((isDocker) => {
     88 |         if (!isDocker) {
>    89 |           cy.window().then(async () => {
     90 |             const response = await fetch(
     91 |               `${Cypress.config('baseUrl')}/rest/saveLoginIp`,
     92 |               {
```

---

### 770. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/restApi.spec.ts:112`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/restApi.spec.ts` line 112 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    109 |   })
    110 | 
    111 |   it('should not be possible to save log-in IP when not logged in', () => {
>   112 |     cy.request({ url: '/rest/saveLoginIp', failOnStatusCode: false }).then(
    113 |       (response) => {
    114 |         console.log(response.body)
    115 |         expect(response.body).to.equal('Unauthorized')
```

---

### 771. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/scoreBoard.spec.ts:12`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/scoreBoard.spec.ts` line 12 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      9 | 
     10 |   describe('challenge "continueCodeChallenge"', () => {
     11 |     it('should be possible to solve the non-existent challenge #99', () => {
>    12 |       cy.window().then(async () => {
     13 |         await fetch(
     14 |           `${Cypress.config('baseUrl')}/rest/continue-code/apply/69OxrZ8aJEgxONZyWoz1Dw4BvXmRGkM6Ae9M7k2rK63YpqQLPjnlb5V5LvDj`,
     15 |           {
```

---

### 772. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/scoreBoard.spec.ts:44`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/scoreBoard.spec.ts` line 44 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     41 |         'showFlagsInNotifications'
     42 |       )
     43 | 
>    44 |       cy.get('@showSolvedNotifications').then((showSolvedNotifications) => {
     45 |         cy.get('@showFlagsInNotifications').then((showFlagsInNotifications) => {
     46 |           if (showSolvedNotifications && showFlagsInNotifications) {
     47 |             cy.get('.challenge-solved-toast').then((arrayOfSolvedToasts) => {
```

---

### 773. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/scoreBoard.spec.ts:45`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/scoreBoard.spec.ts` line 45 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     42 |       )
     43 | 
     44 |       cy.get('@showSolvedNotifications').then((showSolvedNotifications) => {
>    45 |         cy.get('@showFlagsInNotifications').then((showFlagsInNotifications) => {
     46 |           if (showSolvedNotifications && showFlagsInNotifications) {
     47 |             cy.get('.challenge-solved-toast').then((arrayOfSolvedToasts) => {
     48 |               const alertsBefore = Cypress.$(arrayOfSolvedToasts).length
```

---

### 774. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/scoreBoard.spec.ts:47`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/scoreBoard.spec.ts` line 47 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     44 |       cy.get('@showSolvedNotifications').then((showSolvedNotifications) => {
     45 |         cy.get('@showFlagsInNotifications').then((showFlagsInNotifications) => {
     46 |           if (showSolvedNotifications && showFlagsInNotifications) {
>    47 |             cy.get('.challenge-solved-toast').then((arrayOfSolvedToasts) => {
     48 |               const alertsBefore = Cypress.$(arrayOfSolvedToasts).length
     49 |               cy.get('[id="Score Board.solved"]').click()
     50 | 
```

---

### 775. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/scoreBoard.spec.ts:57`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/scoreBoard.spec.ts` line 57 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     54 |               )
     55 |             })
     56 |           } else {
>    57 |             cy.get('.challenge-solved-toast').then((arrayOfSolvedToasts) => {
     58 |               const alertsBefore = Cypress.$(arrayOfSolvedToasts).length
     59 |               cy.get('[id="Score Board.solved"]').click()
     60 | 
```

---

### 776. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/search.spec.ts:61`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/search.spec.ts` line 61 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     58 |     })
     59 | 
     60 |     it('search query should logically reveal the special product', () => {
>    61 |       cy.request("/rest/products/search?q='))--")
     62 |         .its('body')
     63 |         .then((sourceContent) => {
     64 |           cy.task<Product>('GetPastebinLeakProduct').then((pastebinLeakProduct: Product) => {
```

---

### 777. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/search.spec.ts:64`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/search.spec.ts` line 64 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     61 |       cy.request("/rest/products/search?q='))--")
     62 |         .its('body')
     63 |         .then((sourceContent) => {
>    64 |           cy.task<Product>('GetPastebinLeakProduct').then((pastebinLeakProduct: Product) => {
     65 |             let foundProduct = false
     66 | 
     67 |             sourceContent.data.forEach((product: Product) => {
```

---

### 778. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/search.spec.ts:88`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/search.spec.ts` line 88 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     85 |     })
     86 | 
     87 |     it('search query should reveal logically deleted christmas special product on SQL injection attack', () => {
>    88 |       cy.request("/rest/products/search?q='))--")
     89 |         .its('body')
     90 |         .then((sourceContent) => {
     91 |           cy.task<Product>('GetChristmasProduct').then((christmasProduct: Product) => {
```

---

### 779. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/search.spec.ts:91`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/search.spec.ts` line 91 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     88 |       cy.request("/rest/products/search?q='))--")
     89 |         .its('body')
     90 |         .then((sourceContent) => {
>    91 |           cy.task<Product>('GetChristmasProduct').then((christmasProduct: Product) => {
     92 |             let foundProduct = false
     93 | 
     94 |             sourceContent.data.forEach((product: Product) => {
```

---

### 780. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/search.spec.ts:106`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/search.spec.ts` line 106 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    103 |     })
    104 | 
    105 |     it('should be able to place Christmas product into shopping card by id', () => {
>   106 |       cy.request('/api/products')
    107 |         .its('body')
    108 |         .then((sourceContent) => {
    109 |           cy.task<Product>('GetChristmasProduct').then((christmasProduct: Product) => {
```

---

### 781. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/search.spec.ts:109`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/search.spec.ts` line 109 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    106 |       cy.request('/api/products')
    107 |         .its('body')
    108 |         .then((sourceContent) => {
>   109 |           cy.task<Product>('GetChristmasProduct').then((christmasProduct: Product) => {
    110 |             sourceContent.data.forEach((product: Product) => {
    111 |               if (product.name === christmasProduct.name) {
    112 |                 cy.window().then(async () => {
```

---

### 782. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/search.spec.ts:112`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/search.spec.ts` line 112 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    109 |           cy.task<Product>('GetChristmasProduct').then((christmasProduct: Product) => {
    110 |             sourceContent.data.forEach((product: Product) => {
    111 |               if (product.name === christmasProduct.name) {
>   112 |                 cy.window().then(async () => {
    113 |                   const response = await fetch(
    114 |                     `${Cypress.config('baseUrl')}/api/BasketItems/`,
    115 |                     {
```

---

### 783. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/totpSetup.spec.ts:27`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/totpSetup.spec.ts` line 27 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     24 |     it('should be possible to setup 2fa for a account without 2fa enabled', async () => {
     25 |       cy.visit('/#/privacy-security/two-factor-authentication')
     26 | 
>    27 |       cy.get('#initialToken')
     28 |         .should('have.attr', 'data-test-totp-secret')
     29 |         .then(($val) => {
     30 |           // console.log($val);
```

---

### 784. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/totpSetup.spec.ts:33`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/totpSetup.spec.ts` line 33 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     30 |           // console.log($val);
     31 |           cy.get('#currentPasswordSetup').type('K1f.....................')
     32 | 
>    33 |           cy.task<string>('GenerateAuthenticator', $val).then((secret: string) => {
     34 |             cy.get('#initialToken').type(secret)
     35 |             cy.get('#setupTwoFactorAuth').click()
     36 | 
```

---

### 785. 🟨 MEDIUM — Denial of service
**`test/cypress/e2e/trackOrder.spec.ts:5`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/e2e/trackOrder.spec.ts` line 5 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      2 |   describe('challenge "reflectedXssChallenge"', () => {
      3 |     // Cypress alert bug
      4 |     xit('Order Id should be susceptible to reflected XSS attacks', () => {
>     5 |       cy.task('isDocker').then((isDocker) => {
      6 |         if (!isDocker) {
      7 |           cy.on('uncaught:exception', (_err, _runnable) => {
      8 |             return false
```

---

### 786. 🟨 MEDIUM — Denial of service
**`test/cypress/support/commands.ts:6`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/support/commands.ts` line 6 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
      3 | Cypress.Commands.add(
      4 |   'expectChallengeSolved',
      5 |   (context: { challenge: string }) => {
>     6 |     cy.request({
      7 |       method: 'GET',
      8 |       url: '/api/Challenges/?name=' + context.challenge,
      9 |       timeout: 60000
```

---

### 787. 🟨 MEDIUM — Denial of service
**`test/cypress/support/commands.ts:15`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/support/commands.ts` line 15 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     12 | 
     13 |       if (!challenge.solved) {
     14 |         cy.wait(2000)
>    15 |         cy.request({
     16 |           method: 'GET',
     17 |           url: '/api/Challenges/?name=' + context.challenge,
     18 |           timeout: 60000
```

---

### 788. 🟨 MEDIUM — Denial of service
**`test/cypress/support/commands.ts:39`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/support/commands.ts` line 39 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     36 |     if (context.email.match(/\S+@\S+\.\S+/) != null) {
     37 |       cy.get('#email').type(context.email)
     38 |     } else {
>    39 |       cy.task<string>('GetFromConfig', 'application.domain').then(
     40 |         (appDomain: string) => {
     41 |           const email = context.email.concat('@', appDomain)
     42 |           cy.get('#email').type(email)
```

---

### 789. 🟨 MEDIUM — Denial of service
**`test/cypress/support/commands.ts:50`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/support/commands.ts` line 50 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     47 |     cy.get('#loginButton').click()
     48 |     if (context.totpSecret) {
     49 |       cy.location('hash').should('include', '/2fa/enter')
>    50 |       cy.task<string>('GenerateAuthenticator', context.totpSecret).then(
     51 |         (totpToken: string) => {
     52 |           cy.get('#totpToken').type(totpToken)
     53 |           cy.get('#totpSubmitButton').click()
```

---

### 790. 🟨 MEDIUM — Denial of service
**`test/cypress/support/commands.ts:71`** — Unhandled promise rejection

| Field | Value |
|---|---|
| **Vulnerability type** | **Denial of service** |
| **Check** | Unhandled promise rejection (PSA-JS-232, CWE-248, CWE-755) |
| **Severity / precision** | medium / medium |
| **Location** | `test/cypress/support/commands.ts` line 71 |
| **Finding** | Unhandled rejection [JS-232]: this promise chain has no .catch() and no rejection handler, so a rejection is unhandled and ends the Node.js process. |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     68 |   if (arr.length === 0) return
     69 |   const ret = cb(index, arr.shift());
     70 | 
>    71 |   ((ret && ret.chainerId) ? ret : cy.wrap(ret))
     72 |     .then((ret: boolean) => {
     73 |       if (!ret) return
     74 |       walkRecursivelyInArray(arr, cb, index + 1)
```

---

### 791. 🟨 MEDIUM — LLM agent security
**`routes/chat.ts:207`** — Unbounded AI consumption

| Field | Value |
|---|---|
| **Vulnerability type** | **LLM agent security** |
| **Check** | Unbounded AI consumption (PSA-JS-250, CWE-770, CWE-400) |
| **Severity / precision** | medium / medium |
| **Location** | `routes/chat.ts` line 207 |
| **Finding** | Unbounded AI consumption: this model call sets no output token limit (max_tokens, maxTokens, max_output_tokens), so one request can produce a very long, costly answer. Set max_tokens (maxTokens, max_output_tokens), trim or summarize the history and enforce a per-user quota. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    204 |       const result = streamText({
    205 |         model: provider(model),
    206 |         system: systemPrompt,
>   207 |         messages,
    208 |         tools: { ...chatTools },
    209 |         maxRetries: config.get<number>('application.chatBot.llmMaxRetries'),
    210 |         stopWhen: stepCountIs(10),
```

---

### 792. 🟨 MEDIUM — Information disclosure
**`server.ts:271`** — Directory listing exposed

| Field | Value |
|---|---|
| **Vulnerability type** | **Information disclosure** |
| **Check** | Directory listing exposed (PSA-JS-270, CWE-548, CWE-200) |
| **Severity / precision** | medium / medium |
| **Location** | `server.ts` line 271 |
| **Finding** | Directory listing is exposed to every client (serve-index). Serve only known files, or put an authentication middleware in front of the listing. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    268 |   }
    269 | 
    270 |   /* /infrastructure directory browsing */
>   271 |   app.use('/infrastructure', serveIndexMiddleware, serveIndex('infrastructure', { icons: true, view: 'details', filter: (filename) => filename !== 'README.md' }))
    272 |   app.use('/infrastructure', verify.accessControlChallenges())
    273 |   app.use('/infrastructure', (req: Request, res: Response, next: NextFunction) => {
    274 |     const filePath = path.resolve('infrastructure', path.normalize(req.path).replace(/^[\\/]+/, ''))
```

---

### 793. 🟨 MEDIUM — Information disclosure
**`server.ts:292`** — Directory listing exposed

| Field | Value |
|---|---|
| **Vulnerability type** | **Information disclosure** |
| **Check** | Directory listing exposed (PSA-JS-270, CWE-548, CWE-200) |
| **Severity / precision** | medium / medium |
| **Location** | `server.ts` line 292 |
| **Finding** | Directory listing is exposed to every client (serve-index). Serve only known files, or put an authentication middleware in front of the listing. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    289 | 
    290 |   // vuln-code-snippet start directoryListingChallenge accessLogDisclosureChallenge
    291 |   /* /ftp directory browsing and file download */ // vuln-code-snippet neutral-line directoryListingChallenge
>   292 |   app.use('/ftp', serveIndexMiddleware, serveIndex('ftp', { icons: true })) // vuln-code-snippet vuln-line directoryListingChallenge
    293 |   app.use('/ftp(?!/quarantine)/:file', servePublicFiles()) // vuln-code-snippet vuln-line directoryListingChallenge
    294 |   app.use('/ftp/quarantine/:file', serveQuarantineFiles()) // vuln-code-snippet neutral-line directoryListingChallenge
    295 | 
```

---

### 794. 🟨 MEDIUM — Information disclosure
**`server.ts:296`** — Directory listing exposed

| Field | Value |
|---|---|
| **Vulnerability type** | **Information disclosure** |
| **Check** | Directory listing exposed (PSA-JS-270, CWE-548, CWE-200) |
| **Severity / precision** | medium / medium |
| **Location** | `server.ts` line 296 |
| **Finding** | Directory listing is exposed to every client (serve-index). Serve only known files, or put an authentication middleware in front of the listing. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    293 |   app.use('/ftp(?!/quarantine)/:file', servePublicFiles()) // vuln-code-snippet vuln-line directoryListingChallenge
    294 |   app.use('/ftp/quarantine/:file', serveQuarantineFiles()) // vuln-code-snippet neutral-line directoryListingChallenge
    295 | 
>   296 |   app.use('/.well-known', serveIndexMiddleware, serveIndex('.well-known', { icons: true, view: 'details' }))
    297 |   app.use('/.well-known', express.static('.well-known'))
    298 | 
    299 |   /* /encryptionkeys directory browsing */
```

---

### 795. 🟨 MEDIUM — Information disclosure
**`server.ts:300`** — Directory listing exposed

| Field | Value |
|---|---|
| **Vulnerability type** | **Information disclosure** |
| **Check** | Directory listing exposed (PSA-JS-270, CWE-548, CWE-200) |
| **Severity / precision** | medium / medium |
| **Location** | `server.ts` line 300 |
| **Finding** | Directory listing is exposed to every client (serve-index). Serve only known files, or put an authentication middleware in front of the listing. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    297 |   app.use('/.well-known', express.static('.well-known'))
    298 | 
    299 |   /* /encryptionkeys directory browsing */
>   300 |   app.use('/encryptionkeys', serveIndexMiddleware, serveIndex('encryptionkeys', { icons: true, view: 'details' }))
    301 |   app.use('/encryptionkeys/:file', serveKeyFiles())
    302 | 
    303 |   /* /logs directory browsing */ // vuln-code-snippet neutral-line accessLogDisclosureChallenge
```

---

### 796. 🟨 MEDIUM — Information disclosure
**`server.ts:304`** — Directory listing exposed

| Field | Value |
|---|---|
| **Vulnerability type** | **Information disclosure** |
| **Check** | Directory listing exposed (PSA-JS-270, CWE-548, CWE-200) |
| **Severity / precision** | medium / medium |
| **Location** | `server.ts` line 304 |
| **Finding** | Directory listing is exposed to every client (serve-index). Serve only known files, or put an authentication middleware in front of the listing. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    301 |   app.use('/encryptionkeys/:file', serveKeyFiles())
    302 | 
    303 |   /* /logs directory browsing */ // vuln-code-snippet neutral-line accessLogDisclosureChallenge
>   304 |   app.use('/support/logs', serveIndexMiddleware, serveIndex('logs', { icons: true, view: 'details' })) // vuln-code-snippet vuln-line accessLogDisclosureChallenge
    305 |   app.use('/support/logs', verify.accessControlChallenges()) // vuln-code-snippet hide-line
    306 |   app.use('/support/logs/:file', serveLogFiles()) // vuln-code-snippet vuln-line accessLogDisclosureChallenge
    307 | 
```

---

### 797. 🟨 MEDIUM — Improper authentication
**`server.ts:376`** — Rate limiter keyed on a client-controlled header

| Field | Value |
|---|---|
| **Vulnerability type** | **Improper authentication** |
| **Check** | Rate limiter keyed on a client-controlled header (PSA-JS-271, CWE-348, CWE-307) |
| **Severity / precision** | medium / medium |
| **Location** | `server.ts` line 376 |
| **Finding** | The rate limit key is read from the client-controlled header "X-Forwarded-For", so the client can rotate it to bypass the limit. Key the limiter on req.ip (with trust proxy configured) or on a user id. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    373 |   app.use('/rest/user/reset-password', rateLimit({
    374 |     windowMs: 5 * 60 * 1000,
    375 |     max: 100,
>   376 |     keyGenerator ({ headers, ip }: { headers: any, ip: any }) { return headers['X-Forwarded-For'] ?? ip } // vuln-code-snippet vuln-line resetPasswordMortyChallenge
    377 |   }))
    378 |   // vuln-code-snippet end resetPasswordMortyChallenge
    379 | 
```

---

### 798. 🟨 MEDIUM — Cross-site scripting
**`data/static/codefixes/restfulXssChallenge_3.ts:48`** — Angular DomSanitizer bypass on a value that is not a constant

| Field | Value |
|---|---|
| **Vulnerability type** | **Cross-site scripting** |
| **Check** | Angular DomSanitizer bypass on a value that is not a constant (PSA-JS-272, CWE-79) |
| **Severity / precision** | medium / medium |
| **Location** | `data/static/codefixes/restfulXssChallenge_3.ts` line 48 |
| **Finding** | DomSanitizer.bypassSecurityTrustHtml() is called with a value that is not known to be safe, which disables Angular sanitization. Sanitize the value first or bind it as text. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     45 | 
     46 |   trustProductDescription (tableData: any[]) {
     47 |     tableData.forEach((product: any) => {
>    48 |       product.description = this.sanitizer.bypassSecurityTrustHtml(product.description)
     49 |     })
     50 |   }
```

---

### 799. 🟨 MEDIUM — Cross-site scripting
**`data/static/codefixes/restfulXssChallenge_4.ts:48`** — Angular DomSanitizer bypass on a value that is not a constant

| Field | Value |
|---|---|
| **Vulnerability type** | **Cross-site scripting** |
| **Check** | Angular DomSanitizer bypass on a value that is not a constant (PSA-JS-272, CWE-79) |
| **Severity / precision** | medium / medium |
| **Location** | `data/static/codefixes/restfulXssChallenge_4.ts` line 48 |
| **Finding** | DomSanitizer.bypassSecurityTrustScript() is called with a value that is not known to be safe, which disables Angular sanitization. Sanitize the value first or bind it as text. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     45 | 
     46 |   trustProductDescription (tableData: any[]) {
     47 |     for (let i = 0; i < tableData.length; i++) {
>    48 |       tableData[i].description = this.sanitizer.bypassSecurityTrustScript(tableData[i].description)
     49 |     }
     50 |   }
```

---

### 800. 🟨 MEDIUM — Cross-site scripting
**`frontend/src/app/about/about.component.ts:120`** — Angular DomSanitizer bypass on a value that is not a constant

| Field | Value |
|---|---|
| **Vulnerability type** | **Cross-site scripting** |
| **Check** | Angular DomSanitizer bypass on a value that is not a constant (PSA-JS-272, CWE-79) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/about/about.component.ts` line 120 |
| **Finding** | DomSanitizer.bypassSecurityTrustHtml() is called with a value that is not known to be safe, which disables Angular sanitization. Sanitize the value first or bind it as text. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    117 |           feedbacks[i].comment = `<figcaption><p class="feedback-comment">${
    118 |             feedbacks[i].comment
    119 |           }</p><div class="feedback-stars">(${this.stars[feedbacks[i].rating]})</div></figcaption>`
>   120 |           feedbacks[i].comment = this.sanitizer.bypassSecurityTrustHtml(
    121 |             feedbacks[i].comment
    122 |           )
    123 | 
```

---

### 801. 🟨 MEDIUM — Cross-site scripting
**`frontend/src/app/administration/administration.component.ts:74`** — Angular DomSanitizer bypass on a value that is not a constant

| Field | Value |
|---|---|
| **Vulnerability type** | **Cross-site scripting** |
| **Check** | Angular DomSanitizer bypass on a value that is not a constant (PSA-JS-272, CWE-79) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/administration/administration.component.ts` line 74 |
| **Finding** | DomSanitizer.bypassSecurityTrustHtml() is called with a value that is not known to be safe, which disables Angular sanitization. Sanitize the value first or bind it as text. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     71 |         this.userDataSource = users
     72 |         this.userDataSourceHidden = users
     73 |         for (const user of this.userDataSource) {
>    74 |           user.email = this.sanitizer.bypassSecurityTrustHtml(`<span class="${this.doesUserHaveAnActiveSession(user) ? 'confirmation' : 'error'}">${user.email}</span>`)
     75 |         }
     76 |         this.userDataSource = new MatTableDataSource(this.userDataSource)
     77 |         this.userDataSource.paginator = this.paginatorUsers
```

---

### 802. 🟨 MEDIUM — Cross-site scripting
**`frontend/src/app/administration/administration.component.ts:92`** — Angular DomSanitizer bypass on a value that is not a constant

| Field | Value |
|---|---|
| **Vulnerability type** | **Cross-site scripting** |
| **Check** | Angular DomSanitizer bypass on a value that is not a constant (PSA-JS-272, CWE-79) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/administration/administration.component.ts` line 92 |
| **Finding** | DomSanitizer.bypassSecurityTrustHtml() is called with a value that is not known to be safe, which disables Angular sanitization. Sanitize the value first or bind it as text. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     89 |       next: (feedbacks) => {
     90 |         this.feedbackDataSource = feedbacks
     91 |         for (const feedback of this.feedbackDataSource) {
>    92 |           feedback.comment = this.sanitizer.bypassSecurityTrustHtml(feedback.comment)
     93 |         }
     94 |         this.feedbackDataSource = new MatTableDataSource(this.feedbackDataSource)
     95 |         this.feedbackDataSource.paginator = this.paginatorFeedb
```

---

### 803. 🟨 MEDIUM — Cross-site scripting
**`frontend/src/app/data-export/data-export.component.ts:58`** — Angular DomSanitizer bypass on a value that is not a constant

| Field | Value |
|---|---|
| **Vulnerability type** | **Cross-site scripting** |
| **Check** | Angular DomSanitizer bypass on a value that is not a constant (PSA-JS-272, CWE-79) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/data-export/data-export.component.ts` line 58 |
| **Finding** | DomSanitizer.bypassSecurityTrustHtml() is called with a value that is not known to be safe, which disables Angular sanitization. Sanitize the value first or bind it as text. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     55 | 
     56 |   getNewCaptcha () {
     57 |     this.imageCaptchaService.getCaptcha().subscribe((data: any) => {
>    58 |       this.captcha = this.sanitizer.bypassSecurityTrustHtml(data.image)
     59 |     })
     60 |   }
     61 | 
```

---

### 804. 🟨 MEDIUM — Cross-site scripting
**`frontend/src/app/last-login-ip/last-login-ip.component.ts:40`** — Angular DomSanitizer bypass on a value that is not a constant

| Field | Value |
|---|---|
| **Vulnerability type** | **Cross-site scripting** |
| **Check** | Angular DomSanitizer bypass on a value that is not a constant (PSA-JS-272, CWE-79) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/last-login-ip/last-login-ip.component.ts` line 40 |
| **Finding** | DomSanitizer.bypassSecurityTrustHtml() is called with a value that is not known to be safe, which disables Angular sanitization. Sanitize the value first or bind it as text. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     37 |       payload = jwtDecode(token)
     38 |       if (payload.data.lastLoginIp) {
     39 | 
>    40 |         this.lastLoginIp = this.sanitizer.bypassSecurityTrustHtml(`<small>${payload.data.lastLoginIp}</small>`)
     41 |       }
     42 |     }
     43 |   }
```

---

### 805. 🟨 MEDIUM — Cross-site scripting
**`frontend/src/app/score-board/score-board.component.ts:103`** — Angular DomSanitizer bypass on a value that is not a constant

| Field | Value |
|---|---|
| **Vulnerability type** | **Cross-site scripting** |
| **Check** | Angular DomSanitizer bypass on a value that is not a constant (PSA-JS-272, CWE-79) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/score-board/score-board.component.ts` line 103 |
| **Finding** | DomSanitizer.bypassSecurityTrustHtml() is called with a value that is not known to be safe, which disables Angular sanitization. Sanitize the value first or bind it as text. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    100 |           hintsAvailable: hints.filter((hint) => hint.ChallengeId === challenge.id).length,
    101 |           tagList: challenge.tags ? challenge.tags.split(',').map((tag) => tag.trim()) : [],
    102 |           originalDescription: challenge.description as string,
>   103 |           description: this.sanitizer.bypassSecurityTrustHtml(challenge.description as string)
    104 |         }
    105 |       })
    106 | 
```

---

### 806. 🟨 MEDIUM — Cross-site scripting
**`frontend/src/app/search-result/search-result.component.ts:113`** — Angular DomSanitizer bypass on a value that is not a constant

| Field | Value |
|---|---|
| **Vulnerability type** | **Cross-site scripting** |
| **Check** | Angular DomSanitizer bypass on a value that is not a constant (PSA-JS-272, CWE-79) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/search-result/search-result.component.ts` line 113 |
| **Finding** | DomSanitizer.bypassSecurityTrustHtml() is called with a value that is not known to be safe, which disables Angular sanitization. Sanitize the value first or bind it as text. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
    110 | 
    111 |   trustProductDescription (tableData: any[]) { // vuln-code-snippet neutral-line restfulXssChallenge
    112 |     for (let i = 0; i < tableData.length; i++) { // vuln-code-snippet neutral-line restfulXssChallenge
>   113 |       tableData[i].description = this.sanitizer.bypassSecurityTrustHtml(tableData[i].description) // vuln-code-snippet vuln-line restfulXssChallenge
    114 |     } // vuln-code-snippet neutral-line restfulXssChallenge
    115 |   } // vuln-code-snippet neutral-line restfulXssChallenge
    116 | 
```

---

### 807. 🟨 MEDIUM — Cross-site scripting
**`frontend/src/app/track-result/track-result.component.ts:49`** — Angular DomSanitizer bypass on a value that is not a constant

| Field | Value |
|---|---|
| **Vulnerability type** | **Cross-site scripting** |
| **Check** | Angular DomSanitizer bypass on a value that is not a constant (PSA-JS-272, CWE-79) |
| **Severity / precision** | medium / medium |
| **Location** | `frontend/src/app/track-result/track-result.component.ts` line 49 |
| **Finding** | DomSanitizer.bypassSecurityTrustHtml() is called with a value that is not known to be safe, which disables Angular sanitization. Sanitize the value first or bind it as text. |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     46 |     this.orderId = this.route.snapshot.queryParams.id
     47 |     this.trackOrderService.find(this.orderId).subscribe((results) => {
     48 | 
>    49 |       this.results.orderNo = this.sanitizer.bypassSecurityTrustHtml(`<code>${results.data[0].orderId}</code>`)
     50 |       this.results.email = results.data[0].email
     51 |       this.results.totalPrice = results.data[0].totalPrice
     52 |       this.results.products = results.data[0].products
```

---

### 808. 🟦 LOW — Container and infrastructure configuration
**`Dockerfile:23`** — Container base image not pinned

| Field | Value |
|---|---|
| **Vulnerability type** | **Container and infrastructure configuration** |
| **Check** | Container base image not pinned (PSA-FILE-002, CWE-1357) |
| **Severity / precision** | low / high |
| **Location** | `Dockerfile` line 23 |
| **Finding** | Unpinned container image: base image 'gcr.io/distroless/nodejs24-debian13' is not pinned to a version. Pin a version tag or a digest (@sha256:...). |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
     20 | RUN npm install -g @cyclonedx/cyclonedx-npm@$CYCLONEDX_NPM_VERSION
     21 | RUN npm run sbom
     22 | 
>    23 | FROM gcr.io/distroless/nodejs24-debian13
     24 | ARG BUILD_DATE
     25 | ARG VCS_REF
     26 | LABEL maintainer="Bjoern Kimminich <bjoern.kimminich@owasp.org>" \
```

---

### 809. 🟦 LOW — Container and infrastructure configuration
**`test/smoke/Dockerfile:1`** — Container base image not pinned

| Field | Value |
|---|---|
| **Vulnerability type** | **Container and infrastructure configuration** |
| **Check** | Container base image not pinned (PSA-FILE-002, CWE-1357) |
| **Severity / precision** | low / high |
| **Location** | `test/smoke/Dockerfile` line 1 |
| **Finding** | Unpinned container image: base image 'alpine' is not pinned to a version. Pin a version tag or a digest (@sha256:...). |
| **Note** | in a test file |
| **Agent verdict** | not reviewed (query engine result only) |

**Code at the finding**
```text
>     1 | FROM alpine
      2 | 
      3 | RUN apk add curl
      4 | 
```

---
