# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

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
The Draftline workspace home (`input/workspace-home.html`) has no clear
primary action — users "click around and leave". Using the
visual-hierarchy skill's six-step analysis and lever system, diagnose the
layout and prescribe a hierarchy repair: one focal point, four-lever
assignments with numbers, spacing snapped to the 4/8 scale, progressive
disclosure to ≤7 primary items, and a priority list of at most 3 changes
first.

## Input

### File: input/workspace-home.html
```
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Home — Draftline</title>
<style>
  /* Draftline workspace home — current build.
     Complaint being investigated: "users don't start new projects; they
     click around and leave." Support quoted a user: "I honestly couldn't
     tell what I'm supposed to do here." */
  * { box-sizing: border-box; }
  body { margin: 0; font-family: "Inter", system-ui, sans-serif; color: #1c2430; background: #f7f9fc; }

  /* ---------- Top bar ---------- */
  .topbar { display: flex; align-items: center; gap: 16px; background: #ffffff; padding: 12px 24px; border-bottom: 1px solid #e4e9ef; }
  .logo { font-weight: 700; font-size: 18px; }
  .search { flex: 1; max-width: 420px; padding: 8px 12px; border: 1px solid #c9d4e0; border-radius: 6px; }
  .banner-upgrade {
    margin-left: auto;
    background: #0f62fe; color: #ffffff;
    font-size: 20px; font-weight: 700;
    padding: 14px 24px; border-radius: 8px;
    text-decoration: none;
  }
  .avatar { width: 36px; height: 36px; border-radius: 50%; background: #dfe6ee; }

  /* ---------- Main panel ---------- */
  .panel { max-width: 1200px; margin: 24px auto; background: #ffffff; border: 1px solid #e4e9ef; border-radius: 8px; padding: 30px; }
  .hero { padding: 8px 0; }
  .section-heading { font-size: 17px; font-weight: 700; margin: 0 0 4px; }
  .cta-row { margin-top: 4px; margin-bottom: 20px; }
  .cta-new-project {
    display: inline-block;
    background: #7fa6c9; color: #ffffff;
    font-size: 20px; font-weight: 700;
    padding: 12px 28px; border-radius: 8px;
    text-decoration: none;
  }

  /* ---------- Filters ---------- */
  .filter-row { display: flex; gap: 8px; margin-bottom: 16px; flex-wrap: wrap; }
  .chip { border: 1px solid #c9d4e0; border-radius: 999px; padding: 6px 12px; font-size: 13px; color: #33445a; background: #ffffff; }

  /* ---------- Project cards ---------- */
  .card-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
  .project-card { border: 1px solid #e4e9ef; border-radius: 8px; padding: 16px; background: #ffffff; }
  .card-title { font-size: 16px; font-weight: 600; margin: 0 0 4px; }
  .summary { font-size: 15px; color: #55637a; margin: 0; }
  .meta-row { margin-top: 6px; font-size: 13px; color: #7b8798; display: flex; gap: 8px; }
</style>
</head>
<body>
  <header class="topbar">
    <div class="logo">Draftline</div>
    <input class="search" type="search" placeholder="Search projects, docs, people…">
    <a class="banner-upgrade" href="/upgrade">Upgrade to Pro — 30% off</a>
    <div class="avatar" aria-label="Account menu for Dana"></div>
  </header>

  <main class="panel">
    <div class="hero">
      <h1 class="section-heading">Welcome back, Dana</h1>
      <div class="cta-row">
        <a class="cta-new-project" href="/projects/new">New project</a>
      </div>
    </div>

    <div class="filter-row">
      <button class="chip">All</button>
      <button class="chip">Active</button>
      <button class="chip">Drafts</button>
      <button class="chip">Shared with me</button>
      <button class="chip">Archived</button>
    </div>

    <div class="card-grid">
      <div class="project-card">
        <h2 class="card-title">Q4 launch plan</h2>
        <p class="summary">Launch checklist, owner matrix, and rollout dates for the November release.</p>
        <div class="meta-row"><span>Edited 2 h ago</span><span>·</span><span>4 members</span></div>
      </div>
      <div class="project-card">
        <h2 class="card-title">Website revamp</h2>
        <p class="summary">Copy and layout rework for the marketing site; pending brand review.</p>
        <div class="meta-row"><span>Edited 5 h ago</span><span>·</span><span>6 members</span></div>
      </div>
      <div class="project-card">
        <h2 class="card-title">Mobile onboarding</h2>
        <p class="summary">First-run flow screens and copy variants for iOS and Android.</p>
        <div class="meta-row"><span>Edited yesterday</span><span>·</span><span>3 members</span></div>
      </div>
      <div class="project-card">
        <h2 class="card-title">Pricing experiments</h2>
        <p class="summary">Hypotheses and result logs for the annual-plan discount tests.</p>
        <div class="meta-row"><span>Edited yesterday</span><span>·</span><span>2 members</span></div>
      </div>
      <div class="project-card">
        <h2 class="card-title">Support macros</h2>
        <p class="summary">Reusable reply templates with tone guidelines and when-to-use notes.</p>
        <div class="meta-row"><span>Edited 2 days ago</span><span>·</span><span>5 members</span></div>
      </div>
      <div class="project-card">
        <h2 class="card-title">Design tokens</h2>
        <p class="summary">Color, spacing, and type token source of truth with export scripts.</p>
        <div class="meta-row"><span>Edited 2 days ago</span><span>·</span><span>3 members</span></div>
      </div>
      <div class="project-card">
        <h2 class="card-title">Churn interviews</h2>
        <p class="summary">Notes and tags from 14 exit interviews with canceled accounts.</p>
        <div class="meta-row"><span>Edited 3 days ago</span><span>·</span><span>4 members</span></div>
      </div>
      <div class="project-card">
        <h2 class="card-title">API docs v2</h2>
        <p class="summary">Reference pages for the v2 endpoints, including auth and webhooks.</p>
        <div class="meta-row"><span>Edited 3 days ago</span><span>·</span><span>7 members</span></div>
      </div>
      <div class="project-card">
        <h2 class="card-title">Migration runbook</h2>
        <p class="summary">Step-by-step plan for moving legacy workspaces to the new storage layer.</p>
        <div class="meta-row"><span>Edited 4 days ago</span><span>·</span><span>2 members</span></div>
      </div>
      <div class="project-card">
        <h2 class="card-title">Brand refresh</h2>
        <p class="summary">Logo explorations, palette candidates, and illustration direction.</p>
        <div class="meta-row"><span>Edited 5 days ago</span><span>·</span><span>5 members</span></div>
      </div>
      <div class="project-card">
        <h2 class="card-title">Sales one-pager</h2>
        <p class="summary">Objection-handling sheet and feature grid for outbound campaigns.</p>
        <div class="meta-row"><span>Edited 6 days ago</span><span>·</span><span>2 members</span></div>
      </div>
      <div class="project-card">
        <h2 class="card-title">Roadmap 2026</h2>
        <p class="summary">Draft quarterly themes with dependency notes and open bets.</p>
        <div class="meta-row"><span>Edited 1 week ago</span><span>·</span><span>8 members</span></div>
      </div>
    </div>
  </main>

  <aside style="max-width:1200px;margin:0 auto 48px;display:flex;gap:16px;">
    <a href="/invite" style="border:1px solid #c9d4e0;border-radius:8px;padding:12px 16px;color:#33445a;text-decoration:none;">Invite a teammate →</a>
    <a href="/templates" style="border:1px solid #c9d4e0;border-radius:8px;padding:12px 16px;color:#33445a;text-decoration:none;">Browse templates →</a>
  </aside>
</body>
</html>

```

## Required output
A Markdown document with exactly these sections:

1. `## Focal point` — the single element that gets max visual weight
   after the fix (named by selector), the scan-pattern call (Z or F) for
   this viewport, and what survives the squint test.
2. `## Lever assignment` — a table: Element | Size (px and the ≥1.2×
   ratio to the adjacent level) | Contrast (ratio and colors, focal ≥4.5:1)
   | Position | Whitespace (padding values from the 4/8 scale).
3. `## Spacing and disclosure fixes` — each off-scale value in the page
   (with its selector) snapped to the nearest 4/8-scale step; the plan
   for getting primary items ≤7 (what moves behind "More"/a second step)
   while keeping disclosed items reachable.
4. `## Priority fixes` — at most 3 changes first, ordered by lever
   strength (size → contrast → whitespace → position), each naming the
   selector and the concrete value; deferred fixes listed separately;
   one line on the 375 px re-check.

