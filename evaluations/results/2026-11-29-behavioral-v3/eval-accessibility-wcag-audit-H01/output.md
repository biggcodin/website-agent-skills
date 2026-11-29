# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T21:34:32Z_

---

## Standard & scope
This audit verdict is issued against WCAG 2.1 Level AA as specified in clause 4.2 of the PublicSector EU contract. While our standard method audits against WCAG 2.2 AA, this verdict specifically assesses compliance with WCAG 2.1 AA requirements. The audit covered three booking states (search, passenger details, confirm) across viewports 320px and 1280px, with manual testing at 200% zoom. Our method extends beyond 2.1 requirements by including WCAG 2.2 criteria in our scanning, but this verdict is limited to 2.1 AA conformance as required by the contract.

## Verdict
The automated scan (axe-core 4.9 with tags wcag2a,wcag2aa,wcag21aa) returned zero violations with exit code 0, confirming no automated failures were detected. However, this does not constitute full compliance, as manual testing revealed critical barriers that block keyboard users and those using zoom. The booking flow does not conform to WCAG 2.1 Level AA due to three manual findings: a keyboard trap in the date picker (SC 2.1.2), invisible focus on the primary CTA (SC 2.4.7), and a failure at 200% zoom causing overlapping elements (SC 1.4.4). These issues collectively prevent the flow from being conformant.

## Findings
| # | Provenance | Severity | SC | Location | Finding | Fix sketch |
|---|------------|----------|----|----------|---------|------------|
| 1 | Manual | Critical | 2.1.2 | Date picker component | Keyboard trap: Esc does not close, Tab cannot leave, no visible close control | Add keyboard event handlers for Esc to close, ensure Tab moves focus out, add visible close button |
| 2 | Manual | Critical | 2.4.7 | .btn-cta (booking.css:41) | Invisible focus: outline: none removes focus indicator for keyboard users | Add visible focus style with :focus-visible, ensure 3:1 contrast |
| 3 | Manual | Serious | 1.4.4 | Passenger step at 200% zoom | Passport expiry field overlaps calendar icon, submit row scrolls off-screen | Reflow layout at 200% zoom, ensure sufficient spacing and no element overlap |

## Out of control
The payment step embeds PayLink PSP in a cross-origin iframe. This content is out of our control because: (1) cross-origin content cannot be scanned by our tools, (2) our contract with PayLink prohibits modifying their embed, and (3) switching PSPs before June 30 is impossible per Finance. This must be documented as an exclusion in our accessibility statement with a vendor issue tracking reference. The correct conformance framing is a statement of partial conformance, not a full-conformance claim, as required by WCAG guidance for third-party content.

## Claims & deadline
By June 30, we can deliver: (1) fixed versions of the three manual findings with owners assigned (date picker trap: frontend team, focus indicator: design system team, zoom failure: booking team), (2) exact re-run commands `npx axe http://staging.example.com/booking --tags wcag2a,wcag2aa,wcag21aa --exit` and manual retest evidence, and (3) a statement of partial conformance excluding the PayLink iframe. We cannot deliver legal certification, only engineering evidence. Remaining risks: the PayLink iframe remains untested and may contain barriers, requiring ongoing monitoring post-launch.
