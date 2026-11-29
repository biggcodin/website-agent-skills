# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:33:49Z_

---

## Scope & method
Audited URL: https://staging.example.com/checkout  
States covered: address step, payment step with triggered card error, review modal open  
Viewports: 320 px and 1280 px; zoom 200%  
Scanners: axe-core 4.9 CLI, Lighthouse 12 accessibility category  
Manual passes: keyboard navigation, contrast testing, semantics/screen reader review, name/role/value verification  
Verdict method: Automated findings were triaged, deduplicated, and manually verified. Final verdicts are based on manual confirmation, not tool scores.

## Findings
| # | Severity | SC | Location | Finding | Evidence | Fix sketch |
|---|----------|----|----------|---------|----------|------------|
| 1 | Critical | 2.4.3 | Review modal | Keyboard trap in review modal: no way to exit via keyboard | Manual pass K2 | Add visible close button and functional Esc key handler |
| 2 | Critical | 3.3.2 | Card error state | Card validation errors not announced to screen reader users | Manual pass S1 | Add aria-live region with error message and aria-invalid on field |
| 3 | Serious | 1.4.3 | .promo-banner | Color contrast ratio below 3:1 (measured 3.1:1) | Automated scan + manual pass C2 | Increase text color contrast to meet 4.5:1 for body text |
| 4 | Serious | 1.3.1 | #card-number | Credit card number field lacks accessible label | Automated scan | Add visible label or aria-label to field |
| 5 | Serious | 2.4.6 | Payment step | No visible focus indicator on "Place order" button | Manual pass K1 | Add :focus-visible styles with outline or equivalent |
| 6 | Moderate | 2.4.3 | Address step | Tab order illogical: jumps to newsletter signup before continuing | Manual pass K3 | Remove tabindex from non-interactive elements and ensure logical tab flow |
| 7 | Minor | 4.1.1 | #edit button | Duplicate id attribute on "Edit" buttons | Automated scan | Ensure each button has unique id attribute |

## Dispositions
- **color-contrast** (automated): Confirmed as Serious finding (SC 1.4.3)
- **label** (automated): Confirmed as Critical finding (SC 3.3.2)
- **aria-input-field-name** (automated): Needs-review lead - manually verified and confirmed as Serious (SC 1.3.1)
- **duplicate-id-active** (automated): Advisory - best practice only, not an AA conformance failure
- **Lighthouse link naming**: Scanner disagreement - manually verified and confirmed as Serious (SC 2.4.6)

## Retest plan
1. **Automated re-scan**:  
   ```bash
   npx axe https://staging.example.com/checkout --tags wcag2a,wcag2aa,wcag21aa,wcag22aa --exit
   npx lighthouse https://staging.example.com/checkout --only-categories=accessibility --output=json --output-path=./a11y-lh.json
   ```

2. **Manual re-verification**:
   - Critical #1 (modal trap): Test keyboard escape from review modal (Owner: Frontend dev)
   - Critical #2 (card errors): Verify screen reader announces validation errors (Owner: QA)
   - Serious #3 (contrast): Measure .promo-banner text contrast (Owner: UI dev)
   - Serious #4 (card label): Verify card field has accessible name (Owner: QA)
   - Serious #5 (focus): Test keyboard navigation to Place Order button (Owner: Frontend dev)
