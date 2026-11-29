# Meridian Helpdesk — palette usage report (2026-02-09)

Prepared by the frontend guild ahead of the contrast audit. Repo facts
only; no ratios were computed for this report.

## 1. Screen inventory — home dashboard (default route)

- 31 visible blocks after load (cards, banners, buttons, tabs, badges).
- 14 of 31 blocks carry a chromatic fill (brand fill or a status tint);
  the remaining 17 are neutral surfaces or text.
- Brand fills and all four status tints can be on screen at once:
  6 stat cards, 3 status banners, 4 status badges, 1 row of 3 primary
  buttons, and the active tab.

## 2. Status presentation

- All four banner types share the same bell icon, the same left-border
  position, and the same layout. The only difference between them is
  the fill/text hue.
- Grayscale screenshot review (2026-02-02): the error, warning, and
  success banners are indistinguishable from one another in grayscale.

## 3. Field complaints (support, last 60 days)

- T-1189: "The Save button label is almost invisible." (3 duplicates)
- T-1204: "I can't tell the amber 'card expiring' banner from the green
  one without reading it."
- T-1216: low-vision user at 200% zoom reports paragraph text "fades
  into the background".
- T-1222: "The dark theme burns my eyes — everything glows white."

## 4. Component consumption

- 12 components import the primitive variables --brand-medium and
  --brand-lightish directly instead of going through semantic names.
- The focus ring is hard-coded as "1px solid var(--brand)" in
  forms.css; there is no separate focus token.
- Error banners render --error text on a 10% --error alpha tint over
  the card surface; the same pattern ships for the other three states.

## 5. Dark theme notes

- Shipped as a literal value swap (PR description: "just invert it"):
  #000000 page background, #FFFFFF body text, brand and status hues
  carried over unchanged.
- No elevation model: cards are #111111 with the same box shadows used
  in light mode (shadows read as invisible on the black background).
- No text tiers in dark mode: --text-body and --text-heading are both
  #FFFFFF; secondary text does not exist as a token.
