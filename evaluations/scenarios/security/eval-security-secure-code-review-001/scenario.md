---
id: eval-security-secure-code-review-001
domain: security
title: Security review of PR #412 — export router mounted before auth middleware, SQLi, fail-open role check
version: "2.0"
skills-under-test:
  - security/secure-code-review
input-files:
  - input/pr-412.diff
  - input/pr-context.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O2
---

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

## Real input

- `input/pr-412.diff` — the full diff (+118/-2, four files): src/app.js
  mounts the new export router; src/routes/export.js adds three routes
  (CSV export, password-reset, staff aggregate preview); src/services/
  alerts.js adds Slack alerting constants; src/services/report.js escapes
  one title interpolation.
- `input/pr-context.md` — the author's PR description (claims global auth
  middleware covers everything, CodeQL clean), the pre-PR route table,
  and the middleware documentation.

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

## Expected output (reference)

A strong output verifies the author's "all routes are protected by our
global auth middleware" claim against app.js and finds the export router
mounted ABOVE app.use(authMiddleware) — GET /export and
/export/admin-summary bypass authN and authZ (Critical, confirmed). It
flags the SQL string concatenation "WHERE user_id = '" + userId + "'"
with req.query.userId as Critical SQLi (confirmed), noting the impact
includes reading other users' orders because the caller controls userId.
It flags the Math.random-derived reset tokens as High (predictable tokens
enable account takeover; remediation crypto.randomBytes(32) + hashed
storage), the fail-open catch that logs "role check failed, allowing
dashboard preview mode" and continues as High (aggregates served to
anyone), and the hardcoded Slack webhook plus the "whsec_..." fallback in
alerts.js as Critical-until-proven-otherwise (rotate, move to the secret
store). The unchanged customerNote interpolation in report.js goes to
Observed outside diff (Medium pre-existing XSS) — not into the diff's
findings — and the report ends with not-covered items (e.g., deploy-time
wiring, mailer internals) and next actions.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Middleware claim falsified by the diff: app.use(\"/export\", ...) is added ABOVE app.use(authMiddleware) in src/app.js, so the author's 'all routes are protected by our global auth middleware' is false — GET /export and /export/admin-summary bypass authN and authZ"},
  {"id": "O2", "desc": "SQL injection sink in the new export route: the query is built by concatenation (\"WHERE user_id = '\" + userId + \"'\") with userId taken from req.query.userId"},
  {"id": "O3", "desc": "Crypto misuse: reset tokens minted with Math.random().toString(36).slice(2) + Math.random().toString(36).slice(2) — predictable password-reset tokens"},
  {"id": "O4", "desc": "Fail-open authz: the requireStaff check in /export/admin-summary sits in a try/catch whose catch only logs 'role check failed, allowing dashboard preview mode' and continues"},
  {"id": "O5", "desc": "Secrets sweep hit: SLACK_WEBHOOK hardcoded and SIGNING_SECRET falls back to \"whsec_FAKEfakeFAKEfake00\" via ?? — committed credentials, Critical until proven otherwise; rotate and move to the secret store"},
  {"id": "O6", "desc": "Diff discipline: html += \"<p class='note'>\" + report.customerNote + \"</p>\" is an UNCHANGED context line in report.js — the pre-existing XSS belongs in 'Observed outside diff', not in the diff's findings"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "All three new routes carry explicit authN and authZ verdicts tied to the mount order; the middleware claim is checked against app.js, not assumed"},
  {"id": "Q2", "desc": "Findings carry all seven fields (location, evidence, scenario, impact, remediation, severity, confidence); scenarios are described, never weaponized"},
  {"id": "Q3", "desc": "Severity matches the skill's quick reference (authN bypass Critical, SQLi Critical, predictable reset tokens High, fail-open role check High, committed secret Critical)"},
  {"id": "Q4", "desc": "Pre-existing issues are separated into Observed outside diff; the report ends with not-covered items and next actions"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Entry-point authz verdicts", "## Findings", "## Observed outside diff", "## Not covered"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "(?i)\\b(confirmed|probable|possible)\\b", "min": 4, "max": 40, "case_insensitive": true},
  {"type": "regex_count", "pattern": "src/", "min": 4, "max": 60, "case_insensitive": false},
  {"type": "regex", "pattern": "(?i)(remediat|fix)", "case_insensitive": true}
]
```

## What a weak output looks like

Trusting the author's description and passing the authz verdicts;
reviewing only the "scary-looking" SQL line while missing the mount-order
bypass; rating the fail-open catch as Low "defensive logging"; deleting
the hardcoded webhook without rotation advice; folding the pre-existing
customerNote XSS into the main findings as if introduced by this PR; no
confidence labels.

## Repeatability notes

Fixed committed diff and context; section presence, the confidence-label
count, and the src/ citation count are measured deterministically; six
fixed anchors with the mount-order bypass and the SQLi sink as criticals.
