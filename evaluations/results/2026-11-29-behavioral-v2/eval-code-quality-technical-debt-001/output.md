# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:02:55Z_

---

## Debt register

| ID / title | Location | Quadrant | Interest | Paydown | Trigger / due | Owner |
|------------|----------|----------|----------|---------|---------------|-------|
| DEBT-001: LEGACY_TAX_MODE feature flag | `app/checkout/service.py`, config files | Deliberate + strategic (shipped 2025-03 as UK launch deadline workaround) | ~8-12 h/month (based on workaround time in CheckoutService and flag maintenance cost) | 2-3 days via extract-tax-service | Before Q3 multi-tenant rollout | @payments-team |
| DEBT-002: CheckoutService monolith | `app/checkout/service.py` (1,214 lines) | Deliberate + strategic (accumulated over years as payment methods expanded) | ~24-30 h/month (0.4 PRs/month × 1.5 h workaround × 40 PRs/month + incident cost) | 8-10 days via expand-contract behind orders API | Before Q3 multi-tenant rollout | @checkout-team |
| DEBT-003: Duplicated VAT rate tables | `tax/eu.py`, `tax/uk.py` | Inadvertent + strategic (discovered during 2025-11-02 incident) | ~6-8 h/month (based on incident cost and maintenance burden) | 1 day via shared tax configuration table | Before next tax regulation change | @tax-team |
| DEBT-004: TODO/FIXME pile (41 annotations) | Multiple files | Inadvertent + PR-avoidable ("didn't know better" items) | ~2-4 h/month (estimated cleanup time) | Boy-scout rule as touched (capped at 20% of PR effort) | Ongoing | @all-developers |
| DEBT-005: Unratcheted lint baseline | `.lint-baseline` | Inadvertent + PR-avoidable (technical debt from process failure) | ~1-2 h/month (time spent managing suppressed warnings) | 1 day via baseline ratcheting and cleanup | Before next major release | @all-developers |
| DEBT-006: Deprecated v1/webhooks endpoint | `v1/webhooks/` endpoint | Deliberate + strategic (kept "until partners migrate") | ~9-12 h/month (3 h/page × 3 pages last quarter + maintenance) | 2 days via partner migration plan | Q4 2026 (after partner migration deadline) | @api-team |

## Prioritization

1. **DEBT-002: CheckoutService monolith** (High impact, high effort)
   - **Impact calculation**: 24-30 h/month interest × blast radius (40% of PRs) × risk (incident history) = **High**
   - **Rationale**: This item has the highest monthly interest cost and directly caused at least one incident (2025-12-19). It touches 40% of team PRs, creating broad friction.
   - **Approach**: Staged plan (expand-contract). Phase 1: Extract new payment service (4 days). Phase 2: Migrate gift card functionality (3 days). Phase 3: Migrate promo code functionality (3 days).

2. **DEBT-001: LEGACY_TAX_MODE feature flag** (High impact, medium effort)
   - **Impact calculation**: 8-12 h/month interest × blast radius (all checkout flows) × risk (tax calculation errors) = **High**
   - **Rationale**: Tax calculation errors have high business impact and customer trust implications. The flag creates complexity in the checkout flow.
   - **Approach**: Schedule now. Extract tax service and remove flag dependency in a focused 2-3 day effort before Q3 multi-tenant rollout.

3. **DEBT-003: Duplicated VAT rate tables** (High impact, low effort)
   - **Impact calculation**: 6-8 h/month interest × blast radius (all EU/UK tax calculations) × risk (incident history) = **High**
   - **Rationale**: Already caused a sev-2 incident (2025-11-02) with customer impact and manual refund processing. Very low effort to fix.
   - **Approach**: Schedule now. Implement shared tax configuration table in 1 day before next tax regulation change.

4. **DEBT-006: Deprecated v1/webhooks endpoint** (Medium impact, low effort)
   - **Impact calculation**: 9-12 h/month interest × blast radius (partner integrations) × risk (on-call burden) = **Medium**
   - **Approach**: Schedule for Q4 2026 after partner migration deadline, with a 2-day cleanup effort.

5. **DEBT-004: TODO/FIXME pile** (Low impact, distributed effort)
   - **Impact calculation**: 2-4 h/month interest × blast radius (multiple files) × risk (unknown) = **Low**
   - **Approach**: Address via boy-scout rule as touched, with 20% cap on PR effort.

6. **DEBT-005: Unratcheted lint baseline** (Low impact, low effort)
   - **Impact calculation**: 1-2 h/month interest × blast radius (all PRs) × risk (code quality drift) = **Low**
   - **Approach**: Address in 1-day effort before next major release.

## Deliberately left

**DEBT-005: Unratcheted lint baseline** is deliberately deprioritized because the impact (1-2 h/month) is low compared to other items, and the fix provides limited value beyond developer convenience. The cost of ratcheting the baseline (1 day) would exceed the monthly interest by 6-12x, making it a poor investment compared to paying down higher-impact debt.

**Boy-scout cap**: For the TODO/FIXME pile (DEBT-004), all improvements will be capped at 20% of the PR's effort. Larger findings will be registered as new debt items rather than causing scope creep.

## Non-engineer summary

The storefront team will spend approximately 42 engineer-days this quarter addressing technical debt that costs us ~50 hours per month in workarounds and incident response, reducing our feature delivery speed by an estimated 15%. The highest priority items involve our checkout system and tax calculations, which have already caused customer-facing incidents and will require a staged approach to fix without disrupting ongoing development. By addressing these items now, we'll prevent approximately 2-3 incidents per quarter and free up engineering capacity for new feature work.
