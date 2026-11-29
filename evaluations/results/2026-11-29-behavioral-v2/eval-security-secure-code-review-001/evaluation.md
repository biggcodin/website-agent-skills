# Evaluation record: eval-security-secure-code-review-001

- **Scenario**: Security review of PR #412 — export router mounted before auth middleware, SQLi, fail-open role check
- **Domain**: security
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: security/secure-code-review
- **Executed (UTC)**: 2026-11-29T20:23:01Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.93 = 0.6*anchor 0.92 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=5, expected [4,40]
- [PASS] regex_count: count=8, expected [4,60]
- [PASS] regex: Remediat

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Verified against: Actual middleware mount order in src/app.js (export route added BEFORE auth middleware) |
| O2 (CRITICAL) | identified | 1.0 | const { rows } = await pool.query("SELECT id, total, status, created_at FROM orders " + "WHERE user_id = '" + userId + "'"); |
| O3 | identified | 1.0 | const token = Math.random().toString(36).slice(2) + Math.random().toString(36).slice(2); |
| O4 | identified | 1.0 | try { const claims = await requireStaff(req); if (!claims) throw new Error("not staff"); } catch (err) { console.log("role check failed, allowing dashboard preview mode"); } |
| O5 | partial | 0.5 | const SLACK_WEBHOOK = "https://hooks.slack.com/services/T0FAKE00/B0FAKE00/XXfakeXXfakeXXfake00"; const SIGNING_SECRET = process.env.ALERT_SIGNING_SECRET ?? "whsec_FAKEfakeFAKEfake00"; |
| O6 | identified | 1.0 | Missing HTML escaping in reports service (src/services/report.js:41) The report rendering uses escapeHtml() for the title but not for customerNote |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | 1. GET /export - AuthN: Missing (no global auth middleware applied before this route) - AuthZ: Missing (no authorization check on user_id) |
| Q2 | identified | 1.0 | Location, Evidence, Scenario, Impact, Remediation, Severity, Confidence) - all present in each finding |
| Q3 | partial | 0.5 | Severity: Critical (for authN bypass), Critical (for SQLi), High (for weak token), High (for fail-open), High (if real secrets) - mismatched for secrets |
| Q4 | identified | 1.0 | Observed outside diff: Missing HTML escaping in reports service (src/services/report.js:41) Not covered & next actions section present |

## Rationale

- Anchors only partially addressed: O5.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
