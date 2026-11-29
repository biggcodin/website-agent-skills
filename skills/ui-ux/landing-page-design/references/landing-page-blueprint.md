# Landing Page Blueprint

Supporting material for the landing-page-design skill: section-by-section blueprint with goals, copy slots, length limits, ordering rules per page goal, mermaid wireframes for the three canonical page shapes, and above-the-fold math. When this file and SKILL.md disagree on section specifics, this file is authoritative.

## 1. Section catalog

| # | Section | Visitor question | Length budget | Required elements |
|---|---|---|---|---|
| 1 | Hero | "What is it and what can I do?" | 600–700 px tall | Headline ≤10 words, subhead ≤20 words, primary CTA, product-in-context image, secondary action optional |
| 2 | Proof strip | "Do others trust it?" | 80–120 px | 3–5 recognizable logos or 1 credible usage number |
| 3 | Problem | "Do they understand my pain?" | 2–3 sentences + 3 pain bullets | Problem in visitor's words, no product mention yet |
| 4 | Benefits | "What changes for me?" | 3 blocks | Each = icon + "X so that Y" line + 1 supporting proof |
| 5 | How it works | "Is it complicated?" | 3 steps | Step name + 1 sentence each; ≤3 steps, always |
| 6 | Social proof deep | "Who succeeded, specifically?" | 2–3 testimonials | Problem→product→result format, name/role/number |
| 7 | Objection handling | "What if my concern is X?" | Top 5 FAQ items | Each answer ≤40 words, objection restated first |
| 8 | Pricing | "What does it cost?" | 2–4 tiers max | Recommended tier marked; annual/monthly toggle if applicable |
| 9 | Final CTA | "Ready now?" | 200–300 px | Restate hero promise + same CTA label |

## 2. Ordering rules

1. Default order for a single-goal page: 1→2→3→4→5→6→7→8→9 (catalog order above).
2. Proof before claims where possible: the proof strip (2) precedes benefits (4) so later claims land on primed trust.
3. Problem (3) always precedes benefits (4): features without problem framing convert curious visitors into readers, not actors.
4. Pricing position varies by goal (see §4): early pricing (before testimonials) for self-serve SaaS; late pricing for high-consideration offers.
5. The final CTA (9) mirrors the hero promise almost word for word; a visitor who scrolls the entire page closes the loop.
6. Never insert a section not in the catalog (video blocks, mission statements) between 1 and 4; if mission matters, fold it into proof strip copy.

## 3. Wireframe — default page (SaaS signup)

```mermaid
flowchart TD
  H[HERO 600-700px: headline, subhead, CTA, product image] --> P[PROOF STRIP 80-120px: 3-5 logos or usage number]
  P --> PR[PROBLEM: 2-3 sentences + 3 pain bullets]
  PR --> B[BENEFITS: 3 blocks, each icon + X-so-that-Y + proof]
  B --> HW[HOW IT WORKS: 3 numbered steps]
  HW --> T[TESTIMONIALS: 2-3 problem-product-result cards]
  T --> F[FAQ: top 5 objections]
  F --> PP[PRICING: 2-4 tiers, recommended marked]
  PP --> FC[FINAL CTA: restate promise + same CTA label]
```

## 4. Wireframe — high-consideration B2B (demo-led)

```mermaid
flowchart TD
  H[HERO: outcome headline + Book-demo CTA] --> P[PROOF STRIP: client logos + result stat]
  P --> PR[PROBLEM: quantify the cost of the pain]
  PR --> T[TESTIMONIALS: 3 results with numbers]
  HW[HOW IT WORKS: implement in 3 steps + timeline] --> D[DIFFERENTIATORS: why-us table vs alternatives]
  D --> F[FAQ: security, integration, pricing-model objections]
  FC[FINAL CTA: book demo, response-time promise] 
```

Rules: pricing section replaced by "talk to sales" CTA; testimonials move directly after problem (trust precedes process); a differentiator table (us vs status quo vs competitor category) is added and must have ≥3 rows of real capability differences.

## 5. Wireframe — e-commerce single product

```mermaid
flowchart TD
  H[HERO: product image large + price + Add-to-cart CTA] --> R[REVIEWS SUMMARY: 4.5/5 stars + count]
  R --> B[BENEFITS: 3 X-so-that-Y blocks tied to specs]
  B --> S[SPECS/DETAILS: table, collapsible groups]
  S --> T[REVIEW HIGHLIGHTS: 3 verified quotes with photos]
  F[FAQ: shipping, returns, sizing] --> FC[FINAL CTA: price restated + Add-to-cart]
```

Rules: price visible in hero (trust before scroll); reviews summary before benefits (buyers want peers first); return/shipping objections answered before final CTA.

## 6. Above-the-fold math

1. Reference viewports: laptop 1366×768 (browser chrome ≈100–140 px → usable ≈630–670 px); phone 375×667 (chrome ≈110–130 px → usable ≈540–560 px).
2. Budget the laptop fold as: headline (2 lines max at 40–48 px) + subhead (2 lines at 20–22 px) + CTA (48–56 px tall) + top third of the product image.
3. Mobile fold: headline (3 lines max at 30–34 px) + subhead (3 lines) + full-width CTA — the image may drop below the fold entirely; never push the CTA below the fold for an image.
4. The fold test: screenshot at both viewports, cover everything below the fold line; the promise + action must still be complete.

## 7. Copy slot formulas (fill-in)

- Headline: `[Quantified outcome] without [the pain]` or `[Verb] [object] [quantifier]` — e.g. "Close monthly books in 2 days, not 10".
- Subhead: `[Product category] for [specific audience] that [key differentiator]`.
- CTA: `[Start/Get/Book/Try] + [object]` — "Start free trial", never "Submit" or "Learn more" for primary actions.
- Benefit: `[Capability] so that [outcome in visitor's words]`.
- Testimonial: `[Before-state pain] → [used product for what] → [measurable result] — Name, Role, Company`.
- FAQ answer: `[Objection restated]. [Direct answer]. [Bridge to action].`

## 8. CTA placement rules (detail)

1. Hero CTA: after subhead, before the image on mobile; beside image, bottom-aligned with headline block on desktop.
2. Sticky bar: allowed on mobile for pages >4 viewports; shows the primary CTA + price (if visible); slides in after the hero scrolls out (≥1.5 viewport heights) so it never competes with the hero CTA on first paint.
3. Mid-page CTAs: after benefits (section 4) and after testimonials (6) — placement follows conviction, not decoration; a CTA between problem and benefits interrupts the argument.
4. Final CTA (9): full-width band, promise restated in ≤2 lines, same button; add a low-risk alternative only for high-commitment offers ("Book a 15-min demo" under "Start free").
5. Every CTA instance: same label, same event name, distinct tracking parameter for placement attribution (`?cta=hero`, `?cta=sticky`).

## 9. Pricing section anatomy

1. 2–4 tiers maximum; more tiers = decision paralysis; if you have 5+, aggregate into "Enterprise — contact us".
2. Recommended tier: visually elevated (border or scale ≤1.05×) + explicit label ("Most popular"); never hide the cheapest tier to push upsell — that reads as drip pricing.
3. Each tier: name, price with unit ("$12/mo, billed yearly"), ≤5 feature bullets differentiated (not identical lists), one CTA.
4. Price presentation: annual/monthly toggle with annual shown as monthly-equivalent and total stated ("$96 billed yearly"); savings claim needs the real math in the toggle label ("save 20%").
5. Feature lists: identical bullet count per tier (3–5) so comparison is horizontal; add an "Everything in Starter, plus:" line instead of repeating rows.

## 10. FAQ content rules

1. Source objections from support tickets, sales calls, reviews, and onboarding drop-off interviews — never invent objections for SEO filler.
2. Top 5 by frequency; each entry: objection restated verbatim-style ("Can I cancel anytime?"), direct answer in first sentence (≤40 words total), one bridge line to action where honest.
3. Ordering: objections that block purchase (security, contracts, cancellation) before nice-to-knows.
4. Schema markup optional but answers must read standalone — visitors copy them into support chats; that is a feature, not a leak.

## 11. Hero image guidance

1. Product-in-context beats lifestyle beats stock: show the actual interface or artifact doing the promised job; abstract 3D shapes and handshake photos convert worse and say nothing.
2. Technical floor: WebP/AVIF, ≤150 KB, intrinsic aspect ratio set (`width`/`height` attributes) to prevent CLS, `fetchpriority="high"` for LCP images, never lazy-load the hero.
3. Mobile treatment: image may drop below the fold; CTA never does (fold math in §6).
4. If no credible product visual exists (pre-launch): use a concrete outcome illustration with the promise text in it, not a logo montage; flag it in the test queue for replacement at launch.

## 12. Mobile adjustments (375 px reference)

1. Stack order per blueprint §5: headline → subhead → CTA → proof → image.
2. Sticky bar per §8.2; ensure it never covers the final CTA (add padding-bottom to the last section).
3. Pricing tiers: horizontal swipe cards with dots, or accordion — never 3 columns at 375 px.
4. Tables (comparison): collapse to per-tier cards below 480 px.
5. Font sizes: consume typography clamp values; verify the hero headline occupies ≤3 lines at 375 px.

```mermaid
flowchart TD
  MH[MOBILE HERO: headline 3 lines max, subhead, full-width CTA] --> MP[PROOF LINE: 1 number]
  MP --> MPR[PROBLEM: 2 sentences] --> MB[BENEFITS: 3 stacked blocks]
  MB --> MHW[HOW IT WORKS: 3 steps] --> MT[TESTIMONIALS: swipe cards]
  MT --> MF[FAQ: accordion top 5] --> MPP[PRICING: swipe cards or accordion]
  MPP --> MFC[FINAL CTA + sticky bar stops covering]
```

## 13. Analytics event naming

1. Pattern: `object_action` in snake_case, lowercase — `cta_primary_click`, `pricing_view`, `faq_open`, `signup_completed`.
2. Every CTA instance fires the same event name with a placement property (`{placement: "hero" | "sticky" | "benefits" | "final"}`).
3. Section visibility events fire once per session per section (`{section: "pricing"}`) for scroll-depth analysis mapped to the blueprint section IDs.
4. Event list ships with the wireframe at handoff (SKILL.md step 10) so instrumentation is never retrofitted.

## 14. Quality gates before styling

- [ ] Section order matches §4 decision table for the page goal
- [ ] Single primary CTA label repeats verbatim at every placement
- [ ] All copy slots filled per §7 formulas; zero lorem-ipsum or placeholder claims
- [ ] ≥3 proof types present (logos, numbers, testimonials, guarantee)
- [ ] Fold test passed at 1366×768 and 375×667
- [ ] CTA repeated every 2–3 viewports of scroll height
- [ ] Final CTA mirrors hero promise
- [ ] Mobile stack order verified at 375 px (§12)
- [ ] Analytics event list attached (§13); one primary metric named
- [ ] Zero banned dark patterns (SKILL.md conversion-design list) present in copy or mechanics

Failure on any gate blocks styling handoff; gates are re-checked after every copy or section-order revision.
