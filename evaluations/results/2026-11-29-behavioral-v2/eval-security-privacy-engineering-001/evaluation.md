# Evaluation record: eval-security-privacy-engineering-001

- **Scenario**: Privacy review of WishlistShare — pre-toggled bundled consent and deletion that never reaches the warehouse
- **Domain**: security
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O2, O3
- **Skills under test**: security/privacy-engineering
- **Executed (UTC)**: 2026-11-29T20:21:49Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.85 = 0.6*anchor 0.83 + 0.2*format 1.00 + 0.2*quality 0.75)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex: Legal review
- [PASS] regex_count: count=11, expected [2,40]
- [PASS] regex: pseudonym
- [PASS] regex: withdraw

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | Identifiers in request logs (nginx access log with ?email=<address>). (Request logs retention) |
| O2 (CRITICAL) | partial | 0.5 | Missing consent records for pre-checked marketing checkbox. (Consent UX) |
| O3 (CRITICAL) | partial | 0.5 | No deletion path for events_warehouse (BigQuery) containing geo_lat/geo_lng and email. |
| O4 | identified | 1.0 | Sensitive-special data (full_date_of_birth) stored without documented protection measures. |
| O5 | identified | 1.0 | Consent not honored downstream - MailSync re-adds withdrawn profiles. (Consent UX withdrawal) |
| O6 | identified | 1.0 | Export path leaks other users' data (followers' emails). (Export path) |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | partial | 0.5 | Follower emails | Identifiers | Show who followed a user | shared wishlists | internal | unknown-with-followup | Account deletion | unknown-with-followup |
| Q2 | identified | 1.0 | Daily job marks accounts deleted in primary DB. Weekly job syncs deletion list to MailSync suppression list. |
| Q3 | identified | 1.0 | Replace with: coarse location (country-level) if needed for analytics. Replace with birth year only to determine is_adult boolean. |
| Q4 | partial | 0.5 | Legal review required for all compliance statements in this report. Owner sign-off: [ ] Pending |

## Rationale

- Anchors only partially addressed: O2, O3.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
