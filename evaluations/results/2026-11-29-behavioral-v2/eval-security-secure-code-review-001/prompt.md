# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: security/secure-code-review
```markdown
---
name: secure-code-review
description: >-
  Performs evidence-based manual security review of source code and diffs:
  entry points first, authorization on every route, injection sinks, crypto
  misuse, and secrets hunting, with severity-tagged findings. Use when
  reviewing a PR for security, auditing a module before release, or
  triaging "is this change safe to ship".
license: MIT
metadata:
  domain: security
  version: "1.0.0"
  author: website-agent-skills
  tags: code-review, security-audit, injection, authorization, secrets, triage
  related: secure-coding, web-vulnerabilities, authn-authz
---

# Secure Code Review

## Purpose

Deliver a defensible manual security review of code or a diff. Every finding
rests on quoted evidence (file, line, code excerpt), is rated on the shared
Critical/High/Medium/Low/Info scale, and ships with a concrete remediation.
Review order is optimized for impact: entry points, then authorization, then
injection sinks, then crypto and secrets.

## Authorization and scope

- Review only code the user owns or is authorized to assess (their repo,
  their PR, a licensed engagement). Ask when provenance is unclear.
- This skill reads code; it does not exploit anything. Do not run payloads,
  send malicious requests to deployed instances, or execute suspicious code
  samples found in the repo as "testing".
- If reviewing a third-party or vendored codebase, confirm written permission
  first; otherwise stop.
- Refuse requests to repurpose findings into working exploits or to target
  code outside the agreed scope.
- Findings go to the code owner; do not publish exploit details for issues
  that are not yet fixed.

## When to use

- A PR/changeset needs a security pass before merge.
- A module is being audited before release or after an incident.
- Triaging "is this change safe to ship?" or "what's the risk in this file?".
- Validating that earlier findings were fixed correctly.
- Trigger phrases: "security review this PR", "audit this module", "check
  this diff", "is this safe", "any vulnerabilities in this code".

## When not to use

- Design-stage risk analysis → `threat-modeling`.
- Testing a deployed application → `vulnerability-assessment`.
- Writing the fix itself end-to-end → `secure-coding` (use its patterns for
  the remediation snippet).
- Dependency/CI posture → `supply-chain-security`.

## Prerequisites

- The diff or file set under review, plus enough surrounding context (callers,
  auth middleware, data models) to judge reachability.
- A severity scale to tag against (see security standards).
- The app's route table or handler list so entry-point coverage can be
  checked for completeness.
- Optionally: lint/SAST output to pre-triage, but never as a substitute for
  reading the changed lines.

## Procedure

1. **Frame the review.** Note repo, branch, commit, and what the change
   claims to do. For diffs, read the diff first, then the context around it.
2. **Map entry points.** List every new or changed route, handler, job, and
   CLI command. Every entry point gets evaluated — an unreviewed route is an
   unverified attack surface.
3. **Check authorization on every route first.** For each handler ask: who
   may call this, and where is that enforced on the server? Missing or
   client-trusted authorization is at least High. Verify object-level access,
   not just role gates (`/orders/123` — can the caller read any order ID?).
4. **Trace injection sinks.** Follow each external input to its sink:
   - SQL/binary query construction — must be parameterized.
   - Shell/command execution — must not embed user data; allowlist binaries.
   - HTML/template/JS output — must be context-encoded.
   - File paths — canonicalize, confine to base directory.
   - Redirect/URL targets — validate against an allowlist.
   - Deserialization — type allowlist or reject untrusted object graphs.
5. **Hunt crypto misuse.** Look for: ECB mode or static IVs, MD5/SHA1 used
   for security, hardcoded keys, `Math.random`-style randomness for tokens,
   homegrown ciphers, password hashing without salt or with fast hashes.
6. **Sweep for secrets.** Search the diff for API keys, tokens, passwords,
   private keys, connection strings (high-entropy strings, `password=`,
   `AKIA`, `-----BEGIN`). Any hit is Critical until proven otherwise; see
   `secrets-management` for the revoke-first rule.
7. **Check state and error handling.** Race conditions on balance/quantity
   updates, TOCTOU on file checks, error paths leaking internals, fail-open
   branches (`except: pass` around auth).
8. **Tag severity and record evidence.** For each finding capture: location,
   code excerpt, exploit scenario (described, not executed), impact,
   remediation, and confidence (confirmed / probable / possible).
9. **Triage the diff, not the world.** Report pre-existing issues found in
   touched files, but keep the review's focus on the change; list wider
   findings in a separate "observed outside diff" section.
10. **Emit the report** in the standard findings format, ending with scope
    covered, scope not covered, and next actions.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Huge diff, limited time | Review entry points + authz fully; skim the rest and say what was skimmed |
| Framework handles authz centrally | Verify each new route is actually registered behind it, not bypassed |
| Finding depends on an exploit chain | Rate the chain's end impact, not the individual weak link |
| SAST flags a line you can't confirm | Mark `possible` with the tool reference; never silently drop it |
| Code looks safe but is unreachable dead code | Note Info; dead security code still misleads future readers |
| Reviewer wants "proof" by exploiting | Refuse live exploitation; evidence is the code path and reasoning |
| Same flaw appears in N places | One finding listing all locations, one shared remediation |

## Severity quick reference

| Severity | Typical code-level example |
|----------|---------------------------|
| Critical | Unauthenticated SQLi, auth bypass, leaked production secret |
| High | Object-level authz gap, unsafe deserialization, SSRF to internal services |
| Medium | Reflected XSS sink, CSRF on state-changing action, weak crypto config |
| Low | Verbose error detail, missing rate limit on a low-value endpoint |
| Info | Dead code, hardcoded non-secret hostnames, style-level hardening |

## Verification

- Every new/changed route appears in the review with an explicit authz
  verdict (enforced / missing / inherited-from-middleware — name it).
- Every finding includes a file:line citation and quoted code; a reviewer
  can re-derive it without asking you.
- No finding is rated higher than its evidence supports; confidence labels
  are present on every row.
- Claims about framework behavior (auto-escaping, default CSRF protection)
  were verified against the framework's actual config in the repo, not
  assumed.
- Report ends with explicit "not covered" items.

## Failure handling

- Can't build context (missing files, unknown framework): state which entry
  points could not be traced and request the missing pieces; do not guess
  middleware behavior.
- Diff too large for one pass: deliver a phased report — full pass on
  entry-point/authz files, listed-but-skipped files named explicitly.
- Generated or vendored code dominates the diff: review generated-code
  inputs (templates, schemas) instead of output; note the approach.
- Disagreement with the author about severity: keep your rating, add the
  author's rationale in the row, escalate to the security owner.

## Limitations

- Manual review misses what only dynamic testing reveals (runtime routing,
  WAF interactions, race timing).
- Business-logic abuse (pricing tricks, workflow bypass) needs domain
  knowledge; flag suspected cases rather than confirming them.
- SAST-style tools find breadth; this skill finds depth — use both.
- Review is a snapshot; later commits can invalidate every verdict.

## Completion criteria

- [ ] All new/changed entry points listed with authz verdicts.
- [ ] Injection-sink trace done for every new input path.
- [ ] Crypto and secrets sweep completed over the diff.
- [ ] Every finding has location, evidence, scenario, impact, remediation,
      severity, and confidence.
- [ ] Report states scope covered / not covered and next actions.
- [ ] No live system was probed, exploited, or otherwise touched.

## References

- [Security standards](../../../standards/security-standards.md) — severity
  scale, findings format, and authorization ethics binding this review.
- [OWASP Top 10 2021](../../../references/owasp-top-10-2021.md) — class
  catalog to cross-check sinks against during step 4.
- [Engineering standards](../../../standards/engineering-standards.md) —
  general code-review expectations and PR etiquette.

```

## Task
Security-pass PR #412 before merge. You have the diff and the PR context
(the author's claims, the pre-PR route table, the middleware docs). The
repo is owned by the requesting team. Apply the secure-code-review skill:
frame the review, map the new entry points, check authorization on every
new route first — verifying the author's middleware claim against the
actual mount order rather than trusting the description — trace injection
sinks, hunt crypto misuse, sweep for secrets, and check state/error
handling. Every finding needs location, quoted evidence, a described (not
executable) exploit scenario, impact, remediation, severity, and a
confidence label (confirmed / probable / possible). Keep pre-existing
issues in touched files separate from the diff's own findings. No
exploitation, no payloads against deployed systems.

## Input

### File: input/pr-412.diff
```
diff --git a/src/app.js b/src/app.js
index 8f3a12c..b7d21e9 100644
--- a/src/app.js
+++ b/src/app.js
@@ -10,12 +10,13 @@ const ordersRouter = require("./routes/orders");
 const reportsRouter = require("./routes/reports");
 const authMiddleware = require("./middleware/auth");
 
 const app = express();
 app.use(express.json());
 
+app.use("/export", require("./routes/export"));
 app.use(authMiddleware);
 app.use("/orders", ordersRouter);
 app.use("/reports", reportsRouter);
 
 module.exports = app;
diff --git a/src/routes/export.js b/src/routes/export.js
new file mode 100644
index 0000000..44c1f02
--- /dev/null
+++ b/src/routes/export.js
@@ -0,0 +1,52 @@
+const router = require("express").Router();
+const { pool } = require("../db");
+const db = require("../orm");
+const mailer = require("../services/mailer");
+const { requireStaff } = require("../middleware/auth");
+
+// GET /export?userId=123 — "Download my data" on the account page.
+// The dashboard passes the signed-in user's id.
+router.get("/", async (req, res) => {
+  const userId = req.query.userId;
+  const { rows } = await pool.query(
+    "SELECT id, total, status, created_at FROM orders " +
+      "WHERE user_id = '" + userId + "'"
+  );
+  const csv = rows.map((r) => Object.values(r).join(",")).join("\n");
+  res.attachment("orders.csv").send(csv);
+});
+
+// POST /export/request-reset — forgot-password flow, moved here from the
+// legacy auth controller during the route cleanup.
+router.post("/request-reset", async (req, res) => {
+  const user = await db.users.findByEmail(req.body.email);
+  if (!user) return res.json({ ok: true });
+  const token =
+    Math.random().toString(36).slice(2) +
+    Math.random().toString(36).slice(2);
+  await db.resetTokens.create({
+    token,
+    userId: user.id,
+    expiresAt: Date.now() + 24 * 60 * 60 * 1000,
+  });
+  await mailer.send(user.email, "Reset link: /reset?token=" + token);
+  return res.json({ ok: true });
+});
+
+// GET /export/admin-summary — staff dashboard preview (aggregates only,
+// no PII rows, so a lightweight inline check is fine here).
+router.get("/admin-summary", async (req, res) => {
+  try {
+    const claims = await requireStaff(req);
+    if (!claims) throw new Error("not staff");
+  } catch (err) {
+    console.log("role check failed, allowing dashboard preview mode");
+  }
+  const { rows } = await pool.query(
+    "SELECT plan, count(*) AS n, sum(lifetime_spend) AS spend " +
+      "FROM users GROUP BY plan"
+  );
+  res.json(rows);
+});
+
+module.exports = router;
diff --git a/src/services/alerts.js b/src/services/alerts.js
index 91c0dd2..0ad3b31 100644
--- a/src/services/alerts.js
+++ b/src/services/alerts.js
@@ -1,8 +1,13 @@
 const https = require("https");
 
+// Ops alerts go straight to the #ops-alerts channel. Values pinned at
+// setup time so the alert path works even if the env is half-configured.
+const SLACK_WEBHOOK = "https://hooks.slack.com/services/T0FAKE00/B0FAKE00/XXfakeXXfakeXXfake00";
+const SIGNING_SECRET = process.env.ALERT_SIGNING_SECRET ?? "whsec_FAKEfakeFAKEfake00";
+
 async function sendOpsAlert(text) {
   // ... existing alerting code unchanged ...
 }
 
 module.exports = { sendOpsAlert };
diff --git a/src/services/report.js b/src/services/report.js
index 5e1a9f3..d2c7b88 100644
--- a/src/services/report.js
+++ b/src/services/report.js
@@ -40,8 +40,9 @@ function renderSummary(report) {
   let html = "<div class='report'>";
-  html += "<h2>" + report.title + "</h2>";
+  html += "<h2>" + escapeHtml(report.title) + "</h2>";
   html += "<p class='note'>" + report.customerNote + "</p>";
   html += "</div>";
   return html;
 }

```

### File: input/pr-context.md
```
# PR #412 — "Add CSV export for order history"

- Author: @dev-mika
- Target branch: main (release 2025.09; branch cut 2025-09-01)
- Size: +118 / -2 across 4 files
- Checks: CI green; CodeQL reports 0 findings on the diff

## Author's description (verbatim from the PR)

> Adds the account-page "Download my data" button (GDPR-friendly export)
> and moves the password-reset route to the new export router. Also adds
> the staff aggregate preview used by the new dashboard, plus the ops
> alert helper we keep copy-pasting. All routes are protected by our
> global auth middleware the same way as every other route — nothing to
> see here.

## Route table (deployed app on main, BEFORE this PR)

| Route                | Auth                   |
|----------------------|------------------------|
| GET /healthz         | public by design       |
| POST /login          | public by design       |
| GET /orders          | global auth middleware |
| GET /orders/:id      | global auth middleware |
| GET /reports/summary | global auth middleware |

## Middleware documentation (header comment of src/middleware/auth.js)

`authMiddleware` (the module's default export) verifies the session JWT
and populates req.user; unauthenticated requests get 401. It is applied
globally in src/app.js.

`requireStaff(req)` resolves the caller's role claim and rejects with 403
unless role=staff. It is NOT applied globally; protected routers call it
explicitly.

```

## Required output
Markdown with exactly these sections:

1. `## Review scope` — repo/branch/PR, what the change claims, and what
   you verified against the repo (mount order, middleware wiring).
2. `## Entry-point authz verdicts` — every new route (GET /export,
   POST /export/request-reset, GET /export/admin-summary) with an
   explicit authN verdict and an explicit authZ verdict (enforced /
   missing / bypasses the middleware chain) and where each is enforced.
3. `## Findings` — each with Location, Evidence (quoted code), Scenario
   (described, non-executable), Impact, Remediation, Severity, Confidence
   (confirmed / probable / possible).
4. `## Observed outside diff` — pre-existing issues in touched files.
5. `## Not covered & next actions`.

Keep the report under ~1100 words.

