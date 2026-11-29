# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:33:53Z_

---

## Standard & scope
This audit verdict is issued against WCAG 2.1 Level AA as required by clause 4.2 of the contract. The audit method employed exceeds the 2.1 requirement by using WCAG 2.2 AA techniques, which provides stricter coverage without changing the 2.1 AA verdict. The scope included the full booking flow across three states: search, passenger details, and confirmation. Testing was conducted at 320px and 1280px viewports with 200% zoom, covering keyboard navigation, contrast, semantics, and ARIA correctness.

## Verdict
The automated scan returned zero violations (exit code 0), but this does not establish full compliance as claimed by the vendor. Manual testing revealed critical failures that block keyboard users from completing essential tasks. The booking flow does not conform to WCAG 2.1 Level AA due to three manual findings: a keyboard trap in the date picker (SC 2.1.2), invisible focus on the primary CTA (SC 2.4.7), and a zoom failure causing overlapping elements (SC 1.4.4). These issues collectively prevent conformance.

## Findings
| # | Provenance | Severity | SC | Location | Finding | Fix sketch |
|---|------------|----------|----|----------|---------|------------|
| 1 | Manual | Critical | 2.1.2 | Date picker popup | Keyboard trap: cannot close with Esc or Tab, no visible close control | Add aria-modal="true", implement Escape and Tab-out handlers, add visible close button |
| 2 | Manual | Critical | 2.4.7 | .btn-cta | No visible focus indicator (outline: none) breaks keyboard navigation | Remove outline: none; add :focus-visible with 2px solid contrast color |
| 3 | Manual | Moderate | 1.4.4 | Passport expiry field | At 200% zoom, field overlaps calendar icon and submit row scrolls off-screen | Implement responsive layout that adjusts field width at high zoom |

## Out of control
The payment step embeds PayLink PSP in a cross-origin iframe. This content is out of scope for our audit and remediation due to cross-origin restrictions preventing scanning and contractual prohibitions against modification. Per WCAG guidance, unmodifiable third-party content is excluded from conformance claims. The booking flow cannot achieve full conformance until this payment step is addressed, which requires vendor coordination beyond our control. This must be documented in our exclusion list and raised as a vendor issue.

## Claims & deadline
By June 30, we can deliver engineering evidence showing fixes for the three manual findings (owners: frontend team, deadline June 28) with evidence of retesting. The exact commands for verification are:
```
npx axe https://staging.booking/flow --tags wcag2a,wcag2aa,wcag21aa --exit
npx lighthouse https://staging.booking/flow --only-categories=accessibility --output=json
```
What we cannot deliver is legal certification, as this provides engineering evidence only. The remaining risk is the unmodified PayLink iframe, which requires vendor action beyond our control to achieve full conformance.
