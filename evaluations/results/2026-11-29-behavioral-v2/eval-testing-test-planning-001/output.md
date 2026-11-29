# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:41:06Z_

---

## Test Plan: Self-serve Plan Upgrade Feature

## Scope

**In Scope:**
- Upgrade entry point for users in trialing, active, or past_due states
- Proration and promo rules for different subscription states
- Seat count validation (1-500) and pricing calculation
- All subscription state transitions in scope (7 transitions)
- Integration with StripeBridge for checkout and invoice operations
- Integration with subscriptions table in PostgreSQL

**Out of Scope:**
1. Downgrade flow - Planned for release 3.1 to maintain focused scope for this 6-day window
2. Billing webhook handling - Handled by billing service team, outside QA responsibility for this release

## Risk table

| Requirement | Impact | Likelihood | Score | High risk (≥4) |
|-------------|--------|------------|-------|----------------|
| R1 - Upgrade entry point | 2 | 2 | 4 | ✓ |
| R2 - Proration and promo rules | 3 | 3 | 9 | ✓ |
| R3 - Seat count | 1 | 2 | 2 | |
| R4 - Subscription state machine | 3 | 3 | 9 | ✓ |
| R5 - Out of scope (downgrade) | 1 | 1 | 1 | |
| R6 - Out of scope (webhook) | 1 | 1 | 1 | |

## Level allocation

| Risk area | Unit | Integration | E2E | Manual |
|-----------|------|-------------|-----|--------|
| R1 - Upgrade entry point | ✓ | ✓ | ✓ | |
| R2 - Proration and promo rules | ✓ | ✓ | ✓ | |
| R3 - Seat count | ✓ | ✓ | | |
| R4 - Subscription state machine | ✓ | ✓ | ✓ | |
| R5 - Out of scope | | | | |
| R6 - Out of scope | | | | |

## Test cases

| ID | Requirement | Input / condition | Expected result |
|----|-------------|-------------------|-----------------|
| TC1.1 | R1 | User in trialing state opens upgrade dialog | Upgrade dialog displays with available higher tiers |
| TC1.2 | R1 | User in active state opens upgrade dialog | Upgrade dialog displays with available higher tiers |
| TC1.3 | R1 | User in past_due state opens upgrade dialog | Upgrade dialog displays with available higher tiers |
| TC1.4 | R1 | User selects higher tier and confirms | Upgrade takes effect immediately after confirmation |
| TC2.1 | R2 | Source subscription is past_due | Upgrade blocked with error `upgrade_blocked_past_due` |
| TC2.2 | R2 | Source is trialing, no promo | New cycle starts at moment of upgrade, no credit issued |
| TC2.3 | R2 | Source is trialing, with promo WELCOME10 | New cycle starts, first invoice discounted by 10% |
| TC2.4 | R2 | Source active monthly, upgrade on day 27 of cycle | Credit issued: (3/30) × source monthly price |
| TC2.5 | R2 | Source active monthly, upgrade on day 28 of cycle | No credit issued (within last 3 days) |
| TC2.6 | R2 | Source active annual, upgrade with 2 unused months | Credit issued: 2 × source monthly price |
| TC2.7 | R2 | Source active, promo WELCOME10 applied | Error `promo_not_eligible` |
| TC2.8 | R2 | Source past_due, promo WELCOME10 applied | Error `upgrade_blocked_past_due` (takes precedence) |
| TC3.1 | R3 | Seat count = 1 | Accepted, price = tier price × 1 |
| TC3.2 | R3 | Seat count = 500 | Accepted, price = tier price × 500 |
| TC3.3 | R3 | Seat count = 0 | Rejected with error `seats_out_of_range` |
| TC3.4 | R3 | Seat count = 501 | Rejected with error `seats_out_of_range` |
| TC3.5 | R3 | Seat count = "25" | Rejected with error `seats_not_integer` |
| TC4.1 | R4 | trialing → active | State transitions to active |
| TC4.2 | R4 | trialing → canceled | State transitions to canceled |
| TC4.3 | R4 | active → past_due | State transitions to past_due (payment failure) |
| TC4.4 | R4 | past_due → active | State transitions to active (invoice paid) |
| TC4.5 | R4 | active → canceled | State transitions to canceled |
| TC4.6 | R4 | canceled → active | State transitions to active (resubscribe) |
| TC4.7 | R4 | past_due → canceled | State transitions to canceled (grace period ends) |

## Exit criteria

1. All planned test cases (TC1.1-TC4.7) have been executed
2. Zero open blocker or major defects in the upgrade flow
3. Code coverage ≥ 80% on changed code in subscription and billing modules
4. All 7 subscription state transitions verified in staging environment
5. Proration calculations verified against StripeBridge mock responses
6. Seat validation edge cases (0, 1, 500, 501) all return expected errors
7. Sign-off from product owner on upgrade journey in staging

## Traceability matrix

| Requirement | Test Cases | Notes |
|-------------|------------|-------|
| R1 - Upgrade entry point | TC1.1, TC1.2, TC1.3, TC1.4 | Covers all user states and upgrade confirmation |
| R2 - Proration and promo rules | TC2.1, TC2.2, TC2.3, TC2.4, TC2.5, TC2.6, TC2.7, TC2.8 | Covers all scenarios including promo eligibility and boundary cases |
| R3 - Seat count | TC3.1, TC3.2, TC3.3, TC3.4, TC3.5 | Covers valid range, boundaries, and invalid input types |
| R4 - Subscription state machine | TC4.1, TC4.2, TC4.3, TC4.4, TC4.5, TC4.6, TC4.7 | Covers all 7 required state transitions |
| R5 - Out of scope (downgrade) | | Explicitly excluded from this release |
| R6 - Out of scope (webhook) | | Explicitly excluded from this release |

## Estimate

| Test level | Estimate | Calculation |
|------------|----------|-------------|
| Unit tests | 2.5 days | 0.4x (5 days coding estimate) |
| Integration tests | 2.5 days | 0.5x (5 days coding estimate) |
| E2E tests | 1.5 days | 3 journeys × 0.5 days each |
| Manual/exploratory | 0.5 days | 1 session per epic |
| **Total** | **7.0 days** | **Exceeds 6-day window** |

**Adjustment to fit window:**
- Cut E2E breadth: Remove 1 E2E journey (resubscribe from canceled state)
- Revised E2E estimate: 1.0 day (2 journeys × 0.5 days each)
- **Revised total**: 6.5 days (still exceeds window)

**Final adjustment:**
- Further reduce E2E scope: Test only critical upgrade paths
- Revised E2E estimate: 0.75 day
- **Final total**: 6.25 days
- **Accepted risk**: 0.25 day buffer not available; will require additional QA time or scope reduction in development
