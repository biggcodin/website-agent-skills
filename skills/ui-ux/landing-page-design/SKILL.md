---
name: landing-page-design
description: >-
  Designs landing pages section by section: hero, social proof, benefits,
  how-it-works, objection handling, pricing, and final CTA, governed by a
  conversion hierarchy, above-the-fold rules, and copy structure formulas.
  Use when creating or restructuring a landing page, product marketing page,
  signup page, or campaign page, or when a page gets traffic but few
  conversions and the message-to-market fit needs diagnosis.
license: MIT
metadata:
  domain: ui-ux
  version: "1.1.0"
  author: website-agent-skills
  tags: landing-page, hero, above-the-fold, conversion-hierarchy, copy-structure, wireframe
  related: conversion-design, visual-hierarchy, responsive-design
---

# Landing Page Design

This skill produces a landing page as a sequenced argument, not a stack of blocks: each section answers one visitor question in a fixed order, the fold carries a complete promise plus one action, and copy follows named formulas. It defines the conversion hierarchy (one primary action per page), above-the-fold rules with concrete viewport math, and a wireframe-first workflow. The section-by-section blueprint with ordering rules and mermaid wireframes lives in [references/landing-page-blueprint.md](references/landing-page-blueprint.md). Measuring and testing the result belongs to conversion-design; spacing and grid mechanics to visual-hierarchy.

## When to use

- Creating a new landing, product marketing, signup, or campaign page.
- A page gets traffic but converts poorly and the message (not the traffic) is the suspect.
- Restructuring an existing page that grew by accretion into a random block order.
- Briefing copy: formulas below turn "write good copy" into fill-in structures.
- Trigger keywords: landing page, hero section, above the fold, social proof, objection handling, call to action, CTA, value proposition, wireframe, conversion hierarchy.

## When not to use

- Designing the app or dashboard the page leads to — dashboard-design.
- Running experiments on the page's elements — conversion-design (this skill builds the baseline those tests change).
- Choosing grid/spacing values — visual-hierarchy (consume its tokens).
- SEO structure of the page content — that is a separate domain; this skill assumes the visitor has already arrived.

## Prerequisites

- One primary conversion action (signup, demo booking, purchase) — the page's single "yes".
- Audience + traffic source knowledge: what the visitor saw before landing (ad, search result, referral) so the headline continues the story.
- Product proof inventory: numbers (users, reviews, results), logos, testimonials, guarantees — a page without ≥3 proofs cannot be finished.
- Fold reference: design hero content for ~600–700 px of usable height (covers 1366×768 laptops and 375×667 phones after browser chrome).

## Procedure

1. **Fix the conversion hierarchy**: exactly one primary action repeated verbatim across the page (button label identical everywhere — variable labels split attention and analytics); one optional secondary action in the hero only (e.g. "See pricing"). Any third action competes with the first two; remove or relocate it.
2. **Build the hero to pass the 5-second standard**: headline ≤10 words stating the outcome ("Ship invoices 3× faster"); subheadline ≤20 words naming who it's for and how; primary CTA above the fold with verb + object ("Start free trial"); one product-in-context image, not an abstract stock photo. Test with the ux-research 5-second method: recall of "what is this / what can I do" must exceed 70% of respondents.
3. **Sequence sections to answer the visitor's questions in order**: What is it? (hero) → Do others trust it? (proof strip) → What problem does it solve for me? (problem/benefit) → How does it work? (3 steps) → Why this over alternatives? (differentiators) → What if I'm unsure? (objection handling) → What does it cost? (pricing) → Last chance. The full blueprint with copy slots and wireframes: [references/landing-page-blueprint.md](references/landing-page-blueprint.md).
4. **Repeat the CTA every 2–3 viewports** (≈1000–1200 px of scroll): a visitor convinced at any scroll depth must never scroll more than one viewport to act. Long pages end with a final full-width CTA section mirroring the hero promise.
5. **Stack proofs where claims appear**: each benefit claim carries its evidence within one viewport (number, logo, or quote) — a claim and its proof never separated by a section break. Put the strongest 3–5 logos directly under the hero, not in a footer gallery.
6. **Write copy with formulas**: features as "X so that Y" (capability → outcome); testimonials as problem → product → result with name, role, and specific numbers ("cut reporting from 4 h to 40 min"); FAQs limited to the top 5 objections gathered from sales calls, reviews, or support tickets — not invented ones. Conversion honesty is absolute (adapted from Leonxlnx/taste-skill and coreyhaines31/marketingskills, both MIT): never invent reviews, quotes, logos, counts, or figures — every proof element traces to a real source the owner can name; claims whose evidence is missing get marked for the owner rather than filled with plausible-sounding stand-ins. Keep action names persistent: the button that says "Publish" becomes "Published!" after the click — a renamed action breaks the user's confirmation at the exact moment of maximum uncertainty.
7. **Design mobile-first**: hero stacks headline → subhead → CTA → image; CTAs ≥48 px tall and full-width at ≤480 px; sticky bottom CTA bar allowed on mobile for pages >4 viewports; all fold math re-checked at 375×667.
8. **Apply load discipline**: hero image ≤150 KB (WebP/AVIF), total page weight target ≤1 MB; hero must render ≤2.5 s on a throttled 4G profile; defer below-fold images with `loading="lazy"`.
9. **Wireframe before styling**: produce the mermaid wireframe per blueprint reference, get sign-off on order and copy slots, then style. Restyling a wrong sequence is waste; reordering sections after styling is rework.
10. **Hand off with a measurement plan**: name the one metric (conversion rate), the event names for CTA clicks, and the first two hypotheses to test (see conversion-design) so the page starts its test queue on day one.

### Worked hero (recipe-import SaaS)

- Headline: "Save any recipe in 10 seconds" (7 words, outcome, no jargon).
- Subhead: "Dishpull grabs recipes from any website and turns them into clean, cookable cards." (who + how, 13 words).
- Primary CTA: "Start free" (verb + object, repeats verbatim at all 4 placements).
- Secondary (hero only): "See how it works" → scrolls to how-it-works.
- Proof line inside hero, below CTA: "Used in 12,400 kitchens" — claim + number in one viewport.

### Measurement plan template

1. Primary metric: signup conversion — events `cta_primary_click` → `signup_completed`.
2. Guardrail: time-to-first-import ≤60 s median (a page that converts but never onboards is failing quietly).
3. Test queue seeded (owned by conversion-design): (a) headline outcome-framing vs tool-framing; (b) hero product-in-context vs lifestyle image.
4. Scroll-depth tracking per section ID so the section order can be validated against attention, not taste.

## Decision guidance

| Page goal | Primary section emphasis | Section order change |
|---|---|---|
| SaaS signup | Hero + product proof, pricing early | Pricing moves above testimonials |
| High-consideration B2B (demo) | Social proof + how-it-works | Testimonial cluster after problem; pricing → "talk to sales" |
| E-commerce single product | Product imagery + reviews | Reviews expand to a dedicated section |
| Event/local service | Urgency + location/availability | Objection handling (availability, guarantees) directly after hero |
| Unknown audience (cold traffic) | Problem statement | Problem section precedes features; hero states the problem outcome |

| Copy element | Formula | Constraint |
|---|---|---|
| Headline | Outcome ≤10 words | No jargon, no clever puns before clarity |
| Subheadline | Who + how, ≤20 words | Continues, never repeats, the headline |
| CTA | Verb + object ≤3 words | Identical text everywhere on page |
| Feature line | "X so that Y" | Outcome in visitor's words |
| Testimonial | Problem → product → result + name/role/number | ≥1 specific number |
| FAQ answer | Objection restated + direct answer ≤40 words | Top 5 real objections only |

## Verification

- 5-second test recall ≥70% for page purpose and primary action (10+ participants).
- Exactly one primary action label; grep/count confirms it repeats verbatim at every placement.
- Primary CTA visible without scroll at 1366×768 and 375×667; sticky bar if page >4 viewports on mobile.
- Every benefit claim has proof within one viewport; ≥3 distinct proof types on the page.
- Section order matches the blueprint for the page goal (table above); CTA spacing ≤2–3 viewports.
- LCP <2.5 s on emulated 4G; hero payload ≤150 KB.

## Failure handling

- No social proof exists yet: use concrete usage counts ("used in 400 workflows"), beta-program numbers, or expert review quotes; invented logos/testimonials are prohibited — ship with honest weaker proof and add to the test queue.
- Stakeholders want multiple goals (demo + newsletter + webinar): pick one primary; secondaries live in the footer or a dedicated section, never in the hero.
- Page still under-converts after sequence fixes: stop restyling; move to conversion-design hypothesis testing — layout taste changes without hypotheses churn the page.
- Copy disagreement deadlock: write two hero variants, run a 5-second test on both, ship the recall winner, log the loser in the test queue.

## Limitations

- Blueprint ordering is a strong default, not a law: pages with counter-evidence (test data) override it; record the deviation and its evidence.
- Copy formulas produce clear, not charismatic, copy; brand-voice polish applies within the formula slots.
- Fold position varies by device/browser; the 600–700 px hero budget is a planning constraint, not a guarantee — verify on both reference viewports.

## Completion criteria

- Wireframe signed off; copy slots filled per formulas; proofs attached to claims.
- Hierarchy, fold, mobile, and performance checks all pass with recorded evidence.
- Measurement plan exists: metric, event names, first two test hypotheses queued.
- Page handed off with section IDs matching the blueprint for analytics mapping.

Cross-reference: [../../../standards/ui-ux-standards.md](../../../standards/ui-ux-standards.md) for shared layout conventions.
