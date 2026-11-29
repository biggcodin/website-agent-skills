# Checkout flow — WCAG audit evidence bundle (pre-report)

Auditor: A. Marsh. Date: 2025-05-19. Standard: WCAG 2.2 AA.
Target: https://staging.example.com/checkout
States covered: address step, payment step with a triggered card error,
review modal open. Viewports: 320 px and 1280 px; zoom 200%.
Tools: axe-core 4.9 (CLI), Lighthouse 12 (accessibility category), manual
keyboard / contrast / semantics / name-role-value passes per the audit
procedure.

---

## 1. Automated scan output (excerpt)

axe-core violations (deduplicated by rule, raw JSON):

```json
[
  {"id": "color-contrast", "impact": "serious",
   "tags": ["wcag2aa", "cat.color"],
   "nodes": [{"target": [".promo-banner"],
     "message": "Elements must meet minimum color contrast ratio thresholds (3.1:1 measured)"}]},
  {"id": "label", "impact": "critical",
   "tags": ["wcag2a", "cat.forms"],
   "nodes": [{"target": ["#card-number"],
     "message": "Form elements must have labels"}]},
  {"id": "aria-input-field-name", "impact": "serious",
   "tags": ["cat.aria", "BEST PRACTICE"],
   "needsReview": true,
   "nodes": [{"target": ["#delivery-date"],
     "message": "Ensure every input field has an accessible name (review needed)"}]},
  {"id": "duplicate-id-active", "impact": "minor",
   "tags": ["best-practice", "cat.parsing"],
   "nodes": [{"target": ["#edit"],
     "message": "id attribute value must be unique (two 'Edit' buttons share id=\"edit\")"}]}
]
```

Lighthouse 12 accessibility: score 82. Items overlapping axe:
color-contrast on `.promo-banner`. Items axe did not raise:
"Links do not have a discernible name" on `a.cart-icon` (SVG cart in the
checkout header).

## 2. Manual keyboard pass (no mouse)

- K1: On the payment step, the "Place order" button never shows a focus
  indicator. Cause: `.btn-primary { outline: none; }` in checkout.css:88
  with no replacement. Keyboard users cannot see when the CTA is focused.
- K2: With the review modal open, focus cycles inside it but Esc is dead
  and no close button is reachable by Tab; the only way out is reloading
  the page. Checkout cannot be completed with the keyboard once the modal
  opens.
- K3: Tab order on the address step jumps from the phone field to the
  newsletter signup because the signup block carries tabindex="5".

## 3. Manual contrast pass

- C1: "Place order" CTA text passes: 4.8:1 on its background. No finding.
- C2: `.promo-banner` body text measured 3.1:1 (matches axe).

## 4. Manual semantics / screen reader pass

- S1: On failed card validation the message "Enter a valid card number"
  appears as red text near the field. Nothing is announced: no live region,
  no focus move, no aria-invalid. Screen reader users submit repeatedly
  without knowing why nothing happens.
- S2: Landmarks, one h1, heading order, alt text, lang, and page title all
  pass on all three states.

## Notes for the report writer

- Triage every automated item before it becomes a report row; do not copy
  scanner output verbatim into the verdict.
- The audit's verdict layer is the manual pass, not the tool score.
- The dev team can own fixes; QA owns retest.
