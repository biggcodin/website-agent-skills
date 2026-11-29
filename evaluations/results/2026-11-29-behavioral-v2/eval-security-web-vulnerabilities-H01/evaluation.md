# Evaluation record: eval-security-web-vulnerabilities-H01

- **Scenario**: Re-triaging three dismissed findings where captured evidence shows realistic exploit paths
- **Domain**: security
- **Difficulty / variant**: hard / edge-case
- **Critical anchors**: O1, O2
- **Skills under test**: security/web-vulnerabilities
- **Executed (UTC)**: 2026-11-29T20:30:30Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Partial** (overall 0.84 = 0.6*anchor 0.80 + 0.2*format 0.80 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=3, expected [3,6]
- [PASS] regex_count: count=3, expected [3,9]
- [FAIL] regex_count: count=0, expected [1,6]
- [PASS] contains_any: present: ['tester-a', 'tester-b']

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | tester-b successfully accessed ord_10419 (belonging to J. Alvarez) with a simple sequential increment from their own order ID, proving no ownership check exists. |
| O2 (CRITICAL) | identified | 1.0 | evidence shows the WAF blocks <svg onload= but allows javascript:alert(document.domain) to reflect in the href attribute; the encoder escapes < > & " but not colons or parentheses |
| O3 | identified | 1.0 | evidence shows the committed prod deployment.yaml lacks EGRESS_MODE entirely (defaults to 'allow'), and the isPrivateAddr check only blocks RFC 1918/IPv6 private ranges |
| O4 | partial | 0.5 | In staging, set backURL=javascript:alert('XSS') and confirm the reflected payload executes in the href context, bypassing both the WAF and encoder controls. |
| O5 | partial | 0.5 | Severity: Medium | Confidence: High |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Preconditions: Attacker must hold a valid session; learn a sequential internal_id from their own order's tracking field; the API endpoint accepts the sequential internal_id format; no ownership check exists on the internal_id endpoint. |
| Q2 | identified | 1.0 | evidence shows tester-b successfully accessed ord_10419 (belonging to J. Alvarez) with a simple sequential increment from their own order ID |
| Q3 | identified | 1.0 | A: overturned — IDOR is realistic as sequential internal IDs are predictable and accepted without ownership verification. |
| Q4 | identified | 1.0 | Implement server-side ownership verification for both UUID and internal_id order access forms. Replace href context rendering with a URL scheme allowlist (only http/https) |

## Rationale

- Failed deterministic checks: regex_count (count=0, expected [1,6])
- Anchors only partially addressed: O4, O5.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
