# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: ui-ux/color-systems
```markdown
---
name: color-systems
description: >-
  Builds color systems: primary, neutral, and semantic palette construction,
  WCAG contrast math with the luminance formula, 60-30-10 usage rules, dark
  mode derivation rules, and color token naming conventions. Use when creating
  or auditing a product palette, fixing failing contrast ratios, defining
  semantic colors for states, deriving a dark theme, or naming color tokens
  for a design system.
license: MIT
metadata:
  domain: ui-ux
  version: "1.0.0"
  author: website-agent-skills
  tags: color-systems, contrast, wcag, palette, dark-mode, tokens, semantics
  related: typography-systems, visual-hierarchy, design-systems
---

# Color Systems

This skill constructs a complete product palette with enforced accessibility math: a primary scale, a neutral ramp, four semantic colors, usage ratios, dark-mode derivation, and token naming that separates "what a color is" (primitive) from "how it is used" (semantic). It includes the relative-luminance formula so contrast can be computed, not guessed. Contrast thresholds and testing commands align with [../../../standards/accessibility-standards.md](../../../standards/accessibility-standards.md) and [../../../references/wcag-2-2-quick-reference.md](../../../references/wcag-2-2-quick-reference.md).

## When to use

- New product or rebrand: build the palette before layout and components.
- Contrast audits fail (4.5:1 / 3:1) and fixes must preserve brand feel.
- Adding states (success, warning, danger, info) or dark mode.
- Preparing color tokens for a design system.
- Trigger keywords: palette, primary color, neutral ramp, semantic color, contrast ratio, WCAG, 60-30-10, dark mode, color token, tint, shade.

## When not to use

- Choosing which element is emphasized on a page — visual-hierarchy (contrast is a lever there, this skill supplies safe values).
- Token file structure and governance — design-systems.
- Text sizing/spacing decisions — typography-systems.

## Prerequisites

- One brand or primary hue (hex/HSL) or permission to choose one.
- Target compliance level: WCAG 2.2 AA (normal text 4.5:1, large text and UI components 3:1) — see [../../../references/wcag-2-2-quick-reference.md](../../../references/wcag-2-2-quick-reference.md).
- Light and dark backgrounds or the intent to create both.
- A contrast checker tool (any WCAG calculator) or a script to compute ratios.

## Procedure

1. **Build the primary scale**: generate 9–11 steps (50→950) by adjusting lightness in HSL, keeping hue constant; step 500–600 = brand color. Anchor two steps to hard requirements: the step used for white text (must hit 4.5:1) and the step used on white background (4.5:1 for text, 3:1 for borders/UI). Name steps numerically (`blue-600`), never descriptively (`blue-medium`).
2. **Build the neutral ramp**: 10–12 grays derived from the primary hue (add 2–5% saturation, hue-tinted grays feel intentional); include pure-ish extremes `#0A0A0A`-like top and `#FAFAFA`-like bottom, never pure `#000`/`#FFF` as surfaces. Neutrals carry text, borders, and backgrounds — they should outnumber chromatic tokens ~10:1 in usage.
3. **Add 4 semantic colors**, each with normal + subtle background variant: success (green ~140–160° hue), warning (amber ~35–45°), danger (red ~0–15°), info (blue ~200–220°). Each needs: text-on-light ≥4.5:1, a 10–15% alpha background tint, and a border step. Test each semantic against both light and dark surfaces.
4. **Compute contrast, do not eyeball**: relative luminance `L = 0.2126·R + 0.7152·G + 0.0722·B` where each channel `c` is linearized: `c = c/12.92 if c ≤ 0.03928, else ((c+0.055)/1.055)^2.4` (c normalized 0–1). Ratio `= (Llighter + 0.05) / (Ldarker + 0.05)`. Worked example: white `#FFF` (L=1) vs `#767676` (L≈0.156) → (1.05)/(0.206) ≈ 4.54:1 — the lightest gray acceptable for body text on white.
5. **Apply 60-30-10 usage**: ~60% neutral background/surface, ~30% text and secondary structure, ≤10% primary/semantic accents. If a screenshot looks "color soup", the accent share is above ~10–15%; demote fills to borders or tints.
6. **Derive dark mode — never invert**: (a) surfaces: build a lightness ladder of 4–6 grays from ~8–12% lightness (page bg) up to ~20–25% (elevated cards); elevation = lighter, not shadow; (b) text: use ~87% white (`#E8E8E8`-ish) for primary, ~60% for secondary — pure white on dark causes halation; (c) chromatic colors: raise lightness of text/border steps 1–2 steps (300–400 range) and reduce saturation 10–20% to avoid vibration on dark; (d) shadows are invisible on dark — replace with 1px borders at 8–12% white alpha.
7. **Check every pairing in both modes** with the formula from step 4; record results in a matrix (token × surface). Any pair below threshold gets a new step — never nudge opacity below 1 on text to "fix" contrast.
8. **Name tokens in two layers**: primitives = hue-lightness (`blue-600`); semantics = usage (`text-primary`, `bg-surface`, `border-subtle`, `action-primary`, `status-danger`). Components consume ONLY semantic tokens; if a component file contains `blue-600`, it is a defect.
9. **Test for non-color reliance**: every color-coded state must also differ by icon, label, or position (WCAG 1.4.1); run the grayscale check on the key screens.

### Worked contrast computation

Verify `#767676` body text on `#FFFFFF`:
1. Normalize: 118/255 ≈ 0.4627 for each channel (r = g = b).
2. Linearize: `((0.4627 + 0.055)/1.055)^2.4 = (0.4908)^2.4 ≈ 0.181`.
3. Luminance: with equal channels, `L ≈ 0.181`.
4. Ratio: `(1.0 + 0.05)/(0.181 + 0.05) = 1.05/0.231 ≈ 4.54:1` → passes 4.5:1 for body text on white; `#777777` and lighter grays fail.

Practical rule: when a computed value lands within ±0.1 of a threshold, re-verify with a second tool or script before shipping the step; mixing quoted values from different tools invites rounding drift.

### Semantic token starter set

| Semantic token | Light | Dark | Contrast target |
|---|---|---|---|
| `text-primary` | gray-900 | gray-50 | ≥4.5:1 on `bg-page` |
| `text-secondary` | gray-600 | gray-400 | ≥4.5:1 on `bg-page` |
| `bg-page` | gray-50 | gray-950 | — (surface) |
| `bg-surface` | #FFFFFF | gray-900 | — (surface) |
| `border-subtle` | gray-200 | gray-800 | ≥3:1 vs surface |
| `action-primary-bg` | blue-600 | blue-500 | white text ≥4.5:1 |
| `action-primary-text` | #FFFFFF | #FFFFFF | ≥4.5:1 on `action-primary-bg` |
| `status-danger-text` | red-700 | red-400 | ≥4.5:1 on `bg-page` and tint |
| `status-danger-bg` | red-100 (15% alpha) | red-700 (15% alpha) | tint only; text carries meaning |

## Decision guidance

### Contrast requirements table

| Pair | Light mode | Dark mode |
|---|---|---|
| Body text vs page bg | ≥4.5:1 | ≥4.5:1 |
| Large text (≥24px or ≥19px bold) | ≥3:1 | ≥3:1 |
| UI borders, icons, focus rings vs surface | ≥3:1 | ≥3:1 |
| Disabled text | exempt, but ≥2:1 recommended | exempt, but ≥2:1 recommended |
| Semantic text vs its tint bg | ≥4.5:1 | ≥4.5:1 |

### 60-30-10 application guide

| Share | Elements | Tokens typically used |
|---|---|---|
| ~60% | Page background, cards, panels | `bg-page`, `bg-surface`, neutrals |
| ~30% | Text, borders, dividers, iconography | `text-*`, `border-*` |
| ≤10% | Buttons, links, badges, active states | `action-*`, `status-*` |

Diagnosis rule: count chromatic blocks in a key-screen screenshot; more than ~15% of visible blocks carrying primary/semantic fills means "color soup" — demote fills to tints or borders before adding new hues.

## Verification

- Contrast matrix computed for all token×surface pairs; zero pairs below threshold.
- Grep component code for primitive color names — zero hits (semantic-only consumption).
- Grayscale screenshot review: all states distinguishable without hue.
- Dark mode uses no pure `#000` surfaces and no pure `#FFF` body text.
- Accent share on key screens ≈10% (eyeball + count of chromatic blocks vs neutral).

## Failure handling

- Brand hue cannot reach 4.5:1 for text at any tasteful step: reserve the brand hue for large text/borders (3:1) and introduce a darker sibling step for small text; document the split.
- Dark mode "muddy" after desaturation: compensate with lightness, not saturation; if still muddy, the surface ladder is too flat — increase spread between bg levels.
- Too many one-off colors appear during feature work: map each to the nearest semantic token within 2 weeks; new hues require a system contribution (design-systems flow).
- Semantic colors clash cross-culturally (e.g. red = luck): keep hue but always pair with icon/label; never rely on hue alone.

## Limitations

- The luminance formula matches WCAG but not perceived contrast; when disputes persist, validate with users in context (especially low-vision users).
- 60-30-10 is a heuristic for content-heavy product UIs; brand-immersive pages (launch heroes) legitimately exceed 10% accent.
- Alpha-composited colors make static contrast math incomplete — compute the final composited color over each real background.

## Completion criteria

- Token table exists: primitive steps + semantic names, light and dark values.
- Contrast matrix fully computed and passing in both modes.
- Grayscale check passed; no state relies on hue alone.
- Tokens exported to the design system or CSS custom properties and consumed by at least one real screen.

Cross-reference: [../../../standards/ui-ux-standards.md](../../../standards/ui-ux-standards.md) for token naming conventions across the system.

```

## Task
Meridian Helpdesk's palette v0.3 was assembled from a brand deck without any contrast math, and support tickets about unreadable text are piling up. Working from `input/tokens.css` (the token file) and `input/usage-report.md` (screen inventory, complaints, consumption notes), audit the palette with the color-systems skill and produce a corrected, computable color system. Every failing pair must be fixed while keeping the brand hue family; the dark theme must be re-derived properly rather than inverted; usage must be rebalanced to the 60-30-10 rule; and every color-coded state must survive a grayscale check. Compute contrast with the WCAG relative-luminance formula — do not eyeball.

## Input

### File: input/tokens.css
```
/* Meridian Helpdesk — product palette v0.3 (draft, unreviewed)
   Assembled from the brand refresh deck by the growth team.
   No contrast math was run on any of these values (PR #412 note:
   "colors look right, shipping as-is"). */

:root {
  /* brand */
  --brand: #7FB3D5;           /* "sky" — primary buttons, links, active tab */
  --brand-medium: #5E92B8;    /* button hover */
  --brand-lightish: #A9CCE3;  /* chips, selected table rows */

  /* text */
  --text-body: #999999;       /* paragraphs, table cells, form labels */
  --text-heading: #333333;    /* page and card titles */

  /* surfaces */
  --bg-page: #FFFFFF;
  --bg-card: #FDFEFE;

  /* status (used as banner text on white, and as 10% alpha tints) */
  --error: #FF6B6B;
  --warning: #FFD166;
  --success: #06D6A0;
  --info: #118AB2;
}

[data-theme="dark"] {
  /* "just invert it" — shipped 2026-01-27, never reviewed */
  --bg-page: #000000;
  --bg-card: #111111;
  --text-body: #FFFFFF;
  --text-heading: #FFFFFF;
  --brand: #7FB3D5;           /* carried over unchanged */
  --brand-medium: #5E92B8;
  --brand-lightish: #A9CCE3;
  --error: #FF6B6B;
  --warning: #FFD166;
  --success: #06D6A0;
  --info: #118AB2;
}

/* grep summary 2026-02-09 (frontend guild):
   --brand          61 files (buttons, tabs, links, focus ring)
   --brand-medium   12 components import this primitive directly
   --brand-lightish  9 components import this primitive directly
   --text-body      48 files
   --error          22 files (banner text on a 10% --error tint)
   focus ring       hard-coded "1px solid var(--brand)" in forms.css
*/

```

### File: input/usage-report.md
```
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

```

## Required output
A Markdown document with exactly these sections, in this order:

1. `## Contrast findings` — a table: pair | computed ratio (WCAG relative-luminance formula, 2 decimals, e.g. `2.23:1`) | threshold (4.5:1 body text, 3:1 large text/UI) | verdict | fix. Must include at minimum: brand button background vs button label, body text vs page, heading text vs page, each of the four status colors as text on white, and error text on its 10% tint.
2. `## Rebuilt palette` — two layers. (a) Primitives named numerically (hue-lightness steps like `blue-600`, `gray-900`; no "medium"/"lightish" names) with hex values: a primary scale anchored so white text on it hits 4.5:1, plus a hue-tinted neutral ramp with near-black/near-white (never pure `#000`/`#FFF`) extremes. (b) A semantic layer mapped to those steps using usage-based names (e.g. `text-primary`, `bg-surface`, `border-subtle`, `action-primary-bg`, `status-danger-text`), which components will consume exclusively.
3. `## Dark mode derivation` — derived dark values: a surface lightness ladder for page/elevated cards, two text tiers (~87% white primary), chromatic steps raised in lightness and reduced in saturation, borders replacing shadows — with one line per rule applied. Must not be an inversion, and must not use pure `#000` surfaces or pure `#FFF` body text.
4. `## 60-30-10 rebalance` — which of the 14 chromatic blocks from the usage report get demoted (fill → tint/border/neutral) so the accent share lands around 10%; name the blocks.
5. `## Non-color redundancy` — for each of the four status types, the icon/label/position change that distinguishes it without hue, plus the grayscale re-check note.

