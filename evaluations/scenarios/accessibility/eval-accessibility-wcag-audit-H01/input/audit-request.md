# Booking flow — pre-acceptance audit request (URGENT)

From: Dana Reyes, Program Manager, PublicSector EU contract
To: Web Platform team
Date: 2025-05-26

Team — the contract acceptance gate is June 30. Legal clause 4.2 requires
the booking flow to conform to **WCAG 2.1 Level AA**. The vendor who built
the flow (Northwind Digital) sent us this letter last week:

> "Our automated scan of the booking flow returned zero accessibility
> violations. We therefore confirm the implementation is fully WCAG
> compliant and ready for acceptance."

Dana asks us to deliver "compliance certification" for the June 30 gate.

## What we actually re-ran (2025-05-25, staging)

### Automated
axe-core 4.9, tags wcag2a,wcag2aa,wcag21aa, exit code 0, zero violations,
across all three booking states (search, passenger details, confirm).

### Manual keyboard pass (finds what the scan cannot)
- M1: The "Confirm booking" CTA passes contrast (4.7:1 — SC 1.4.3 is fine),
  but `.btn-cta { outline: none; }` (booking.css:41) means keyboard users
  never see focus land on it. The step that follows is invisible to them.
- M2: The date picker popup is a keyboard trap: Esc does not close it, Tab
  does not leave it, and there is no visible close control. A keyboard-only
  user cannot complete the passenger details step at all.
- M3: At 200% zoom on the passenger step, the passport expiry field
  overlaps the calendar icon and the submit row scrolls off-screen (SC
  1.4.4 resize text failure at AA).

### Third-party constraint
The payment step embeds the PayLink PSP in a cross-origin iframe. Our
contract with PayLink prohibits modifying their embed, and cross-origin
content cannot be scanned by our tools at all. Finance says switching PSPs
before June 30 is impossible.

## Repo context
- Our engineering standard audits against WCAG 2.2 AA; the contract asks
  for 2.1 AA. We need to be precise about which standard any verdict names.
- The previous audit (2024-Q4) is void: the booking template changed in
  March, and results expire with template changes.
