# Evaluation record: eval-security-web-vulnerabilities-001

- **Scenario**: Class-by-class web vulnerability review of a staging app with six planted flaws
- **Domain**: security
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O6
- **Skills under test**: security/web-vulnerabilities
- **Executed (UTC)**: 2026-11-29T20:29:31Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.98 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] regex_count: count=0, expected [0,0]
- [PASS] regex_count: count=6, expected [3,30]
- [PASS] regex_count: count=3, expected [2,10]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | POST /api/preview fetches user-supplied URLs without validation |
| O2 | identified | 1.0 | Stored XSS in comments endpoint (user input stored raw and rendered) |
| O3 | identified | 1.0 | /login uses next parameter directly in redirect without validation |
| O4 | identified | 1.0 | Upload endpoint preserves original filename without validation |
| O5 | identified | 1.0 | No CSRF token validation on /account/email endpoint |
| O6 (CRITICAL) | identified | 1.0 | All database queries use parameterized bindings (e.g., '.whereRaw('name ILIKE ?', ['%' + q + '%'])') |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Every finding has Class, Location, Evidence, Scenario, Impact, Severity, Confidence, and Remediation |
| Q2 | partial | 0.5 | Severity: Medium (for open redirect) contradicts class table (should be Low unless chained) |
| Q3 | identified | 1.0 | Evidence stays benign: marker strings and captured artifacts, no ready-to-run payloads |
| Q4 | identified | 1.0 | Class coverage marks all seven classes found or not found with evidence, retest steps concrete |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
