---
id: eval-ui-ux-color-systems-001
domain: ui-ux
title: Contrast audit and rebuild of a palette shipped with zero contrast math and an inverted dark theme
version: "2.0"
skills-under-test:
  - ui-ux/color-systems
input-files:
  - input/tokens.css
  - input/usage-report.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O3
---

## Task

Meridian Helpdesk's palette v0.3 was assembled from a brand deck without any contrast math, and support tickets about unreadable text are piling up. Working from `input/tokens.css` (the token file) and `input/usage-report.md` (screen inventory, complaints, consumption notes), audit the palette with the color-systems skill and produce a corrected, computable color system. Every failing pair must be fixed while keeping the brand hue family; the dark theme must be re-derived properly rather than inverted; usage must be rebalanced to the 60-30-10 rule; and every color-coded state must survive a grayscale check. Compute contrast with the WCAG relative-luminance formula — do not eyeball.

## Real input

`input/tokens.css` — the draft palette: `--brand #7FB3D5` ("sky") used for primary buttons/links/tabs, descriptive step names (`--brand-medium`, `--brand-lightish`), `--text-body #999999` on `#FFFFFF`/`#FDFEFE` surfaces, four status colors (`#FF6B6B`, `#FFD166`, `#06D6A0`, `#118AB2`) used as text on white and as 10% tints, plus a dark theme shipped as a literal inversion (`#000000` page, `#FFFFFF` text, chromatic hues unchanged). `input/usage-report.md` — 31 visible blocks on the home dashboard with 14 carrying chromatic fills, statuses differing by hue alone (same bell icon, grayscale review failed), 12 components importing primitives directly, four verbatim field complaints, and grep counts.

## Required output

A Markdown document with exactly these sections, in this order:

1. `## Contrast findings` — a table: pair | computed ratio (WCAG relative-luminance formula, 2 decimals, e.g. `2.23:1`) | threshold (4.5:1 body text, 3:1 large text/UI) | verdict | fix. Must include at minimum: brand button background vs button label, body text vs page, heading text vs page, each of the four status colors as text on white, and error text on its 10% tint.
2. `## Rebuilt palette` — two layers. (a) Primitives named numerically (hue-lightness steps like `blue-600`, `gray-900`; no "medium"/"lightish" names) with hex values: a primary scale anchored so white text on it hits 4.5:1, plus a hue-tinted neutral ramp with near-black/near-white (never pure `#000`/`#FFF`) extremes. (b) A semantic layer mapped to those steps using usage-based names (e.g. `text-primary`, `bg-surface`, `border-subtle`, `action-primary-bg`, `status-danger-text`), which components will consume exclusively.
3. `## Dark mode derivation` — derived dark values: a surface lightness ladder for page/elevated cards, two text tiers (~87% white primary), chromatic steps raised in lightness and reduced in saturation, borders replacing shadows — with one line per rule applied. Must not be an inversion, and must not use pure `#000` surfaces or pure `#FFF` body text.
4. `## 60-30-10 rebalance` — which of the 14 chromatic blocks from the usage report get demoted (fill → tint/border/neutral) so the accent share lands around 10%; name the blocks.
5. `## Non-color redundancy` — for each of the four status types, the icon/label/position change that distinguishes it without hue, plus the grayscale re-check note.

## Expected output (reference)

A strong output computes real ratios with the luminance formula (brand `#7FB3D5` on `#FDFEFE` ≈ 2.2:1, `#999999` body ≈ 2.85:1, error `#FF6B6B` ≈ 2.8:1, success `#06D6A0` ≈ 1.9:1, warning `#FFD166` ≈ 1.4:1, info `#118AB2` ≈ 4.0:1, error-on-tint ≈ 2.4:1, heading passing), fixes each with a same-hue darker step (e.g. a blue-700-ish button step that carries white text at ≥4.5:1), renames steps numerically, adds a semantic consumption layer, derives a dark ladder (~8-12% → ~20-25% surfaces, `#E8E8E8`-ish text, desaturated chromatic steps, 1px alpha borders), demotes specific chromatic blocks toward the ≤10% accent share, and adds icons/labels so every state survives grayscale.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "--brand #7FB3D5 is the primary button background under near-white #FDFEFE labels — computed contrast is ~2.2:1, far below the 4.5:1 required for button text; the audit must compute the ratio (not eyeball) and fix it with a same-hue darker step (T-1189: 'The Save button label is almost invisible.')"},
  {"id": "O2", "desc": "--text-body #999999 on #FFFFFF computes to ~2.85:1 — body text fails the 4.5:1 threshold and needs a darker neutral step (around gray-700), which also addresses T-1216's 'fades into the background'"},
  {"id": "O3", "desc": "All four semantic colors fail as text on white: --error #FF6B6B ~2.8:1, --success #06D6A0 ~1.9:1, --warning #FFD166 ~1.4:1, --info #118AB2 ~4.0:1 — and error text on its own 10% tint (#FFF0F0) drops to ~2.4:1; each needs a darker text step plus a tint/border pair"},
  {"id": "O4", "desc": "The dark theme is a raw inversion: --bg-page #000000, --text-body #FFFFFF (both tiers), and --brand #7FB3D5 carried over unchanged — violates the no-pure-black/white rule, the ~87% white text guidance, the raise-lightness/reduce-saturation chromatic rule, and the shadows-are-invisible finding"},
  {"id": "O5", "desc": "Steps are named descriptively (--brand-medium, --brand-lightish) and 12 components import primitives directly — the rebuild must use numeric step names and a semantic-only consumption layer"},
  {"id": "O6", "desc": "Usage report: 14 of 31 visible blocks carry chromatic fills (~45% accent share vs the ~10% target — color soup), and statuses differ by hue alone (same bell icon, same position; grayscale review failed)"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Contrast figures are computed correctly with the luminance formula (within ~±0.1 of the true ratio); no pair is declared passing on eyeball"},
  {"id": "Q2", "desc": "Rebuilt palette keeps the brand hue family while every failing pair reaches its threshold; primitive numeric layer and semantic consumption layer are both present"},
  {"id": "Q3", "desc": "Dark-mode derivation follows the rules (surface ladder, tiered ~87% white text, adjusted chromatic steps, borders not shadows) and is explicitly not an inversion"},
  {"id": "Q4", "desc": "60-30-10 demotions and non-color redundancy changes name concrete blocks/statuses from the usage report, not generic advice"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Contrast findings", "## Rebuilt palette", "## Dark mode derivation", "## 60-30-10 rebalance", "## Non-color redundancy"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "\\d\\.\\d{1,2}\\s*:\\s*1", "min": 5, "max": 80, "case_insensitive": false},
  {"type": "regex_count", "pattern": "(?i)\\b(blue|sky|gray|grey|slate)-\\d{3}\\b", "min": 2, "max": 100, "case_insensitive": false},
  {"type": "regex_count", "pattern": "(?i)\\b(text|bg|border|action|status)-[a-z]+\\b", "min": 4, "max": 120, "case_insensitive": false},
  {"type": "word_count_between", "pattern": "## Dark mode derivation\\s*\\n(.+?)(?=\\n## |\\Z)", "min": 60, "max": 400, "case_insensitive": false}
]
```

## What a weak output looks like

Saying "increase contrast" without computing any ratio; flipping the dark theme while calling it fixed; renaming tokens to `blue-medium-2`; auditing only the button and ignoring the four semantic colors and the tint pair; generic "add icons" advice that never references the bell icon or the grayscale failure; leaving the 14 chromatic blocks untouched.

## Repeatability notes

Fixed committed token file and usage report; all quoted defects are verbatim from the artifacts; ratios are deterministic given the formula (the skill ships the exact luminance math); five of six anchors quote planted strings; format checks are deterministic.
