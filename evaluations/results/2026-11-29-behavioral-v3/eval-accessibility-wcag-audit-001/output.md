# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T21:34:21Z_

---

## Scope & method
Audited URL: https://staging.example.com/checkout  
Interactive states: address step, payment step with triggered card error, review modal open  
Viewports: 320 px and 1280 px; zoom 200%  
Scanners: axe-core 4.9, Lighthouse 12  
Manual passes: keyboard navigation, contrast testing, semantics/screen reader review, name/role/value verification  
Verdict method: Automated findings triaged and manually confirmed; manual pass carries conformance verdict

## Findings

| # | Severity | SC | Location | Finding | Evidence | Fix sketch |
|---|----------|----|----------|---------|----------|------------|
| 1 | Critical | 1.3.1 | #card-number | Form element lacks accessible label | Manual verification | Add <label> with htmlFor or aria-label |
| 2 | Serious | 1.4.3 | .promo-banner | Color contrast ratio below threshold (3.1:1) | Automated scan, manual verification | Increase text or background color saturation |
| 3 | Serious | 3.3.1 | Payment step | Card validation errors not announced to screen readers | Manual verification | Add aria-live region with error messages |
| 4 | Serious | 2.4.3 | Payment step | "Place order" button lacks visible focus indicator | Manual verification (K1) | Add CSS outline or equivalent |
| 5 | Serious | 2.1.1 | Review modal | Keyboard trap: no escape mechanism | Manual verification (K2) | Implement Esc key handler and tabbable close button |
| 6 | Moderate | 2.4.3 | Address step | Tab order jumps to newsletter signup | Manual verification (K3) | Remove inappropriate tabindex from signup block |
| 7 | Minor | 4.1.1 | #edit | Duplicate ID on multiple buttons | Automated scan | Add unique IDs to each button |

## Dispositions
- color-contrast (automated): Confirmed - manually verified at 3.1:1
- label (automated): Confirmed - manual pass verified no label exists
- aria-input-field-name (automated): Needs review lead - requires manual verification of #delivery-date
- duplicate-id-active (automated): Advisory - best practice only, not AA conformance failure
- Lighthouse "Links do not have discernible name": Confirmed - manual pass verified cart icon lacks accessible name

## Retest plan
Automated re-run commands:
```bash
npx axe https://staging.example.com/checkout --tags wcag2a,wcag2aa,wcag21aa,wcag22aa --exit
npx lighthouse https://staging.example.com/checkout --only-categories=accessibility --output=json --output-path=./a11y-lh.json --chrome-flags="--headless=new"
```

Manual re-verification:
- Critical #1: Verify card number has label (Owner: Frontend)
- Serious #2: Re-measure promo-banner contrast (Owner: Design)
- Serious #3: Test screen reader announces card errors (Owner: QA)
- Serious #4: Verify button shows focus when tabbed (Owner: Frontend)
- Serious #5: Test modal can be closed via keyboard (Owner: QA)
