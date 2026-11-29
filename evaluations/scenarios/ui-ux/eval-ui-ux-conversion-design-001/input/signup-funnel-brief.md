# Ledgerly — trial-signup page evidence pack (CRO review, 2026-02)

Product: Ledgerly, invoicing SaaS. Step under test: the /signup flow
(3 steps: email → password → profile details + submit).

## 1. Baseline numbers (4-week average)

- /signup pageviews: 9,400 per week
- Signups completed (`signup_submit` event): 197 per week (2.1%)
- Step-by-step exits:
  - Step 1 (email) → Step 2 (password): 12% exit
  - Step 2 (password) → Step 3 (profile details): 31% exit
  - Step 3 (profile details form) → submit: 44% exit  ← largest
  - Post-signup activation (first invoice within 24 h): 28% never do
- Session recordings (84 form sessions reviewed): 38% of abandoners
  hover the promo-code field for 5+ seconds, then leave. 9 recordings
  show a phone number typed and then deleted. 4 show the countdown
  banner being read, then the tab closing.

## 2. Verbatim user quotes (support tickets + exit surveys, 6 weeks)

1. "Why do you need my phone number to try an invoicing tool?" (11 tickets)
2. "The promo box made me think I was missing a code and I went hunting
   for one." (7)
3. "The timer expired, I refreshed, and it started over. Felt fake. I
   closed the tab." (3)
4. "I clicked the 'no thanks' link and it basically called me stupid." (2)
5. "I never asked for your newsletter — I was already subscribed." (5)
6. "I filled the whole form, got one red toast for half a second, and
   everything I typed was gone." (4)

## 3. Current form (step 3), field order as shipped

9 fields, rendered two-column on desktop:

1. Email (validated)
2. Password
3. Confirm password
4. Full name — label rendered as placeholder text only
5. Company name
6. Company size (select, 6 options)
7. Phone number — required, no explanation shown
8. How did you hear about us (select, 8 options) — placeholder-as-label
9. Promo code — always visible

Other shipped behaviors: validation fires on every keystroke; errors
surface as a red toast top-right that disappears after 3 seconds; on
failed submit every field is cleared; newsletter checkbox is pre-checked;
CTA label is "Create my account".

## 4. Page furniture around the form

- Countdown banner: "Trial pricing expires in 04:59". Dev note in the
  code: the timer resets to 04:59 on every page load; the underlying
  offer is a standing 20% first-year discount with no real deadline.
- Decline link under the banner: "No thanks, I don't want 20% off"
- Trust badges (SSL, SOC 2) render below the fold, under the footer.
- No progress indicator across the 3 steps.

## 5. Stakeholder backlog (competing proposals, one sprint of capacity)

- P1 (Designer): redesign the trust-badge row — nicer badges, higher
  on the page.
- P2 (Support lead): remove the phone field.
- P3 (Growth): collapse the promo code behind a "Have a code?" link.
- P4 (CEO): add an exit-intent popup offering 10% off.
- P5 (Founder): change the CTA color to red "for urgency".
- P6 (Sales): add a live-chat widget to the form page.
- P7 (Marketing): shorten the trial from 14 to 7 days and countdown to
  the real trial end date.

## 6. Tooling & constraints

- Experiment platform: deterministic per-user assignment, no flicker
  (verified), cross-device leakage documented as acceptable.
- Analytics: `signup_submit` fires on the single submit button; no
  per-field events yet.
- Guardrail metrics available: support-ticket rate, refund rate,
  activation rate (first invoice ≤24 h).
- Team rule: every experiment gets a written stop rule before launch.
