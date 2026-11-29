# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:40:51Z_

---

## DoD gates
- [ ] Unit + integration tests written and green on the PR.
- [ ] Critical journeys covered; E2E smoke green (< 5 min subset).
- [ ] Code review approved (see `code-review`).
- [ ] No new blocker/major defects open.
- [ ] Docs, flags, or migration notes updated when the change needs them.

## Triage matrix
| Ticket | Severity | Priority | Action |
|---|---|---|---|
| BUG-1183 | S2 major | P2 (this release) | Fix in current sprint |
| BUG-1207 | S4 cosmetic | P3 (backlog) | Batched, opportunistic fix |
| BUG-1211 | S1 blocker | P1 (now) | Hotfix, drop other work |
| BUG-1215 | S2 major | P2 (this release) | Fix in current sprint |

Severity is set by QA/engineering based on technical impact. Priority is set by product with severity as input. All new defects get both assigned within one business day.

## Metrics
- Escaped defect rate: 22/87 = 25.3% (target: <10% and falling) - Current rate indicates significant escapes to production
- Flake rate: 9/300 = 3% (target: <1% for smoke, <2% overall) - Exceeds target, contributing to unreliable testing
- Mean time to triage: 6 days (target: <1 day) - Far exceeds target, causing delays in defect handling

Decision: Retire "test cases executed" and "tests written per sprint" metrics as they reward volume rather than predict escapes.

## Environments
| Environment | Purpose | Data policy | Refresh |
|---|---|---|---|
| Local/CI | Fast feedback | Synthetic, seeded | Every run |
| Staging | Release gate | Anonymized prod-like | Weekly |
| Pre-prod | Migrations, perf | Prod-shaped volume | Per release |
| Production | Truth + monitors | Real; synthetics read-only | Continuous |

## Pyramid
Current: 25% unit / 30% integration / 45% E2E
Target: 70% unit / 20% integration / 10% E2E

Corrective actions:
1. Push E2E coverage down to integration level for the 35% excess E2E tests
2. Budget refactor time to increase unit test coverage from 25% to 70%

## Exploratory charter
Explore checkout flow with mobile devices and network throttling to discover payment processing vulnerabilities. Timebox: 90 minutes.
