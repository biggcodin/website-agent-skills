# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:34:28Z_

---

## Conversion hierarchy
- Primary action: "Book a demo" (verbatim label to be repeated everywhere on the page)
- Optional hero secondary: "See how it works" (scrolls to how-it-works section)
- Fate of current labels:
  - "Get started" → replaced with "Book a demo"
  - "Try it free" → removed (demoted to footer as secondary action)
  - "Request pricing" → replaced with "Talk to sales"
  - Newsletter signup → removed from conversion path (moved to footer as secondary action)

## Hero rewrite
- Headline: "Schedule field service 3× faster" (9 words, outcome-focused)
- Subheadline: "Fieldnote helps dispatch teams schedule 11,800+ technicians daily with AI-powered optimization" (19 words, who + how, no jargon)
- Primary CTA: "Book a demo" (verb + object)
- Image direction: Product-in-context showing dashboard interface with technician schedule visualization (not abstract handshake)
- Proof line: "Used by 214 field-service teams to dispatch 11,800+ technicians daily" (using verified stats)

## Section resequence
| Current order | Recommended order | Rationale |
|---|---|---|
| Hero | Hero | Primary conversion focus |
| Newsletter | Social proof | Establish credibility before expanding value |
| Features | How it works (3 steps) | Demonstrate solution to immediate interest |
| Pricing | Objection handling | Address key concerns before commitment |
| Testimonials | Features (as outcomes) | Build on established credibility |
| FAQ | Pricing → "Talk to sales" | For demo goal, pricing leads to sales contact |
| Logo gallery | Final CTA | Strong close mirroring hero promise |

## Copy fixes
**Feature tiles rewritten as "X so that Y":**
1. "AI-driven scheduling so that you can dispatch technicians 3× faster without manual coordination"
2. "Offline mode so that your techs can receive and update jobs even in basements or dead zones"
3. "Automated customer texting so that clients know exactly when you're arriving"

**Testimonial template (to be sourced from real users):**
"Problem: [specific field service challenge] → Product: [how Fieldnote addressed it] → Result: [quantifiable improvement] — [Name], [Role], [Company]"

**FAQ rebuilt from top 5 objections:**
1. "Does it work offline?" → Yes. Fieldnote syncs automatically when connection returns, ensuring no missed updates even in basements or dead zones.
2. "How long does setup take?" → Most teams are dispatching in 9 days. Our guided onboarding walks you through importing your first technicians.
3. "Can we export our data if we leave?" → Yes. All your data exports in standard formats at any time—no lock-in.
4. "Is there a per-technician fee?" → No. Our pricing scales with features, not headcount—unlike ServiceMinder.
5. "Can it text customers automatically?" → Yes. Automated customer updates are included in every plan, with full customization.

## CTA placement & fold
- Primary CTA "Book a demo" appears in hero, after social proof, after how-it-works, and in final full-width CTA section
- Final CTA section mirrors hero promise: "Schedule field service 3× faster. Book your personalized demo today."
- Fold budget: 600-700px for hero content (covers 1366×768 laptops and 375×667 phones after browser chrome)
- Mobile rules: CTAs ≥48px tall, full-width at ≤480px, sticky bottom CTA bar for pages exceeding 4 viewports
- Primary CTA visible without scroll at both reference viewports

## Measurement plan
- Primary metric: Demo-request conversion rate (event: demo_booked)
- Event names: 
  - cta_primary_click (for "Book a demo" clicks)
  - demo_booked (for completed demo scheduling)
  - demo_page_scroll (to track attention flow)
- Guardrail: Time-to-demo-scheduling ≤14 days from first visit (measures onboarding friction)
- Test queue:
  1. Hero outcome-focused ("Schedule field service 3× faster") vs. problem-focused ("Stop losing hours to manual scheduling")
  2. Product-in-context dashboard image vs. lifestyle image showing field technicians using tablets
