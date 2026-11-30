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
  version: "1.1.0"
  author: website-agent-skills
  tags: conversion-design, cro, ab-testing, ice-scoring, friction, dark-patterns, form-optimization, copy-gate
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

### Copy gate (AI-tells) — run on every proposed line

Before any headline, CTA, or benefit line enters a test, pass the
three-question gate (adapted from coreyhaines31/marketingskills, MIT):
(1) can the reader picture something concrete from it? (2) is it
falsifiable — would some state of the world make it false?
("best-in-class" is decoration, not a claim); (3) the swap test — could
a competitor publish this exact sentence unchanged? Any "no" → rewrite
with a fact, number, or named mechanism, or drop the line.

Banned devices (ban, not cap): the contrast reveal "Not X. Y."; the
negation list "No X, no Y, no Z"; the rhetorical question immediately
answered by the page (delete the question, keep the answer); trailing
pile-ons ("...faster, smarter, better"); the colon reveal
"X: the secret to Y". Capped devices (1–2 per page maximum): punchy
fragments, alliteration. Claims we cannot support are declined with the
unlock condition named: "[NEED: churn data from 2026-Q1]" — so the
marketer knows exactly which evidence buys the line back.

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
