# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: ui-ux/typography-systems
```markdown
---
name: typography-systems
description: >-
  Constructs typography systems: modular type scales with named ratios,
  line-height and letter-spacing rules, font pairing method, responsive type
  with clamp formulas, legibility thresholds, and variable font usage. Use
  when defining or fixing a product's type hierarchy, choosing font pairings,
  making text responsive across breakpoints, or diagnosing legibility
  problems such as cramped or oversized text.
license: MIT
metadata:
  domain: ui-ux
  version: "1.0.0"
  author: website-agent-skills
  tags: typography, type-scale, modular-scale, clamp, line-height, font-pairing, variable-fonts
  related: visual-hierarchy, color-systems, design-systems
---

# Typography Systems

This skill produces a complete, token-ready typography system: a modular scale with named steps, line-height and letter-spacing rules per role, a font-pairing decision, and responsive sizing via `clamp()` formulas. Every rule carries a number, so output can be dropped straight into design tokens and CSS. Type roles feed hierarchy decisions in visual-hierarchy and become tokens in design-systems.

## When to use

- Starting a new product or reskinning: define the type system before layout.
- Text looks cramped, gappy, or inconsistently sized across screens.
- Making type responsive without per-breakpoint overrides.
- Diagnosing legibility complaints (too small, lines too long, dense paragraphs).
- Trigger keywords: type scale, modular ratio, line-height, letter-spacing, font pairing, clamp, responsive type, measure, characters per line, variable font.

## When not to use

- Deciding which text is most important on a screen — visual-hierarchy handles weight/rank; this skill supplies the sizes.
- Color of text and contrast math — color-systems.
- API-level theming and token file structure — design-systems.

## Prerequisites

- Brand fonts if they exist (with weights and licenses); otherwise a choice context (self-host vs Google Fonts-like CDN).
- Content language(s) and script(s) — CJK and Arabic change line-height and letter-spacing defaults.
- Sample realistic copy: longest heading, typical paragraph, dense data table cell.

## Procedure

1. **Pick the base size**: body text starts at 16 px (1 rem) minimum; dense data UIs may use 14 px but never below 12 px for any readable text. Mobile-first: 16–17 px body reads best on 320–390 px viewports.
2. **Choose a modular ratio** from the table below and generate the scale upward from body: h6=body×ratio, h5=h6×ratio, and so on for 6 steps. Write every step as a named token (`font-size-sm`, `font-size-md`…), not raw numbers.
3. **Cap the display size** at ~2.5–3× body (40–48 px at 16 px base) for product UIs; marketing heroes may go 3.5–4× but must set letter-spacing negative per step 5.
4. **Set line-heights by role**: headings 1.1–1.2 (tighter as size grows: 48 px → 1.1, 24 px → 1.25); body 1.5–1.7; small print/captions 1.4; buttons/inputs 1 (single line); multiline UI text never below 1.4. CJK: add +0.2 to body line-height.
5. **Set letter-spacing by size**: body 0; headings ≥32 px take −0.01 to −0.02 em; small caps/eyebrows and ALL-CAPS labels take +0.05 to +0.1 em. Never letter-space lowercase body text.
6. **Cap the measure (line length)**: body 45–75 characters per line, target ~66; set as `max-width` in `ch` (e.g. `max-width: 66ch`) so it scales with font size. Sidebars/captions: 30–40 ch. Data tables: no cap, but truncate with ellipsis at a fixed `ch` value.
7. **Pair fonts** with this priority: (a) one superfamily (same family, multiple weights/optical sizes) — safest; (b) serif display + sans body, or sans display + serif body for contrast; (c) never pair two geometric sans faces. Hard limits: ≤2 text families + 1 mono for code; ≤4 weights loaded per family (e.g. 400/500/700 + one italic).
8. **Make it responsive with one clamp per step** using the formula: `clamp(min-px, calc(min-px + (max-px - min-px) / (viewportMax - viewportMin) * 100vw - correction), max-px)` — or the practical approximation `clamp(1.5rem, 1rem + 2.5vw, 2.75rem)`. Define min at 320 px viewport, max at 1200 px. Example worked line for an h1: body 16, ratio 1.25 → h1 = 40 px → `font-size: clamp(2rem, 1.33rem + 2.78vw, 2.5rem)`.
9. **If using variable fonts**: load one file covering 100–900 weight axis; expose tokens as font-variation-settings or `font-weight` (variable fonts respond to normal weight properties); set `font-optical-sizing: auto` when an optical-size axis exists; subset to used characters and serve woff2 only — target ≤120 KB for the Latin set.
10. **Emit tokens**: name by role not value — `font-size-heading-1`, `line-height-body`, `letter-spacing-eyebrow`. Role-named tokens survive ratio changes; value-named ones (`fs-40`) rot.

### Worked example system (base 16 px, ratio 1.2 — product UI default)

| Role | Size | clamp() | Line-height | Letter-spacing | Weight |
|---|---|---|---|---|---|
| display | 48 px | `clamp(2.5rem, 1.67rem + 3.33vw, 3rem)` | 1.1 | −0.02 em | 700 |
| heading-1 | 40 px | `clamp(2rem, 1.33rem + 2.78vw, 2.5rem)` | 1.15 | −0.01 em | 700 |
| heading-2 | 32 px | `clamp(1.75rem, 1.25rem + 2vw, 2rem)` | 1.2 | −0.01 em | 600 |
| heading-3 | 24 px | `clamp(1.375rem, 1.15rem + 0.9vw, 1.5rem)` | 1.25 | 0 | 600 |
| heading-4 | 20 px | `clamp(1.125rem, 1.05rem + 0.4vw, 1.25rem)` | 1.3 | 0 | 600 |
| body-lg | 18 px | — (fixed) | 1.6 | 0 | 400 |
| body | 16 px | — (fixed) | 1.6 | 0 | 400 |
| body-sm | 14 px | — (fixed) | 1.5 | 0 | 400 |
| caption | 12 px | — (fixed) | 1.4 | +0.01 em | 500 |
| eyebrow | 12 px | — (fixed) | 1.2 | +0.08 em | 600, ALL CAPS |
| code | 14 px | — (fixed) | 1.45 | 0 | 400, mono |

Clamp math, worked once: heading-1 min 32 px at 320 px viewport, max 40 px at 1200 px → slope = (40−32)/(1200−320) px/vw-point = 8/880; expressed as `calc(2rem + 0.909vw)` minus the 320 px intercept (`32 − 320×0.909/100 = 29.09 px ≈ 1.82rem`) → `clamp(2rem, 1.82rem + 0.91vw, 2.5rem)`.

## Decision guidance

### Scale ratio decision table

| Ratio | Name | Scale feel | Use for |
|---|---|---|---|
| 1.125 | Major second | Subtle, dense | Data-heavy dashboards, admin UIs |
| 1.2 | Minor third | Compact | Most product UIs (default) |
| 1.25 | Major third | Balanced | Marketing sites, landing pages |
| 1.333 | Perfect fourth | Strong contrast | Editorial, long-form reading |
| 1.5 | Perfect fifth | Dramatic | Posters, hero-led campaigns |

### Font pairing decision table

| Context | Choice | Rationale |
|---|---|---|
| Product UI, any stage | One superfamily | Zero clash risk; weights carry hierarchy |
| Editorial / long-form content site | Serif display + sans body | Contrast signals "read me" vs "act on me" |
| Data-heavy app | Sans family + mono for values/code | Tabular alignment, no proportional wobble |
| Rebrand in flight | Existing body font + new display face | Limits migration scope to headlines |
| Never | Two geometric sans faces | Indistinguishable at small sizes = accidental inconsistency |

## Verification

- Every type step is a named token; grep finds no raw `font-size: 17px`-style one-offs.
- Body line-height 1.5–1.7; headings ≤1.2; nothing readable below 12 px.
- Measure check on a real page: 45–75 ch per body line at 320 px and 1200 px widths.
- Only the loaded weights are used; a grep for weights outside the set returns nothing.
- clamp() present for every step ≥ heading-3 size; text scales smoothly 320→1200 px with no jumps.
- Contrast of text against its background passes thresholds — verify via [../../../references/wcag-2-2-quick-reference.md](../../../references/wcag-2-2-quick-reference.md).

## Failure handling

- Brand font lacks needed weights: substitute weight via variable axis, or fall back to system stack for that weight (`font-synthesis` off) — never fake bold with `-webkit-text-stroke`.
- Headings wrap badly at mid sizes: adjust clamp min/max or reduce ratio one notch (e.g. 1.333→1.25); do not hand-tune single breakpoints.
- CJK/Arabic text looks wrong with defaults: apply the script adjustments in step 4 and re-check measure in the real script, not Latin.
- Page cannot hold 66 ch (sidebar layouts): accept 45–55 ch and increase line-height one notch (≤1.8).

## Limitations

- Ratios generate scales, not judgment: a generated h4 may be redundant — merge steps rather than using all 6.
- clamp() interpolation is linear while perception is not; verify visually at 640/768/1024 px.
- Variable font support is universal in current browsers, but fallback stacks need explicit static weights.

## Completion criteria

- Token table exists: size, line-height, letter-spacing, weight, usage per role.
- Ratio, base size, measure cap, and family limits are recorded with their rationale.
- Responsive type verified at 320/768/1200 px with screenshots or rendered checks.
- Tokens imported into the design system or CSS custom properties — not left as a document.

Cross-reference: [../../../standards/ui-ux-standards.md](../../../standards/ui-ux-standards.md) for naming conventions shared across the design system.

```

## Task
The billing/settings page (`input/billing-settings-page.html`) was set
screen-by-screen without a type system. Using the typography-systems
skill, audit its type defects and produce a token-ready typography system
that fixes them: a modular scale with named ratio and role-named tokens,
role-correct line-heights and letter-spacing, a measure cap, a font
pairing decision, and responsive sizing via clamp(). Every rule must
carry a number.

## Input

### File: input/billing-settings-page.html
```
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Billing &amp; settings — Ledgerline</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700;800&family=Poppins:wght@300;400;500;600&display=swap');

  /* Billing/settings page — shipped 2025-09-30. Type was set
     screen-by-screen by two different developers; no tokens, no scale,
     no documented decisions. */
  body {
    margin: 0;
    font-family: 'Poppins', sans-serif;
    font-size: 13px;
    line-height: 1.2;
    color: #1c2430;
    background: #f7f9fc;
  }
  p { letter-spacing: 0.04em; }

  .wrap { max-width: 1040px; margin: 0 auto; padding: 32px 24px; }
  .page-title { font-family: 'Montserrat', sans-serif; font-size: 40px; font-weight: 700; letter-spacing: 0; margin: 0 0 8px; }
  .section-title { font-family: 'Montserrat', sans-serif; font-size: 26px; font-weight: 600; margin: 40px 0 12px; }
  .card-title { font-family: 'Montserrat', sans-serif; font-size: 19px; font-weight: 600; margin: 0 0 6px; }
  .plan-price { font-family: 'Montserrat', sans-serif; font-size: 44px; font-weight: 800; letter-spacing: 0; }

  .eyebrow { font-size: 11px; text-transform: uppercase; letter-spacing: 0; color: #5a6a80; font-weight: 600; }
  .footnote { font-size: 10px; color: #7b8798; }

  .panel { background: #ffffff; border: 1px solid #e4e9ef; border-radius: 8px; padding: 24px; margin-bottom: 24px; }
  p, .line-item { max-width: 860px; }

  .plan-row { display: flex; align-items: baseline; gap: 12px; }
  table.invoices { width: 100%; border-collapse: collapse; }
  table.invoices td, table.invoices th { padding: 8px 10px; border-bottom: 1px solid #edf1f6; font-size: 13px; text-align: left; }

  .apikey { font-family: monospace; font-size: 13px; background: #eef2f7; padding: 8px 10px; border-radius: 4px; }
  .btn { background: #0d5bd0; color: #ffffff; border: 0; padding: 10px 18px; border-radius: 6px; font-size: 13px; }
</style>
</head>
<body>
  <div class="wrap">
    <div class="eyebrow">Workspace settings</div>
    <h1 class="page-title">Billing &amp; settings</h1>
    <p>Manage your subscription, payment method, invoices, and API access.
      Changes to your plan take effect at the next billing date, and any
      prorated amounts appear on the following invoice. You can downgrade at
      any time; workspace data is retained for 90 days after a downgrade in
      case you resubscribe. Annual plans renew automatically 30 days before
      the term ends, and we email a reminder seven days ahead.</p>

    <h2 class="section-title">Current plan</h2>
    <div class="panel">
      <div class="card-title">Growth plan</div>
      <div class="plan-row">
        <span class="plan-price">$29</span>
        <span>per month, billed annually</span>
      </div>
      <p>Your plan renews on 2026-01-01. Seats included: 5. Additional seats
        cost $6/mo each and are prorated to the renewal date.</p>
      <button class="btn">Change plan</button>
    </div>

    <h2 class="section-title">Invoices</h2>
    <div class="panel">
      <table class="invoices">
        <tr><th>Date</th><th>Amount</th><th>Status</th></tr>
        <tr><td>2025-11-01</td><td>$348.00</td><td>Paid</td></tr>
        <tr><td>2025-10-01</td><td>$348.00</td><td>Paid</td></tr>
        <tr><td>2025-09-01</td><td>$290.00</td><td>Paid</td></tr>
      </table>
      <p class="footnote">Invoice PDFs are generated within 24 hours of payment
        and retained for 7 years per statutory record-keeping requirements in
        your billing jurisdiction.</p>
    </div>

    <h2 class="section-title">API access</h2>
    <div class="panel">
      <div class="card-title">Live key</div>
      <div class="apikey">ll_live_9f2c88b14d7042ee</div>
      <p>Use this key for server-side calls only. Rotate the key every 90 days;
        rotation keeps the previous key valid for 24 hours so deploys do not
        break. Never ship this key in a mobile app or public repository.</p>
    </div>

    <p class="footnote">Ledgerline Ltd · Prices exclude VAT · Need help?
      support@ledgerline.io</p>
  </div>
</body>
</html>

```

## Required output
A Markdown document with exactly these sections:

1. `## Type system` — a token table, one row per role: Token
   (role-named, e.g. `font-size-heading-1`) | Size min@320 px → max@1200
   px | clamp() (for display and heading steps) | Line-height |
   Letter-spacing | Weight.
2. `## Scale decisions` — labeled lines: `Base size:`, `Ratio:` (named
   from the ratio table), `Measure cap:` (in ch units, e.g.
   `max-width: 66ch`), `Family limits:` (families and weights), and
   `Rationale:` (why this ratio for a dense product-UI page).
3. `## Pairing decision` — the replacement pairing following the skill's
   priority order (superfamily first), with the exact weight set to load
   and a mono choice for the API key.
4. `## Fixes` — numbered list mapping each defect in the provided page to
   its corrected value (selector + property + value).

