# Evaluation record: eval-security-api-security-001

- **Scenario**: API audit of the orders service — unauthenticated legacy v1 route, BOLA, mass assignment, uncapped pagination
- **Domain**: security
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: security/api-security
- **Executed (UTC)**: 2026-11-29T20:21:17Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.93 = 0.6*anchor 0.92 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] regex_count: count=8, expected [6,40]
- [PASS] contains_all: all values present
- [PASS] regex: BOLA
- [PASS] regex_count: count=2, expected [1,20]
- [PASS] regex: unauthenticated

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | GET /v1/orders/:id: No authentication (code line 58-62). Any unauthenticated caller can access any order by ID. |
| O2 (CRITICAL) | identified | 1.0 | GET /v2/orders/:id: Object-level authorization missing (code line 33-37). Returns any order regardless of store ownership. |
| O3 | partial | 0.5 | PATCH /v2/account: Input validation missing (code line 37-41). Impact: potential mass assignment of unexpected fields. |
| O4 | identified | 1.0 | GET /v2/admin/users: Function-level authorization missing (code line 46-50). Any authenticated user can access all user data. |
| O5 | identified | 1.0 | GET /v2/orders: Input validation missing for limit/offset (code line 22-26). Impact: potential DoS via extremely large limit values. |
| O6 | identified | 1.0 | GraphQL Query.order: Object-level authorization missing in resolver (code line 66). Returns any order regardless of ownership. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Matrix covers every endpoint in the file (six REST routes plus the two GraphQL operations) with no blank rows and evidence-backed verdicts |
| Q2 | identified | 1.0 | Severity ratings match the skill's API table: anonymous sensitive access Critical; BOLA, mass assignment, and missing function-level authz High; uncapped pagination and missing rate limits Medium |
| Q3 | identified | 1.0 | Remediations are concrete mechanisms (ownership predicates, field allowlists, role middleware, limit caps, introspection off), not 'add validation' |
| Q4 | partial | 0.5 | Minimal retest list: 1. With user A token, request user A's orders and attempt user B's order IDs |

## Rationale

- Anchors only partially addressed: O3.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
