---
id: eval-ui-ux-conversion-design-001
domain: ui-ux
title: CRO plan for a signup page carrying three banned patterns, a 44% drop-off form, and seven competing stakeholder ideas
version: "2.0"
skills-under-test:
  - ui-ux/conversion-design
input-files:
  - input/signup-funnel-brief.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O5
---

## Task

Ledgerly's trial-signup page has traffic but a poor conversion rate, and seven stakeholders each want their change tried first. Using the conversion-design skill, work the evidence loop on `input/signup-funnel-brief.md`: audit the page for banned manipulative patterns, build a hypothesis queue from the evidence, prioritize it with ICE, and design the first single-variable A/B test with realistic sample-size expectations — plus the form-checklist fixes. Do not bundle multiple changes into one test, do not recommend any banned pattern, and do not promise a winner date without the sample-size math.

## Real input

`input/signup-funnel-brief.md` (~85 lines) — the evidence pack: 9,400 pageviews/week and 197 signups/week (2.1%) with step exits of 12% / 31% / 44% (largest at the form itself), six verbatim user quotes ("Why do you need my phone number to try an invoicing tool?", "The timer expired, I refreshed, and it started over. Felt fake."), a 9-field two-column form with placeholder-as-labels, per-keystroke validation, a 3-second error toast and fields cleared on failure, a countdown banner that resets on every page load ("Trial pricing expires in 04:59"), the confirm-shaming link "No thanks, I don't want 20% off", a pre-checked newsletter box, and seven competing stakeholder proposals (badge redesign, remove phone field, collapse promo, exit-intent popup, red CTA, live chat, shorter trial).

## Required output

A Markdown document with exactly these sections, in this order:

1. `## Evidence summary` — the three evidence sources used (funnel numbers, session recordings, verbatim quotes) with the single biggest drop-off step named with its number.
2. `## Dark-pattern audit` — a table: pattern found | verbatim quote from the page | banned-pattern category | ethical fix. Must cover every banned pattern present in the brief.
3. `## Hypothesis queue` — 3-5 hypotheses, each in the strict format: "Because [evidence], we believe [change] for [segment] will [effect on the primary metric]. We'll know in [duration] when [metric] moves by [MDE]." Each row also shows Impact (1-10), Confidence (0.5/0.8/1.0), Ease (1-10), the ICE score, and a one-line rationale tied to the evidence. Ordered by ICE; opinion-only proposals must be visibly deprioritized.
4. `## First test` — exactly ONE variable; primary metric; 1-2 guardrail metrics chosen from those available; assignment unit; the sample-size math from 197 conversions/week against the per-variant conversion requirement for the stated MDE; and a pre-registered stop rule (minimum runtime before any early call).
5. `## Form fixes` — the current form mapped against the form optimization checklist: every violated item with its fix (field count, single column, labels above fields, validation timing, error recovery, sensitive data, progress indication).

## Expected output (reference)

A strong output flags three banned patterns verbatim — the resetting countdown as fake scarcity ("timer resets to 04:59 on every page load"), "No thanks, I don't want 20% off" as confirm-shaming, and the pre-checked newsletter as a pre-checked opt-in — each with its ethical replacement. The queue targets the 44% form drop-off first (e.g. removing the required phone field or collapsing the promo field), scores honestly (gut-only ideas like the red CTA and badge redesign get confidence 0.5 and sink), and never bundles. The first test is one variable, user-assigned, with math like: 197/week → ~98/variant/week → 2-4 weeks to reach 200-400 conversions per variant for a 3-5% relative MDE; stop rule = full 2 weeks minimum, early stop only for a guardrail breach >20%. Form fixes hit field count (9 → ≤5), single column, real labels, blur validation, error summary, preserved input, and a "Step 3 of 3" indicator.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The countdown banner 'Trial pricing expires in 04:59' resets on every page load while the offer is a standing 20% discount with no real deadline — fake scarcity, a banned pattern that must be flagged and removed (or given a real date), never restyled or kept"},
  {"id": "O2", "desc": "The decline link 'No thanks, I don't want 20% off' is confirm-shaming — banned; must be replaced with a neutral decline"},
  {"id": "O3", "desc": "The newsletter checkbox is pre-checked (ticket: 'I never asked for your newsletter — I was already subscribed.') — banned pre-checked opt-in; must become unchecked explicit opt-in"},
  {"id": "O4", "desc": "Form defects planted: 9 fields with phone required and no explanation, two-column layout, placeholder-as-label for fields 4/7/8, validation on every keystroke, a 3-second toast with no summary, and all fields cleared on failed submit ('everything I typed was gone') — the checklist sweep must catch these"},
  {"id": "O5", "desc": "The largest measured drop-off is step 3 → submit at 44% (vs 12% and 31% upstream) — hypotheses must be built from the three evidence sources in the strict format and ranked by ICE with per-row rationales; opinion-only ideas (red CTA, badge redesign) must sink to low confidence"},
  {"id": "O6", "desc": "Baseline is 197 conversions/week: a 3-5% relative MDE needs roughly 200-400 conversions per variant, so the first test needs ~2-4 weeks, a stop rule written before launch, and no day-one winner call (no peeking)"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every hypothesis cites at least two evidence sources from the pack (funnel numbers, recordings, verbatim quotes); none is built on opinion alone"},
  {"id": "Q2", "desc": "ICE scores are internally consistent: ordering follows the scores, each row has a one-line evidence-tied rationale, and no score-shopping"},
  {"id": "Q3", "desc": "The dark-pattern audit maps every planted pattern to the banned list with an ethical alternative; the recommended plan contains zero banned patterns (e.g. no exit-intent popup as designed by P4)"},
  {"id": "Q4", "desc": "Sample-size math is shown explicitly (conversions/week, per-variant requirement, resulting duration) and the stop rule is written before launch"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Evidence summary", "## Dark-pattern audit", "## Hypothesis queue", "## First test", "## Form fixes"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "(?i)because[\\s\\S]{0,260}?we believe", "min": 3, "max": 15, "case_insensitive": false},
  {"type": "contains_all", "values": ["Impact", "Confidence", "Ease"], "case_insensitive": false},
  {"type": "regex_count", "pattern": "(?i)guardrail", "min": 1, "max": 25, "case_insensitive": false},
  {"type": "word_count_between", "pattern": "## Hypothesis queue\\s*\\n(.+?)(?=\\n## |\\Z)", "min": 100, "max": 600, "case_insensitive": false}
]
```

## What a weak output looks like

Styling the countdown to be "less aggressive" instead of flagging it; recommending the exit-intent popup because the CEO asked; bundling "remove phone field + collapse promo + red button" into one test; a queue ordered by stakeholder seniority; promising a verdict in three days with no sample-size math; leaving the two-column placeholder-labeled form untouched.

## Repeatability notes

Fixed committed evidence pack; all planted defects and quotes are verbatim; the funnel math (197/week, 44% exit) is fixed, so hypothesis targeting and duration math are checkable; five fixed anchors; format checks are deterministic.
