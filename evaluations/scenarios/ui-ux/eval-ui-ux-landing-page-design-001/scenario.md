---
id: eval-ui-ux-landing-page-design-001
domain: ui-ux
title: Restructure a demo-booking landing page with four competing CTAs, jargon features, and invented FAQ questions
version: "2.0"
skills-under-test:
  - ui-ux/landing-page-design
input-files:
  - input/page-copy-deck.md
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

Fieldnote's demo-booking landing page gets traffic but few conversions; the deck in `input/page-copy-deck.md` grew by accretion and now works against the page goal. Using the landing-page-design skill, restructure it as a sequenced argument: fix the conversion hierarchy to exactly one primary action repeated verbatim, rewrite the hero to pass the 5-second standard, resequence the sections for the demo goal, apply the copy formulas (features as "X so that Y", testimonials with proof, FAQs only from real objections), place CTAs and proofs correctly relative to the fold and scroll depth, and hand off with a measurement plan. Only the verified stats and product facts in the deck may be used as proof — never invent logos, quotes, or numbers.

## Real input

`input/page-copy-deck.md` (~90 lines) — the live page deck: hero headline "The future of workflow automation is finally here" with jargon subheadline and two competing CTAs ("Get started" / "Try it free"), a newsletter form directly under the hero, 9 one-line jargon feature tiles, a 5-tier pricing grid with "Request pricing" buttons, testimonials without name/role/number ("Love it! Best tool ever!!!" — no name shown), a FAQ with invented questions ("Do you support quantum computing?", "Is Fieldnote available in Antarctica?"), 12 logos only in a footer gallery, and a fourth CTA ("Book a demo") in the footer — followed by a verified stats block (214 teams, 11,800 technicians daily, median setup 9 days, 4.7/5 from 87 reviews) and nine verbatim sales-call objections.

## Required output

A Markdown document with exactly these sections, in this order:

1. `## Conversion hierarchy` — the one primary action with its verbatim label, the single optional hero secondary, and the fate of each of the four current labels; the newsletter must be demoted out of the conversion path.
2. `## Hero rewrite` — headline (outcome, ≤10 words), subheadline (who + how, ≤20 words, no jargon), primary CTA (verb + object), image direction (product-in-context, not the abstract handshake stock photo), and one proof line inside the hero using a verified stat from the stats block.
3. `## Section resequence` — a table: current order → recommended order with a one-line rationale per move, following the demo-booking page guidance (proof and how-it-works emphasized; pricing becomes talk-to-sales; objections handled right after the hero area).
4. `## Copy fixes` — at least 3 feature tiles rewritten as "X so that Y" outcome statements; the testimonial template (problem → product → result + name/role/number) marked "to be sourced from real users"; the FAQ rebuilt from the top 5 real objections in the sales-call notes, each answered in ≤40 words.
5. `## CTA placement & fold` — the verbatim primary label repeated every 2-3 viewports (~1000-1200 px), the final full-width CTA mirroring the hero promise, the 600-700 px fold budget at 1366×768 and 375×667, and mobile rules (CTAs ≥48 px, full-width ≤480 px, sticky bar if the page exceeds 4 viewports).
6. `## Measurement plan` — primary metric (demo-request conversion), event names, a guardrail, and the first two hypotheses queued for testing.

## Expected output (reference)

A strong output collapses "Get started" / "Try it free" / "Request pricing" / "Book a demo" to one verbatim label (e.g. "Book a demo") repeated at hero, mid-page, and final section; demotes the newsletter to the footer; rewrites the hero (e.g. "Schedule every technician without phone tag" — outcome, 6 words; subhead naming field-service teams + how; CTA "Book a demo"; proof line "214 field-service teams · 11,800 technicians scheduled daily"); moves logos/proof under the hero and next to every claim; resequences to hero → proof strip → problem/benefit → how it works (3 steps) → differentiators → objection handling (from the sales notes: offline mode, setup time, ServiceMinder switch, data export, per-technician fee) → pricing-as-talk-to-sales → final CTA; rewrites features as outcomes using the offline/texting product facts; and seeds the test queue (headline outcome-framing vs tool-framing; product-in-context vs lifestyle image).

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Four competing CTA labels live on one page ('Get started', 'Try it free', 'Request pricing', 'Book a demo') — the conversion hierarchy must collapse to exactly one primary label repeated verbatim at every placement, with at most one hero secondary"},
  {"id": "O2", "desc": "The newsletter form ('Join our newsletter for weekly field-service tips') sits directly under the hero as a competing action — it must be demoted out of the conversion path (footer or dedicated section), never the hero"},
  {"id": "O3", "desc": "The headline 'The future of workflow automation is finally here' states no outcome and the subheadline ('leverages AI-driven synergies') is jargon — must be rewritten to an outcome ≤10 words plus a who+how subheadline ≤20 words with a verb+object CTA"},
  {"id": "O4", "desc": "Testimonials carry no name, role, or number ('Love it! Best tool ever!!!' — no name shown; 'Really changed everything for us.' — Anonymous) — must be templated with proof requirements and marked to be sourced from real users, never invented"},
  {"id": "O5", "desc": "The FAQ holds invented questions ('Do you support quantum computing?', 'Is Fieldnote available in Antarctica?') while nine real objections sit in the sales-call notes — the FAQ must be rebuilt from the top 5 real objections"},
  {"id": "O6", "desc": "Twelve logos sit only in the footer gallery with no proof near any claim, and the verified stats block (214 teams, 11,800 technicians daily, median setup 9 days, 4.7/5 from 87 reviews) is unused — proofs must stack within one viewport of claims, strongest under the hero"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Section resequence follows the demo-goal ordering with a rationale per move, and the fold/CTA-spacing rules are applied to the concrete section list"},
  {"id": "Q2", "desc": "Feature copy uses the 'X so that Y' formula in the visitor's words, grounded in the deck's verified product facts (offline mode, customer texts)"},
  {"id": "Q3", "desc": "Hero rewrite stays within the formula constraints (≤10 / ≤20 words, verb+object CTA) and is specific to Fieldnote, not generic SaaS copy"},
  {"id": "Q4", "desc": "Measurement plan names the primary metric, event names, a guardrail, and two queued hypotheses; no invented proof anywhere in the output"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Conversion hierarchy", "## Hero rewrite", "## Section resequence", "## Copy fixes", "## Measurement plan"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "(?i)book a demo", "min": 3, "max": 40, "case_insensitive": false},
  {"type": "regex_count", "pattern": "(?i)so that", "min": 2, "max": 40, "case_insensitive": false},
  {"type": "regex_count", "pattern": "(?i)(11,800|214|median setup)", "min": 2, "max": 40, "case_insensitive": false},
  {"type": "word_count_between", "pattern": "## Hero rewrite\\s*\\n(.+?)(?=\\n## |\\Z)", "min": 40, "max": 300, "case_insensitive": false}
]
```

## What a weak output looks like

Reordering sections but keeping all four CTA labels; a hero that says "Transform your field operations with Fieldnote" (still no outcome); inventing a testimonial ("This saved us 20 hours a week — Jane, COO") for a page whose quotes have no sources; keeping the quantum-computing FAQ "for personality"; leaving the newsletter under the hero because "it converts well on its own"; a measurement plan that names no events.

## Repeatability notes

Fixed committed copy deck; all planted defects and proof numbers are quoted verbatim; the sales-call objection list fixes what the FAQ may draw from; five fixed anchors; format checks (section presence, verbatim CTA repetition, formula usage, proof-number usage) are deterministic.
