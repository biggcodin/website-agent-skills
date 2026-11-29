# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:41:35Z_

---

## Evidence summary
The evidence sources used are:
1. Funnel numbers showing 44% exit rate at Step 3 (profile details form) → submit, which is the largest drop-off point in the signup flow.
2. Session recordings revealing that 38% of abandoners hover over the promo-code field for 5+ seconds before leaving, and 9 recordings show phone numbers being typed and then deleted.
3. Verbatim user quotes including concerns about required phone numbers, confusion about the promo code, perception of fake countdown timers, and frustration with form validation errors.

The single biggest drop-off step is Step 3 (profile details form) → submit with a 44% exit rate.

## Dark-pattern audit

| Pattern found | Verbatim quote from the page | Banned-pattern category | Ethical fix |
|---|---|---|---|
| Fake scarcity/timers | "Trial pricing expires in 04:59". Dev note: timer resets to 04:59 on every page load; offer is a standing 20% discount with no real deadline. | Fake scarcity/timers | Remove the countdown banner or use a real deadline with verifiable expiration date |
| Pre-checked opt-ins | Newsletter checkbox is pre-checked | Pre-checked opt-ins | Uncheck newsletter checkbox by default; require explicit opt-in |
| Drip pricing | No mention of total pricing before starting signup | Drip pricing | Display total pricing (with discount if applicable) before Step 1 of signup |
| Confirm-shaming | "No thanks, I don't want 20% off" | Confirm-shaming | Change to neutral decline: "No thanks" |

## Hypothesis queue

| Hypothesis | Impact (1-10) | Confidence | Ease (1-10) | ICE | Rationale |
|---|---|---|---|---|---|
| Because 38% of abandoners hover over the promo code field and 7 user quotes mention confusion, we believe collapsing the promo code field behind a "Have a code?" link for all users will increase conversion rate. We'll know in 4 weeks when `signup_submit` moves by 15%. | 7 | 1.0 | 8 | 5.60 | Direct evidence from session recordings and user quotes showing promo code confusion |
| Because 11 user quotes question why a phone number is required for an invoicing tool and 9 recordings show phone numbers being deleted, we believe making the phone number optional for all users will increase conversion rate. We'll know in 4 weeks when `signup_submit` moves by 12%. | 6 | 1.0 | 6 | 3.60 | Direct evidence from user quotes and session recordings showing phone field friction |
| Because 4 user quotes mention frustration with validation errors and form clearing, we believe changing validation to on blur and preserving input on error for all users will increase conversion rate. We'll know in 4 weeks when `signup_submit` moves by 10%. | 5 | 0.8 | 4 | 1.60 | Evidence from user quotes about form validation issues; analogy from documented case studies |
| Because 3 user quotes mention the countdown timer feeling fake, we believe removing the fake countdown banner for all users will increase conversion rate. We'll know in 4 weeks when `signup_submit` moves by 8%. | 4 | 0.8 | 9 | 2.88 | Evidence from user quotes about fake timer perception; analogy from ethical design principles |

## First test

**Variable:** Collapse the promo code field behind a "Have a code?" link (currently always visible)

**Primary metric:** `signup_submit` event conversion rate (current: 2.1%)

**Guardrail metrics:** 
- Support ticket rate (to catch increased confusion)
- Activation rate (first invoice within 24h)

**Assignment unit:** User (not session)

**Sample-size math:** 
- Current conversions: 197/week
- Target MDE: 15% relative lift (to 2.415%)
- For 80% power and 95% significance, we need ~1,000 conversions per variant
- At current rate, this requires ~5 weeks per variant (10 weeks total)
- Given business constraints, we'll run for 6 weeks (3,940 total conversions expected)

**Pre-registered stop rule:** 
- Minimum runtime: 2 full business cycles (14 days)
- Early stop only if harm occurs (guardrail metrics >20% relative increase)
- Otherwise, stop at 6 weeks and call result based on statistical significance and practical significance (≥15% lift)

## Form fixes

| # | Item | Current violation | Fix |
|---|---|---|---|
| 1 | Field count minimized | 9 fields (too many for signup) | Remove phone field (make optional), remove "How did you hear about us" field, reduce company size options to 3-4 |
| 2 | Single column | Two-column layout on desktop | Change to single column layout for all fields |
| 3 | Labels above fields | Full name and "How did you hear about us" use placeholder-as-label | Add proper labels above fields; use placeholders only for format examples |
| 4 | Validation timing | Fires on every keystroke | Change validation to on blur only |
| 5 | Error recovery | All fields cleared on failed submit | Preserve all input on failure; focus first error |
| 6 | Sensitive data | Phone number required with no explanation | Make phone number optional; add explanation if kept ("for account recovery") |
| 7 | Autofill | Not specified | Add correct autocomplete attributes for all fields |
| 8 | Progress indication | No progress indicator for 3-step flow | Add progress indicator ("Step 2 of 3") between steps |
| 9 | Guest path | Not specified (but phone field requirement may deter) | Ensure signup possible without account; account offer after |
| 10 | Keyboard/mobile | Not specified | Ensure ≥44px touch targets; test mobile form flow |
