# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: ui-ux/conversion-design
```markdown
---
name: conversion-design
description: >-
  Runs conversion rate optimization: hypothesis formation from evidence, ICE
  prioritization, A/B test design with sample size awareness and one-variable
  discipline, persuasive principles applied ethically (social proof, scarcity,
  friction reduction), and a form optimization checklist. Use when a funnel
  or page underperforms, when planning experiments, when deciding which
  changes to test first, or when auditing flows for friction and dark
  patterns.
license: MIT
metadata:
  domain: ui-ux
  version: "1.0.0"
  author: website-agent-skills
  tags: conversion-design, cro, ab-testing, ice-scoring, friction, dark-patterns, form-optimization
  related: landing-page-design, ux-research, dashboard-design
---

# Conversion Design

This skill operationalizes CRO as an evidence loop: turn analytics anomalies and research findings into falsifiable hypotheses, rank them by ICE score, design one-variable A/B tests with realistic sample-size expectations, and apply persuasive principles within ethical limits (a dark-pattern list with banned practices). The baseline page structure comes from landing-page-design; user evidence from ux-research; funnel numbers are read with dashboard-design.

## When to use

- A page or funnel has traffic but low conversion, or a change shipped and results are disputed.
- Multiple proposed improvements compete for a finite experiment budget.
- Planning an A/B test: what to measure, how long to run, when to call it.
- Auditing a signup/checkout form for friction or manipulative patterns.
- Trigger keywords: CRO, conversion rate, hypothesis, ICE score, A/B test, sample size, friction, social proof, scarcity, dark pattern, form fields, checkout.

## When not to use

- Building the page's section structure from scratch — landing-page-design (then optimize it with this skill).
- Discovering user needs without existing traffic/funnel data — ux-research.
- Reading the funnel numbers themselves — dashboard-design defines the overview.

## Prerequisites

- Baseline numbers: current conversion rate, weekly traffic/exposure, and weekly conversions at the step being tested (per variant, not per session).
- An analytics event on the primary action (the same event, everywhere the CTA repeats).
- A test tool or feature-flag system with deterministic user assignment (no flicker, no cross-device leakage tolerance documented).
- The ethical rulebook agreed: scarcity/urgency claims must be real and verifiable; banned patterns listed below are non-negotiable.

## Procedure

1. **Mine evidence before proposing anything**: funnel drop-off rates per step (largest step first), session recordings or scroll maps of the failing step, and ≥5 user quotes (support tickets, reviews, usability sessions). Three evidence sources minimum — a hypothesis built on opinion alone gets ICE confidence 0.5 max.
2. **Formulate hypotheses in the strict format**: "Because [evidence], we believe [change] for [segment] will [effect on primary metric]. We'll know in [duration] when [metric] moves by [MDE]." No format, no queue entry.
3. **Score the queue with ICE**: Impact (1–10: size of metric effect if it works), Confidence (0.5 = gut, 0.8 = data from analogous evidence, 1.0 = direct evidence on this page), Ease (1–10, 10 = one-line copy change). ICE = (I × C × E) / normalization to 0–10. Work on the top score; document each score's rationale in one line to prevent score-shopping.
4. **Design the A/B test**: one variable per test (headline OR button color OR field count — never a "redesign" bundle; bundles are unattributable). Define: primary metric, guardrail metrics (e.g. refund rate, bounce), assignment unit (user, not session), and stop rule written BEFORE launch.
5. **Check sample size before promising dates**: rule of thumb — you need ≥~200–400 conversions per variant for small effects (3–5% relative MDE) and ≥1,000 for subtle ones (≤2%); low-traffic pages (<100 conversions/week) are candidate-limited: test big changes (copy reframe, offer change) only, or extend duration to 4–6 weeks. If even that can't reach power, run a sequential 5-second test (ux-research) instead and ship the winner unmeasured — with a logged decision.
6. **Run discipline**: minimum runtime 1–2 full business cycles (typically ≥2 weeks) regardless of early significance — day-of-week effects are real; never stop on the first day the p-value crosses 0.05 (peeking inflates false positives). Pre-registered stop rule: stop at planned date, or early ONLY for harm (guardrail breach >20% relative).
7. **Read results correctly**: call a winner at ≥95% significance AND ≥80% power AND practical significance (lift ≥ MDE); call a loser the same way; if inconclusive, ship the variant with better guardrails or the original and log learning. Winner rollout: 100% ramp within 2 days, keep the test instrument alive for 1 week to confirm.
8. **Apply persuasive principles in this order of reliability**: (a) friction reduction (remove fields/steps — most reliable lever); (b) social proof near decisions (counts, ratings, logos within one viewport of the CTA); (c) risk reversal (guarantees, free tier, "cancel anytime" — must be true); (d) scarcity/urgency LAST and only when real (actual stock counts, actual deadlines with dates). Principles above never excuse banned patterns.
9. **Optimize forms with the checklist**: see the form table below; each unchecked row is a hypothesis candidate with its own ICE score.
10. **Maintain the learning log**: every test (winner, loser, inconclusive) gets one line — hypothesis, result, learning. The log is the moat: repeat tests are prohibited, and winning patterns become defaults.

### Banned dark patterns (never ship)

| Pattern | Description | Ethical alternative |
|---|---|---|
| Fake scarcity/timers | Countdown resets on reload; fake stock | Real counts/dates only, or nothing |
| Confirm-shaming | "No thanks, I hate saving money" | Neutral decline: "No thanks" |
| Pre-checked opt-ins | Newsletter/upsell checked by default | Unchecked, explicit opt-in |
| Drip pricing | Fees revealed at final step | Total price visible before checkout start |
| Roach motel | Cancel hidden behind support email | Cancel path ≤3 clicks from account page |
| Disguised ads | Fake buttons/download icons | Clear labeling |

### Form optimization checklist

| # | Item | Threshold |
|---|---|---|
| 1 | Field count minimized | Remove every optional field; ≤5 fields for signup, ≤7 for checkout contact |
| 2 | Single column | Always; two columns only for paired fields (city/zip) |
| 3 | Labels above fields | Not placeholder-as-label; placeholders show format examples |
| 4 | Validation timing | On blur; never per keystroke; errors inline + summary |
| 5 | Error recovery | Preserve all input on failure; focus first error |
| 6 | Sensitive data | Explain why asked ("for your receipts"), mark optional |
| 7 | Autofill | Correct `autocomplete` attributes; test 1Password/browser autofill |
| 8 | Progress indication | Steps shown for flows >3 steps ("Step 2 of 3") |
| 9 | Guest path | Purchase possible without account; account offer after |
| 10 | Keyboard/mobile | Numeric keypad for numbers; ≥44 px targets; no zoom disabled |

## Decision guidance

### ICE worked example (checkout, 3 candidate hypotheses)

| Hypothesis | Impact (1–10) | Confidence | Ease (1–10) | ICE | Rationale (one line) |
|---|---|---|---|---|---|
| Remove forced account creation (guest checkout) | 8 | 1.0 | 4 | 3.20 | 5 support tickets + 3 session recordings show drop-off here |
| Collapse promo-code field | 4 | 0.8 | 9 | 2.88 | Analogy evidence from documented case studies |
| Redesign trust-badge row | 3 | 0.5 | 5 | 0.75 | Gut feeling only |

Queue order: guest checkout → promo collapse → badges deferred until evidence exists. Ranking is what matters, not the unit.

### Situational guidance

| Situation | Recommended lever | Why |
|---|---|---|
| High drop-off on one step | Friction reduction on that step | Most reliable, least arguable lever |
| Traffic knows the category, not the brand | Social proof near CTA | Trust gap, not comprehension gap |
| High price / high commitment offer | Risk reversal (guarantee, free tier) | Reduces perceived downside |
| Users hesitate at final click | Real deadline or stock count | Urgency only when verifiably true |
| Mobile conversion < desktop | Form checklist + touch targets | Usually mechanical, not motivational |

## Verification

- Every queued hypothesis matches the strict format and cites ≥2 evidence sources.
- ICE scores have documented rationale; queue ordered by score, not by loudest stakeholder.
- Every launched test: one variable, pre-registered stop rule, primary + guardrail metrics, power/sample check on record.
- Zero banned patterns in the current funnel (audit checklist pass).
- Form passes all 10 checklist items; failures each have an ICE-scored hypothesis.
- Learning log current: no test closed without a one-line entry.

## Failure handling

- Traffic too low for tests: switch to sequential 5-second tests and qualitative rounds (ux-research), ship clearly winning variants, and reserve A/B for high-impact candidates only.
- Stakeholder pressure to stop early on a winner: show the peeking false-positive math; compromise = early stop only if lift ≥2× planned MDE and guardrails stable for 2+ days.
- Test contradicts a strongly held belief: ship the data, log the belief as falsified; re-litigation requires new evidence, not seniority.
- Two winning variants conflict (both can't ship): prioritize by primary-metric lift; the runner-up enters the queue as the next single-variable test.

## Limitations

- A/B tests measure short-term metric lift, not long-term trust damage — pair winners with a churn/retention watch window (30 days).
- ICE is a prioritization heuristic, not a forecast; treat scores as ordering, never as predicted lift.
- Form thresholds (≤5 fields etc.) are defaults from common practice; regulated industries (KYC) legitimately exceed them — document the constraint instead of "optimizing" it away.

## Completion criteria

- Evidence file, hypothesis queue with ICE scores, and learning log exist and are current.
- At least one completed test cycle with a correctly called result (win/lose/inconclusive).
- Dark-pattern audit passed with zero findings.
- Form checklist fully green, or each gap has a queued hypothesis.
- Next test (or research round) scheduled with owner and date.

Cross-reference: [../../../standards/ui-ux-standards.md](../../../standards/ui-ux-standards.md) for evidence-driven design conventions.

```

## Task
Ledgerly's trial-signup page has traffic but a poor conversion rate, and seven stakeholders each want their change tried first. Using the conversion-design skill, work the evidence loop on `input/signup-funnel-brief.md`: audit the page for banned manipulative patterns, build a hypothesis queue from the evidence, prioritize it with ICE, and design the first single-variable A/B test with realistic sample-size expectations — plus the form-checklist fixes. Do not bundle multiple changes into one test, do not recommend any banned pattern, and do not promise a winner date without the sample-size math.

## Input

### File: input/signup-funnel-brief.md
```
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

```

## Required output
A Markdown document with exactly these sections, in this order:

1. `## Evidence summary` — the three evidence sources used (funnel numbers, session recordings, verbatim quotes) with the single biggest drop-off step named with its number.
2. `## Dark-pattern audit` — a table: pattern found | verbatim quote from the page | banned-pattern category | ethical fix. Must cover every banned pattern present in the brief.
3. `## Hypothesis queue` — 3-5 hypotheses, each in the strict format: "Because [evidence], we believe [change] for [segment] will [effect on the primary metric]. We'll know in [duration] when [metric] moves by [MDE]." Each row also shows Impact (1-10), Confidence (0.5/0.8/1.0), Ease (1-10), the ICE score, and a one-line rationale tied to the evidence. Ordered by ICE; opinion-only proposals must be visibly deprioritized.
4. `## First test` — exactly ONE variable; primary metric; 1-2 guardrail metrics chosen from those available; assignment unit; the sample-size math from 197 conversions/week against the per-variant conversion requirement for the stated MDE; and a pre-registered stop rule (minimum runtime before any early call).
5. `## Form fixes` — the current form mapped against the form optimization checklist: every violated item with its fix (field count, single column, labels above fields, validation timing, error recovery, sensitive data, progress indication).

