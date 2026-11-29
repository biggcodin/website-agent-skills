# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: ui-ux/responsive-design
```markdown
---
name: responsive-design
description: >-
  Applies a mobile-first responsive method: deriving breakpoints from content
  instead of devices, fluid grids and fluid type, container queries, touch
  target sizing, and diagnosing common failure patterns such as horizontal
  scroll, cramped controls, and hover-gated content. Use when a page or
  component must work across viewport sizes, when mobile issues are reported,
  or when planning layout behavior before implementation.
license: MIT
metadata:
  domain: ui-ux
  version: "1.0.0"
  author: website-agent-skills
  tags: responsive-design, mobile-first, breakpoints, fluid-grids, container-queries, touch-targets
  related: interaction-design, landing-page-design, dashboard-design
---

# Responsive Design

This skill produces responsive behavior deliberately rather than by device-list folklore: start from a 320 px minimum, write mobile styles first, add breakpoints only when content breaks, size type and spacing fluidly, scope component-level adaptation with container queries, and test against a named failure-pattern checklist (horizontal scroll, cramped touch targets, hover-gated content). Interaction details like hover states and validation belong to interaction-design; dashboard layout specifics to dashboard-design.

## When to use

- Before implementing any page, template, or reusable component.
- Mobile bugs reported: overflow, squished tables, unreachable buttons.
- Choosing between breakpoint media queries, fluid units, or container queries.
- Reviewing a responsive implementation for the standard failure patterns.
- Trigger keywords: responsive, mobile-first, breakpoint, viewport, fluid grid, fluid type, container query, touch target, horizontal scroll, media query, clamp.

## When not to use

- Defining hover/focus/press behavior and feedback timing — interaction-design.
- Pure type-scale construction — typography-systems (this skill consumes its clamp outputs).
- Reordering content priority across a funnel — landing-page-design.

## Prerequisites

- Content inventory for the template: what must survive at 320 px (usually: one primary message + one primary action).
- Grid/spacing tokens from visual-hierarchy (12-col desktop, 4-col mobile, 16/24 px gutters).
- Browser devtools with device emulation, or rendered screenshots at 320/375/768/1024/1440 px.
- A test device or emulator with real touch (emulation hides hover/tap mismatches).

## Procedure

1. **Write mobile styles first** (320 px): single column, full-width fluid blocks, stacked navigation. Every rule written at desktop and "shrunk" later produces override debt — write the base case small.
2. **Derive breakpoints from content, not devices**: open the widest mobile design, increase viewport width until the layout breaks (text measure >75 ch, awkward 2-column gaps, images oversized); add a breakpoint exactly there. Typical outcomes land near 480/640/768/1024/1280 px — treat those as candidates to verify, never as a recipe to paste. Cap the set at ≤5 breakpoints; more than 5 signals fluid units should be doing the work.
3. **Build the fluid grid**: `grid-template-columns: repeat(auto-fit, minmax(min(100%, 280px), 1fr))` pattern for card content; explicit 12-col grid only ≥1024 px. Gutters 16 px mobile, 24 px ≥768 px. Content max-width 1200–1440 px with `margin-inline: auto`.
4. **Make type and spacing fluid**: consume typography-systems clamp() steps for headings and ≥1.5rem body text; scale section padding with `clamp(1rem, 4vw, 3rem)`. Never change font-size per breakpoint by hand — one clamp per role.
5. **Use container queries for components** that appear in multiple contexts (cards, widgets, embeds): `container-type: inline-size` on the wrapper, `@container (min-width: 28rem)` for the wide variant. Rule: viewport media queries for page templates; container queries for anything reusable that must adapt to its slot, not the screen.
6. **Size for touch**: minimum target 44×44 px (24×24 px is the bare WCAG 2.2 floor — use 44 as the product standard); spacing between adjacent targets ≥8 px; make hover-only affordances tap-accessible: pair `:hover` with `:focus-within`, or convert to tap-to-open on coarse pointers (`@media (pointer: coarse)`).
7. **Tame media and tables**: images/video `max-width: 100%` + `height: auto`; use `aspect-ratio` to prevent layout shift; wide data tables get `overflow-x: auto` wrappers or card-collapse at ≤640 px; never let third-party embeds set fixed widths.
8. **Handle navigation**: ≤5 items can stay visible; more gets a disclosure at mobile; hamburger menus must open ≥90% of viewport height content instantly (no animated drawer >300 ms hiding the nav from first paint).
9. **Run the failure-pattern sweep** (the decision table below) at 320/375/768/1024/1440 px: each pattern is a checklist row with a pass/fail.
10. **Record the responsive contract** per template: min width supported (320 px), breakpoint list with the reason each exists, container-query components list, and the touch-target rule applied.

### Common failure patterns and fixes

| Pattern | Symptom | Fix |
|---|---|---|
| Horizontal scroll | Page wider than viewport at 320 px | Find the widest fixed element: `max-width: 100%`, `min-width: 0` on grid/flex children, `overflow-wrap: anywhere` on long strings |
| Cramped touch targets | Adjacent links <44 px, mis-taps on mobile | Enlarge padding not font; ≥8 px gap; coalesce duplicate targets |
| Hover-gated content | Tooltips/menus unreachable on touch | `:focus-within` pairing or tap-to-open via `pointer: coarse` |
| Fixed-width media | Images overflow or leave dead space | `max-width: 100%`, `aspect-ratio`, `srcset`/`sizes` |
| Squished tables | 8-column table at 375 px | Scroll wrapper or card collapse ≤640 px |
| Stacked buttons off-screen | Primary CTA below fold on mobile | Reorder DOM priority, sticky action bar if needed |
| Text orphaning | 1-word last lines at mid widths | Adjust measure with `max-width: 60ch` or `text-wrap: balance` on headings |

### Breakpoint derivation worked example

Template: pricing page with 3 price cards + comparison table.
1. 320 px: cards stack vertically; table collapses to cards (base styles).
2. Widen to 480 px: layout holds; only padding increases. No breakpoint.
3. 640 px: 2 cards fit side-by-side but the third wraps below — broken. First breakpoint: 3-up grid at ≥720 px.
4. Widen: comparison table becomes legible as a real table only ≥1024 px. Second breakpoint: 12-col grid at ≥1024 px.
5. Result: breakpoint set {720, 1024}, each with a recorded reason. No device names in the codebase.

### Verification matrix template

| Width | No h-scroll | Targets ≥44 px | Type via clamp | Media contained | Hover equivalents |
|---|---|---|---|---|---|
| 320 px | ☐ | ☐ | ☐ | ☐ | ☐ |
| 375 px | ☐ | ☐ | ☐ | ☐ | ☐ |
| 768 px | ☐ | ☐ | ☐ | ☐ | ☐ |
| 1024 px | ☐ | ☐ | ☐ | ☐ | ☐ |
| 1440 px | ☐ | ☐ | ☐ | ☐ | ☐ |

Pointer/hover adaptation snippet:

```css
@media (hover: none) and (pointer: coarse) {
  .tooltip-trigger { /* tap-to-open styles instead of hover */ }
}
```

## Decision guidance

| Situation | Technique | Rationale |
|---|---|---|
| Page template layout changes | Media query breakpoint | Structural, page-level reflow |
| Reusable component adapts to its slot | Container query | Adapts to context, not device |
| Font sizes, spacing rhythm | Fluid clamp()/vw units | Smooth scaling, zero breakpoint debt |
| Card/panel grids | `auto-fit` + `minmax(min(100%, X), 1fr)` | Wraps naturally without breakpoints |
| Hover-gated behavior on touch | `@media (pointer: coarse)` override | Input capability, not width |
| Sticky elements with browser chrome | `dvh` units / height queries | Dynamic chrome affects height |
| Anything else "device-specific" | Reframe as content need | Device lists are unmaintainable |

Rule of thumb per template: fluid units first, container queries for reusable pieces, and ≤5 breakpoints for structural changes only — each with a recorded reason.

## Verification

- No horizontal scroll at 320 px (the strictest test): `document.documentElement.scrollWidth <= innerWidth` or devtools overflow highlight.
- All interactive targets ≥44×44 px with ≥8 px separation (measure, don't eyeball).
- Type verified via clamp at 320/768/1200 px — no per-breakpoint font-size overrides exist in the code (grep `@media` for `font-size`).
- Every reusable component either has container queries or documented reason why viewport-based is correct.
- Hover-dependent interactions all have keyboard/touch equivalents (tab through the page).
- Images/tables pass the sweep table at all five test widths.

## Failure handling

- Overflow hunt fails: bisect with devtools element overflow markers top-down; the usual culprits are `white-space: nowrap`, fixed `width:` values, and `min-width` on flex children.
- Breakpoint count climbing past 5: replace the middle breakpoints with fluid units/clamp; breakpoints should handle structural change only.
- Container queries unsupported in a legacy target: keep media-query fallback behind `@supports (container-type: inline-size)`.
- Stakeholders demand device-specific pixel parity: reframe acceptance as "no failure patterns at 320–1440 px" — device-pixel parity is unmaintainable and unverifiable.

## Limitations

- 320 px minimum covers current mainstream phones; foldables and unusual aspect ratios need explicit spot checks, not assumptions.
- Container queries adapt to width only; height-based adaptation (e.g. sticky panels) still needs viewport queries or JS.
- Emulation misses real touch latency, safe-area insets (`env(safe-area-inset-*)`), and dynamic viewport height (`dvh`) — final pass on one real device is mandatory.

## Completion criteria

- Responsive contract recorded (min width, breakpoints + reasons, container-query list).
- Failure-pattern sweep passes at all five widths with dated evidence (screenshots or test run).
- No media-query font-size overrides; touch targets verified.
- One real-device pass completed (iOS Safari and/or Android Chrome) with issues fixed or filed.

Cross-reference: [../../../standards/ui-ux-standards.md](../../../standards/ui-ux-standards.md) for shared layout tokens and [../../../standards/accessibility-standards.md](../../../standards/accessibility-standards.md) for target-size floors.

```

## Task
Audit the provided pricing page (`input/pricing-page.html`) with the
responsive-design skill's failure-pattern sweep and produce a remediation
plan a developer can implement without making further decisions. Do not
rewrite the page; prescribe changes. Every fix must name the selector and
concrete values.

## Input

### File: input/pricing-page.html
```
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Pricing — Ledgerline</title>
<style>
  /* Ledgerline pricing page — handoff build 2025-11-12.
     Sprint history: desktop built in sprint 34; media queries patched in
     sprints 36-38 as mobile bug tickets arrived. No responsive contract
     was ever recorded. */
  * { box-sizing: border-box; }
  body {
    margin: 0; font-family: "Inter", system-ui, sans-serif;
    font-size: 16px; line-height: 1.5; color: #1c2430; background: #ffffff;
  }
  /* ---------- Header ---------- */
  .site-header { display: flex; align-items: center; gap: 24px; padding: 16px 32px; border-bottom: 1px solid #e4e9ef; }
  .logo { font-weight: 700; font-size: 20px; }
  .site-nav { display: flex; gap: 20px; }
  .site-nav a { color: #33445a; text-decoration: none; padding: 10px 6px; }
  .header-cta { margin-left: auto; background: #0d5bd0; color: #ffffff; padding: 10px 18px; border-radius: 6px; text-decoration: none; }
  /* ---------- Hero ---------- */
  .hero { padding: 64px 32px 32px; text-align: center; }
  .hero-img { width: 1180px; }   /* dashboard screenshot exported at 1180px */
  .hero h1 { font-size: 40px; margin: 24px 0 8px; }
  .hero .sub { color: #4a5a70; margin: 0 auto; max-width: 560px; }
  /* VAT primer tooltip */
  .help { position: relative; display: inline-block; }
  .help-trigger { color: #0d5bd0; text-decoration: underline; cursor: help; }
  .help-pop {
    display: none;
    position: absolute; top: 150%; left: 0;
    width: 260px;
    background: #12202f; color: #ffffff;
    padding: 12px; border-radius: 6px;
    font-size: 13px;
    z-index: 10;
  }
  .help-trigger:hover .help-pop { display: block; }
  /* ---------- Plan cards ---------- */
  .cards {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 24px;
    padding: 32px;
    max-width: 1200px;
    margin: 0 auto;
  }
  .card { border: 1px solid #dfe6ee; border-radius: 8px; padding: 24px; }
  .card h2 { font-size: 24px; margin: 0 0 4px; }
  .price { font-size: 32px; font-weight: 700; margin: 12px 0; }
  .card ul { padding-left: 20px; color: #4a5a70; }
  .card .pick { display: block; text-align: center; background: #0d5bd0; color: #ffffff; padding: 12px 0; border-radius: 6px; text-decoration: none; margin-top: 16px; }
  /* ---------- Add-on chips (clickable toggles) ---------- */
  .chips { display: flex; flex-wrap: wrap; padding: 0 32px 8px; max-width: 1200px; margin: 0 auto; }
  .chip {
    border: 1px solid #c9d4e0;
    border-radius: 999px;
    padding: 3px 8px;
    margin-right: 4px;
    margin-bottom: 4px;
    font-size: 13px;
    color: #33445a;
    cursor: pointer;
  }
  /* ---------- Comparison table ---------- */
  .compare-wrap { padding: 32px; max-width: 1200px; margin: 0 auto; }
  .compare-table {
    width: 100%;
    min-width: 980px;   /* sales wants every column on one line */
    border-collapse: collapse;
  }
  .compare-table th, .compare-table td {
    border: 1px solid #dfe6ee;
    padding: 10px 12px;
    text-align: left;
    font-size: 14px;
  }
  /* ---------- Breakpoints patched in over three sprints ---------- */
  @media (max-width: 900px) {
    .hero h1 { font-size: 34px; }
    .card h2 { font-size: 21px; }
  }
  @media (max-width: 768px) {
    .hero h1 { font-size: 30px; }
    body { font-size: 15px; }
  }
  @media (max-width: 640px) {
    .hero h1 { font-size: 26px; }
    .price { font-size: 28px; }
  }
  @media (max-width: 480px) {
    .hero h1 { font-size: 22px; }
    .cards { grid-template-columns: 1fr; padding: 16px; }
    .hero { padding-left: 16px; padding-right: 16px; }
    .compare-wrap { padding-left: 16px; padding-right: 16px; }
    .chips { padding-left: 16px; padding-right: 16px; }
  }
  @media (max-width: 360px) {
    .hero h1 { font-size: 20px; }
    body { font-size: 14px; }
  }
</style>
</head>
<body>
  <header class="site-header">
    <div class="logo">Ledgerline</div>
    <nav class="site-nav">
      <a href="/product">Product</a>
      <a href="/integrations">Integrations</a>
      <a href="/pricing">Pricing</a>
      <a href="/docs">Docs</a>
      <a href="/blog">Blog</a>
    </nav>
    <a class="header-cta" href="/signup">Start free trial</a>
  </header>

  <section class="hero">
    <h1>Simple pricing that scales with your books</h1>
    <p class="sub">Every plan includes bank feeds, double-entry ledgers, unlimited
      clients, and CSV export. Switch or cancel any time.</p>
    <img class="hero-img" src="/img/dashboard-hero@2x.png"
         alt="Ledgerline dashboard showing a cash-flow chart and invoice list"
         width="1180" height="620">
    <p>Questions about VAT reverse-charge?
      <span class="help"><span class="help-trigger" tabindex="0">Read the VAT primer
        <span class="help-pop">If your client is in another EU country and is
        VAT-registered, you charge 0% and they self-account. Keep their VAT ID on
        the invoice. Rates updated for 2025.</span></span></span>
    </p>
  </section>

  <section class="cards">
    <div class="card">
      <h2>Solo</h2>
      <div class="price">$12/mo</div>
      <ul><li>1 bookkeeper seat</li><li>60 invoices per month</li><li>2 bank feeds</li></ul>
      <a class="pick" href="/signup?plan=solo">Choose Solo</a>
    </div>
    <div class="card">
      <h2>Growth</h2>
      <div class="price">$29/mo</div>
      <ul><li>5 seats</li><li>Unlimited invoices</li><li>10 bank feeds</li><li>Recurring invoice runs</li></ul>
      <a class="pick" href="/signup?plan=growth">Choose Growth</a>
    </div>
    <div class="card">
      <h2>Firm</h2>
      <div class="price">$79/mo</div>
      <ul><li>25 seats</li><li>Multi-client ledgers</li><li>Audit log, 90 days</li></ul>
      <a class="pick" href="/signup?plan=firm">Choose Firm</a>
    </div>
  </section>

  <div class="chips">
    <button class="chip">Payroll +$29/mo</button>
    <button class="chip">Multi-currency +$19/mo</button>
    <button class="chip">Receipt OCR +$15/mo</button>
    <button class="chip">Priority support +$39/mo</button>
    <button class="chip">Practice analytics +$24/mo</button>
  </div>

  <section class="compare-wrap">
    <h2>Compare plans in detail</h2>
    <table class="compare-table">
      <thead>
        <tr><th>Feature</th><th>Solo</th><th>Growth</th><th>Firm</th><th>Accountant</th><th>Nonprofit</th></tr>
      </thead>
      <tbody>
        <tr><th>Monthly price</th><td>$12</td><td>$29</td><td>$79</td><td>$59</td><td>$9</td></tr>
        <tr><th>Invoices per month</th><td>60</td><td>Unlimited</td><td>Unlimited</td><td>Unlimited</td><td>60</td></tr>
        <tr><th>Seats included</th><td>1</td><td>5</td><td>25</td><td>10</td><td>2</td></tr>
        <tr><th>Bank feeds</th><td>2</td><td>10</td><td>Unlimited</td><td>Unlimited</td><td>2</td></tr>
        <tr><th>API access</th><td>—</td><td>Add-on</td><td>Included</td><td>Included</td><td>—</td></tr>
        <tr><th>Support SLA</th><td>Email, 48 h</td><td>Email, 24 h</td><td>4 h response</td><td>4 h response</td><td>Email, 48 h</td></tr>
        <tr><th>Branding removed</th><td>—</td><td>Included</td><td>Included</td><td>Included</td><td>—</td></tr>
        <tr><th>Audit log</th><td>—</td><td>—</td><td>90 days</td><td>90 days</td><td>—</td></tr>
      </tbody>
    </table>
  </section>

  <footer style="padding: 24px 32px; color: #4a5a70; border-top: 1px solid #e4e9ef;">
    Ledgerline Ltd · Prices exclude VAT · <a href="/legal">Terms</a>
  </footer>
</body>
</html>

```

## Required output
A Markdown document with exactly these sections:

1. `## Failure-pattern sweep` — a table with one row per failure pattern
   (horizontal scroll, cramped touch targets, hover-gated content,
   fixed-width media, squished tables, stacked buttons off-screen, text
   orphaning) and pass/fail at 320 / 375 / 768 / 1024 / 1440 px, judged
   against the actual code.
2. `## Findings` — numbered; each finding quotes the exact offending CSS,
   names the failure pattern, and gives the fix as selector + property +
   concrete value (e.g. an `overflow-x: auto` wrapper, one `clamp()` per
   type role, `44×44 px` targets with ≥8 px gaps).
3. `## Responsive contract` — labeled lines: `Min width supported:` (320 px),
   `Breakpoints:` (≤5, each with a content-derived reason, no device
   names), `Container-query candidates:` (which components), `Touch-target
   rule:` (state the 44×44 px minimum explicitly), `Hover/touch rule:`.

