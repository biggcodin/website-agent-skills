# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: ui-ux/ui-ux-critique
```markdown
---
name: ui-ux-critique
description: >-
  Runs structured design reviews: heuristic evaluation based on Nielsen's ten
  usability heuristics, consistency inspection across screens, implementation
  versus design verification, severity rating on a 0-4 scale, and a standard
  findings report format. Use when auditing an existing product or prototype
  for usability problems, reviewing a build against designs, preparing a
  pre-launch quality review, or producing a prioritized list of UX defects.
license: MIT
metadata:
  domain: ui-ux
  version: "1.0.0"
  author: website-agent-skills
  tags: ux-critique, heuristic-evaluation, usability-audit, severity-rating, design-review
  related: interaction-design, visual-hierarchy, ux-research
---

# UI/UX Critique

This skill produces a professional-grade design review without users: a heuristic evaluation walking the ten usability heuristics, a consistency inspection across screens, an implementation-versus-design verification pass, and a findings report where every issue carries a severity 0–4 rating, evidence, and a recommendation. It complements rather than replaces research — expert review finds different defects than user testing. For interaction-level specs that fixes should conform to, see interaction-design; for layout rules, visual-hierarchy. The full rubric with scoring anchors lives in [references/critique-rubric.md](references/critique-rubric.md).

## When to use

- Pre-launch or pre-handoff review of a feature, page, or whole product.
- A build needs verification against designs (pixel/behavior parity).
- Quick quality gate when no budget exists for user testing.
- Triaging "the app feels off" complaints into concrete, ranked defects.
- Trigger keywords: design review, heuristic evaluation, usability audit, consistency check, severity, findings report, QA critique, expert review.

## When not to use

- Discovering whether users can complete tasks at all — only ux-research (usability testing) answers that; critique finds likely problems, not measured behavior.
- Designing new interaction specs — that is interaction-design work.
- Measuring conversion lift — conversion-design experiments, not inspection.

## Prerequisites

- Scope definition: flows/screens in and out (a full-product audit without scope produces shallow coverage).
- Access: a working build (staging or local), designs (if any exist), and the ability to screenshot.
- The rubric: [references/critique-rubric.md](references/critique-rubric.md) with heuristics table and severity anchors.
- 90–120 minutes of uninterrupted time for a medium scope (5–10 screens); two reviewers double coverage but must debrief to merge findings.

## Procedure

1. **Define scope and tasks**: list 5–8 core tasks for the in-scope flows ("sign up", "invite teammate", "export report"). Every screen reachable during those tasks is in scope; log unreachable screens as out-of-scope, not as findings.
2. **First pass — free exploration** (15 min): walk all tasks cold, no rubric. Note surprises only; this pass catches "feel" problems the structured pass later rationalizes away.
3. **Second pass — heuristic evaluation**: walk each task again, this time checking each of the 10 heuristics per screen (full table in the rubric reference): visibility of system status; match with the real world; user control and freedom; consistency and standards; error prevention; recognition over recall; flexibility and efficiency; aesthetic and minimalist design; help users recognize/recover from errors; help and documentation. Log an issue when a screen violates a heuristic — cite the exact screen state and what you observed.
4. **Third pass — consistency inspection**: build a screen inventory table (element × screens): button styles, page titles, date formats, empty states, spacing patterns, terminology (same object = same word everywhere). Any element with ≥2 variants in equivalent contexts is a finding; prefer the majority pattern as the recommendation.
5. **Fourth pass — implementation vs design verification** (only if designs exist): compare side by side at 1366×768 and 375×667. Classify each difference: intentional adaptation (responsive reflow — acceptable), drift (spacing/type off-token — finding), or omission (state/element missing — finding). Verify all 8 interaction states exist per component (interaction-design matrix).
6. **Rate severity for every finding** using the 0–4 scale with the three factors (anchors in the rubric): frequency (every user / common / rare), impact (blocks task / slows task / cosmetic), persistence (recurring / one-off). Rating = worst of the three factor levels; a blocking-but-rare bug is not severity 4.
7. **Deduplicate and cluster**: merge duplicates found under different heuristics; keep one canonical finding per problem with all heuristic tags. Expect 20–40 raw findings for a 5–10 screen scope, deduplicating to 12–25.
8. **Write the report** in the standard format: header (scope, date, reviewer, method, build version); executive summary (≤5 bullets: overall state + top 3 risks); findings table sorted by severity descending (columns: ID, screen, heuristic(s), severity, description with evidence screenshot ref, recommendation); top-5 priority fixes; appendix (raw notes). Findings with severity ≤1 go in the appendix only.
9. **Calibrate with a second opinion when possible**: one other reviewer rates the top 5 findings; disagreement ≥2 severity levels gets re-rated against the anchors together.
10. **Deliver with a decision ask**: proposed fix order for the top 5, estimated effort band per fix (S <2 h / M <2 d / L >2 d), and what was NOT reviewed — scope honesty prevents false confidence.

### Worked findings rows

| ID | Screen | Heuristic | Sev | Description + evidence | Recommendation | Effort |
|---|---|---|---|---|---|---|
| F01 | Checkout | H5, H9 | 4 | Double-click submits two orders; no in-flight disable (reproduced 2/2 attempts, screenshots ref) | Disable button during request; add idempotency key | M |
| F02 | All tables | H4 | 2 | Dates shown as "2024/03/05" on 3 screens, "Mar 5" on 2 others | Adopt ISO in data views, locale in prose; add token/rule | S |
| F03 | Onboarding | H1 | 3 | 4-step wizard shows no progress; pilot users asked "how many steps left?" | Add "Step x of 4" + progress indicator | S |

### Pre-flight checklist

- [ ] Scope sentence approved (flows in, flows out)
- [ ] Working build reachable; screenshots possible
- [ ] 5–8 core tasks listed
- [ ] Rubric open: [references/critique-rubric.md](references/critique-rubric.md)
- [ ] Time blocked: 90–120 min for medium scope
- [ ] Second reviewer optional but recommended for the top-5 rating

## Decision guidance

| Finding type | Evidence required | Typical severity | Recommendation style |
|---|---|---|---|
| Task-blocking defect | Steps to reproduce | 4 | Fix now, before any polish work |
| Repeated confusion point | Screen state + what's ambiguous | 3 | Redesign element per interaction-design |
| Inconsistent element | Inventory row with ≥2 variants | 2–3 | Adopt majority pattern; add to design-systems backlog |
| Missing state (empty/error/loading) | Component state matrix gap | 2–3 | Fill matrix; implement |
| Off-token spacing/type drift | Side-by-side measurement | 1–2 | Token fix; lint rule |
| Cosmetic alignment issue | Screenshot annotation | 0–1 | Batch into polish pass |
| A11y violation (contrast, focus, labels) | Tool output + threshold | 2–3, 4 if blocking | Fix per accessibility standards |

| Review condition | Method choice |
|---|---|
| No designs exist | Heuristic + consistency passes only |
| Designs exist, build staged | All four passes including verification |
| Prototype only, no build | Heuristic pass on prototype; defer verification |
| Time <45 min | Top-5 heuristic screeners only (task-blocking, error recovery, missing states) |

## Verification

- Every finding cites a screen state and heuristic; zero findings without evidence references.
- Every severity justified against the rubric anchors (one line each in the appendix).
- Consistency inventory table complete for in-scope screens; ≥2-variant rows all have findings or documented rationale.
- Report follows the standard format; executive summary ≤5 bullets; findings sorted by severity.
- Out-of-scope areas listed explicitly in the header.
- If second reviewer participated: disagreements ≥2 levels re-rated and resolved.

## Failure handling

- Findings flood (50+ for small scope): you are logging observations, not issues — apply the violation bar ("would this slow or block a motivated first-time user?"); re-rating usually lands at 12–25.
- No designs exist for comparison: skip pass 4; consistency inspection becomes the de facto design reference — recommend the majority pattern per element.
- Reviewer fatigue after pass 3: schedule passes in separate sessions (max 2 per sitting); a tired reviewer rates severity 1 items as 3.
- Stakeholders dismiss severity ratings: replay the anchor definitions from the rubric; if the dispute is about impact, run the disputed case with 3 users — measured behavior outranks expert opinion.

## Limitations

- Expert review finds "likely" problems; it cannot measure task success or time — pair with usability testing for high-stakes launches.
- Single-reviewer consistency judgments risk blind spots for product-specific conventions; verify against design-systems docs when they exist.
- The 0–4 scale compresses nuance; use the three severity factors, not a raw number, when communicating urgency.

## Completion criteria

- Report delivered in the standard format with deduplicated, severity-sorted findings.
- Top-5 priority fixes have owners and effort bands; fix order proposed.
- Scope boundaries and unreviewed areas stated in the report header.
- Raw notes and screenshots archived with the report for follow-up verification.

Cross-reference: [../../../standards/ui-ux-standards.md](../../../standards/ui-ux-standards.md) for the conventions critique enforces, and [../../../standards/accessibility-standards.md](../../../standards/accessibility-standards.md) for the accessibility checks embedded in pass 4.

```

### SKILL: ui-ux/visual-hierarchy
```markdown
---
name: visual-hierarchy
description: >-
  Establishes visual hierarchy using focal points, size, contrast, position,
  and whitespace levers, 12-column layout grids, 4/8px spacing scales, Z and F
  scan patterns, and progressive disclosure, including a fast visual analysis
  procedure for screenshots or code. Use when a layout needs a clear primary
  action, feels cluttered or flat, needs spacing or grid decisions, or when
  reviewing whether users will see the most important element first.
license: MIT
metadata:
  domain: ui-ux
  version: "1.0.0"
  author: website-agent-skills
  tags: visual-hierarchy, layout-grid, spacing, focal-point, scan-patterns, progressive-disclosure
  related: typography-systems, color-systems, landing-page-design
---

# Visual Hierarchy

This skill makes hierarchy a mechanical decision instead of taste: pick one focal point per viewport, then rank every remaining element with four levers (size, contrast, position, whitespace), place elements on a 12-column grid with a 4/8-based spacing scale, and hide depth behind progressive disclosure. It includes a six-step visual analysis procedure for screenshots or code, so an agent can diagnose "flat" or "cluttered" layouts and prescribe specific fixes. Type sizes are specified in typography-systems; color values in color-systems.

## When to use

- A page or screen feels visually flat, noisy, or has no clear entry point.
- Users miss the primary action or key content (found via 5-second tests or drop-off data).
- Building a new layout: grid, gutters, and spacing scale must be fixed first.
- Deciding what to show now versus behind a click — progressive disclosure.
- Trigger keywords: hierarchy, focal point, squint test, grid, gutter, whitespace, scan pattern, Z-pattern, F-pattern, progressive disclosure, visual weight.

## When not to use

- Choosing what a control does when pressed — interaction-design.
- Reading behavior over a multi-step flow — user-journey-mapping.
- Type scale ratios and font stacks — typography-systems (this skill consumes its outputs).
- Quantitative layout experiments — conversion-design (A/B the result instead).

## Prerequisites

- One viewport to design (or a screenshot/code of it) and one defined primary goal for it.
- The ranked list of content elements: which is #1, #2, #3 in importance. If unknown, get it from the product owner or journey map before touching layout.
- A spacing scale and grid defined in code or tokens (see step 2 defaults).
- Contrast checking available (any WCAG contrast tool; see [../../../standards/accessibility-standards.md](../../../standards/accessibility-standards.md)).

## Procedure

1. **Name the single focal point.** Exactly one element per viewport gets highest weight: on landing heroes the primary CTA; on dashboards the headline KPI; on forms the submit action at the end of the scan. Two elements with equal max weight = broken hierarchy; demote one now.
2. **Fix the layout grid**: 12 columns, desktop gutter 24 px, tablet 20 px, mobile 4 columns with 16 px gutter; content max-width 1200–1440 px, page side padding 16 px mobile / 32 px desktop. Record these as tokens before placing content.
3. **Fix the spacing scale**: base unit 4 px, practical steps 4/8/12/16/24/32/48/64/96. Rule: intra-component padding uses small steps (8/12/16), between related components 24, between sections 48–96. Adjacent elements must always differ by a step — same padding everywhere reads as "no structure".
4. **Rank remaining elements with four levers** (strongest first, apply at least two per element): Size — adjacent levels differ ≥1.25× in area or ≥1.2× in font size; Contrast — focal ≥4.5:1, secondary text ≥4.5:1, de-emphasized ≥3:1 and at least one step lighter; Position — top-left start for action scanning, center for single-message heroes; Whitespace — the focal point gets 1.5–2× the surrounding padding.
5. **Choose the scan pattern**: Z-pattern for low-text pages (hero, landing, dashboard overview) — put logo top-left, primary action top-right and bottom-right; F-pattern for text-heavy pages (docs, listings, results) — put decisions at line starts, front-load headings. Never mix both on one page.
6. **Apply progressive disclosure**: show ≤7 primary items per level; move advanced/rare options behind "More", accordions, or step 2 of a wizard. Rule of thumb: 80% of sessions need ≤3 primary choices — if the top task requires seeing item #9, the disclosure is wrong.
7. **Run the squint test** (or blur the screenshot): you must still identify the focal point and the page's purpose. If the blur flattens everything, increase one lever on the focal element and one down-lever on the noisiest element.
8. **Audit spacing consistency**: every gap on the page maps to a scale step; off-scale values (e.g. 18 px, 30 px) get snapped up or down to the nearest step.
9. **Re-verify on mobile**: the focal point must survive at 375 px width — if it collapses, redesign stacking order so the focal element is first in DOM order.

### Quick visual analysis procedure (screenshot or code)

1. Squint or blur: what survives? Name it — that is the current focal point.
2. Count focal points: >1 dominant element confirms "cluttered"; 0 dominant elements confirms "flat".
3. Trace the scan path you actually took (2–3 s): does it hit the primary goal first? If no, reposition or upsize.
4. Measure contrast of focal vs surrounding (≥1 step apart on your scale).
5. Grep code for spacing values: list unique margin/padding numbers; off-scale values = inconsistency debt.
6. Prescribe: pick levers from step 4, in order size → contrast → whitespace → position; change at most 3 things, then re-test.

### Spacing scale reference (4/8 base)

| Step | px | Typical use |
|---|---|---|
| 1 | 4 | icon↔label, chip internal padding |
| 2 | 8 | intra-component (label↔input, list item padding) |
| 3 | 12 | compact component padding, tight grids |
| 4 | 16 | standard component padding, mobile gutter |
| 6 | 24 | between related components, desktop gutter |
| 8 | 32 | card padding, form section separation |
| 12 | 48 | between sections (tight rhythm) |
| 16 | 64 | between sections |
| 24 | 96 | between major page sections |

### Worked lever assignment (hero viewport)

1. Goal: trial signup. Focal = primary CTA button.
2. Size: CTA 48 px tall vs secondary links 40 px; headline clamp(2rem→2.5rem) vs subhead 1.25rem — adjacent levels ≥1.2×.
3. Contrast: CTA filled `action-primary-bg` (white text ≥4.5:1); secondary links border-only; tertiary help text one step lighter (≥4.5:1 maintained).
4. Position: CTA bottom-right end of Z-path; headline top-left start.
5. Whitespace: 24 px padding around CTA block; headline block 32 px above the fold line.
6. Squint test: only the filled button and the headline survive → correct.

## Decision guidance

| Symptom | Likely cause | First lever to pull |
|---|---|---|
| "Everything screams equally" | 2+ max-weight elements | Demote all but the goal-relevant one |
| "Nothing stands out" | Uniform sizes/contrast | Size step ≥1.25× on the focal element |
| "Feels cramped" | Padding <8 px everywhere | Whitespace: 24 px between components |
| "Users miss the CTA" | Position/contrast, not size | Move into Z end-point + ≥4.5:1 contrast |
| "Page feels busy" | >7 primary items | Progressive disclosure for items 8+ |
| "Mobile loses the message" | DOM order ≠ priority order | Reorder stack, focal first at 375 px |
| "Long page feels endless" | Uniform section rhythm | Alternate section spacing 48/96 px |

## Verification

- Exactly one focal point per viewport, confirmed by squint test.
- Every font-size ratio between adjacent hierarchy levels ≥1.2×.
- All gaps map to the 4/8 scale; a grep for px values finds zero off-scale numbers.
- Grid: content aligns to 12 columns (4 on mobile); gutters match the token set.
- Primary items per level ≤7; advanced controls disclosed behind a second step.
- Contrast ratios pass the accessibility thresholds (4.5:1 body, 3:1 large/UI).

## Failure handling

- Focal point contested by stakeholders: run a 5-second test (ux-research) with 10 people; the element named first wins; freeze for one release cycle.
- Dense data page cannot disclose anything (e.g. monitoring): switch to dashboard-design patterns (overview-then-detail) rather than forcing hiding.
- Whitespace budget conflicts with "above the fold" pressure: compress copy and images before compressing spacing; spacing <16 px between sections is a defect, not a compromise.
- Fix list exceeds 3 changes: re-rank by lever strength and defer the rest; partial hierarchy beats scattered tweaks.

## Limitations

- Scan-pattern rules (Z/F) are heuristics for Western left-to-right reading; RTL layouts mirror them.
- Squint analysis is perceptual and reviewer-dependent; pair with a 5-second test when stakes are high.
- The 12-column grid is a default, not a law — editorial layouts may justify 6 or 16 columns, but must state why.
- Progressive disclosure hides findability: anything disclosed must be reachable by search or persistent entry point.

## Completion criteria

- Focal point, grid, spacing scale, and lever assignments are recorded as tokens or a spec table.
- Squint test, spacing grep, and contrast check all pass.
- Mobile re-check passes at 375 px.
- Any deferred fixes are listed with owners; the layout is signed off for build.

Cross-reference: [../../../standards/ui-ux-standards.md](../../../standards/ui-ux-standards.md) for the shared layout and spacing conventions.

```

## Task
You are reviewing a landing-page hero section for a SaaS product ("Nimbus",
cloud notes for teams). Apply the `ui-ux-critique` skill (with the
`visual-hierarchy` skill's concepts) to the provided HTML/CSS. Produce a
structured critique that identifies the concrete design defects present in
the code, explains the impact of each, and gives prioritized, actionable
recommendations with specific values (sizes, ratios, spacing).

## Input

### File: input/hero-page.html
```
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Nimbus - Cloud notes for teams</title>
<style>
  .hero {
    background: linear-gradient(120deg, #7f5af0 0%, #2cb67d 55%, #f5f0ff 100%);
    padding: 40px;
  }
  .hero h1 { font-size: 22px; color: #f5f0ff; margin: 0 0 8px; }
  .hero h2 { font-size: 34px; color: #ffffff; margin: 0 0 16px; }
  .hero p  {
    font-size: 17px;
    line-height: 1.3;
    color: #f5f0ff;
    max-width: 110ch;
    text-align: justify;
  }
  .btn-primary {
    background: #f5f0ff;
    color: #d9d4e8;
    padding: 10px 18px;
    border: 0;
    font-size: 15px;
  }
  .btn-secondary {
    background: #16161a;
    color: #ffffff;
    padding: 10px 18px;
    border: 0;
    font-size: 15px;
    font-weight: 700;
  }
  .hero { padding: 24px; }
  section { padding: 37px 12px; }
</style>
</head>
<body>
  <section class="hero">
    <h1>Nimbus</h1>
    <h2>Cloud notes that keep your whole team in sync</h2>
    <p>
      Nimbus is a cloud-based note taking application for teams of all sizes
      which brings documents, meeting notes, and project knowledge into one
      shared workspace. Your team can create pages, organize them into
      nested workspaces, assign follow-up items inside any note, and search
      across everything instantly. granular permissions let you decide who
      can view, comment on, or edit each workspace, so sensitive material
      stays private while the rest of the team collaborates openly. Nimbus
      also syncs in real time across desktop and mobile, keeps a full
      version history for every page, and integrates with the calendar and
      chat tools your team already uses, which means fewer context switches
      during a busy working day.
    </p>
    <button class="btn-primary">Submit</button>
    <button class="btn-secondary">Get started free</button>
  </section>
</body>
</html>

```

## Required output
A Markdown document with exactly these sections:

1. `## Critique` — findings grouped by theme (hierarchy, legibility,
   interaction, spacing).
2. `## Recommendations` — numbered, priority-ordered fixes; each fix names
   the CSS selector/element, the concrete change (with values), and the
   expected impact.
3. `## Priority summary` — a small table mapping each finding to a priority
   (P1/P2/P3).

