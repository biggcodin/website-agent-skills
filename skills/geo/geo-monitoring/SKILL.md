---
name: geo-monitoring
description: >-
  Measures AI-search visibility: builds a prompt test set, runs a manual
  probe procedure across answer engines (ChatGPT, Perplexity, AI Overviews,
  Copilot, Claude), tracks citation sources, computes share-of-voice from a
  tracking sheet, and checks entity consistency across the site. Use for
  monthly AI visibility reporting, before/after GEO work comparison, or
  diagnosing which prompts and engines cite a brand.
license: MIT
metadata:
  domain: geo
  version: "1.1.0"
  author: website-agent-skills
  tags: geo-monitoring, ai-visibility, share-of-voice, citation-tracking, prompt-set, entity-consistency, log-audit, prompt-portfolio
  related: geo-foundations, geo-content, seo-audit, featured-snippets
---

# GEO Monitoring (AI Visibility)

Produce a repeatable measurement of when and where a brand/site is cited
in AI answers, using a fixed prompt set and a manual probe log. No engine
offers a reliable citation API, so this skill standardizes the manual
method: fixed prompts, fresh sessions, logged evidence, computed share of
voice.

## When to use

- Baseline before GEO work, and re-measure after changes.
- Monthly/quarterly AI-visibility reporting.
- Investigating "we never appear in AI answers" claims.

## When not to use

- Making content more citable → `geo-content`.
- Fixing crawler access → `geo-technical`.
- Classic rank tracking → `keyword-research` / Search Console workflows.

## Prerequisites

- Browser access to the engines to probe (user confirms which engines
  matter: ChatGPT with search, Perplexity, Google AI Overviews, Bing
  Copilot, Claude with search).
- The site's topic list and brand-entity names/variants.
- A spreadsheet (or CSV) for the tracking sheet. Probes are manual and
  low-volume by design — no bulk automation against engine terms of service.

## Procedure

1. **Build the prompt set** — 15–25 prompts, fixed and versioned:

   | Category | Share | Example pattern |
   |---|---|---|
   | Branded | ~15% | "What is <Brand>?" |
   | Category/best-of | ~30% | "What are the best <category> for <audience>?" |
   | How-to | ~25% | "How do I <task the product solves>?" |
   | Comparison | ~20% | "<Brand> vs <Competitor>" / "<A> vs <B>" |
   | Local/long-tail | ~10% | "<category> near <city>" or niche variants |

   Rules: prompts a real user would type; no leading questions that beg for
   the brand; save the set with a version ID and date.
   Portfolio structure (adapted from coreyhaines31/marketingskills, MIT):
   keep a stable core (versioned, frozen during experiments — trend
   reporting only makes sense against it), an exploratory cohort that may
   rotate without breaking trendlines, and two diagnostic controls that
   run every cycle: one prompt that should always surface the brand and
   one clearly-unrelated prompt that never should — if either flips, the
   engine or the method drifted, not the content. Small sets repeat
   borderline probes across runs and report non-determinism honestly as
   "cited 3/5, n=5" instead of a single-run percentage.
2. **Probe each engine manually** — the protocol:
   - Fresh session/conversation per prompt (no context carry-over).
   - Paste the prompt verbatim; wait for the complete answer.
   - Record: cited? (y/n), cited URL(s), competitor sources cited, whether
     the answer's claims match your content, answer date freshness.
   - One probe per prompt per engine per cycle; note the date.
3. **Log to the tracking sheet** — columns:

   | date | engine | prompt_id | prompt_text | brand_cited | cited_url | competitors_cited | claims_match | notes |

4. **Audit an inherited log before trusting it** (mandatory when handed a
   tracking sheet someone else kept). Emit a numbered defect list quoting
   the offending rows; check every class:
   - Set size below 15 prompts, or branded share far above the ~15%
     target, or a category missing entirely.
   - Leading questions ("Why is <Brand> the best…?") and keyword
     fragments that are not real-user questions.
   - Duplicate probes: the same prompt probed twice on one engine in one
     cycle without a borderline justification — one probe per prompt per
     engine per cycle; a favorable second run never wins because it is
     favorable (keep the pre-registered result).
   - Mislabeled citations: `brand_cited=y` rows whose `cited_url` is a
     competitor or unrelated domain — relabel before counting.
   - Missing dates, missing prompt-set version column, or rows still on
     old wording after the set was reversioned — a trendline mixing
     versions is invalid.
   - Engines silently absent (rows just stop) instead of logged
     "unavailable" with the available subset stated.
   - Prompts that were never probed at all in the cycle.
   Apply every correction to the sheet BEFORE any SoV computation, and
   name each correction that changes a stakeholder-facing number.
5. **Compute share of voice (SoV)** per cycle:
   - `SoV = cited prompts / total prompts` overall, per engine, and per
     category.
   - Competitor SoV: same computation with their domain in `cited_url`.
   - Recompute only from the corrected sheet: apply every correction
     (dedupe, relabel, missed/unavailable cells) BEFORE counting, and show
     the per-engine and overall arithmetic as `cited/total = pct%` for
     every figure (e.g. `6/20 = 30%`), overall and per engine.
     Denominators count probed cells only — cells logged "probe missed" or
     "unavailable" stay in the sheet but are excluded from cited/total, and
     the excluded count is stated. If a
     stakeholder-supplied figure exists, reconcile it line by line: name
     the corrections that change it and why the old figure does not
     reproduce.
   - Arithmetic self-check before delivery: (a) every displayed
     denominator equals the valid-row count of that slice; (b) per-engine
     numerators sum to the overall numerator and per-engine denominators
     sum to the overall denominator — if they do not, the computation
     mixes row sets and is wrong; (c) every correction listed in the audit
     is visible in the recomputed numbers.
   - Trend: compare cycles of the identical prompt-set version — never mix
     versions in one trendline. When the set changed, declare the trend
     invalid and resume it on the newly frozen set.
6. **Entity consistency check** (site-side, machine-checkable):
   - Pick the canonical name/address/description trio. Verify on the
     homepage, about page, contact page, and key templates:
     ```bash
     for u in / /about /contact; do \
       curl -s "https://example.com$u" | grep -io "canonical name" | head -1; done
     ```
   - Check schema `name`/`address`/`logo`/`sameAs` values match the trio and
     the visible page; mismatched variants ("Example Co" vs "Example
     Company Inc") are exactly what weakens entity disambiguation
     [best-practice hypothesis: consistency aids resolution; weights undocumented].
7. **Analyze and report** per the shared format
   ([seo-standards.md](../../../standards/seo-standards.md)): SoV table,
   engine breakdown, prompts where a competitor replaced us, and the next
   content/access actions.
8. **Close the loop**: route losing prompts to `geo-content` (passage
   rewrite), access failures to `geo-technical`, and re-probe those prompts
   next cycle.

## Decision guidance

| Observation | Interpretation → action |
|---|---|
| Never cited, competitors always | Content/passages — `geo-content` on those topics |
| Cited on niche engines only | Check that engine's crawler access — `geo-technical` |
| Cited but claims wrong/outdated | Stale content — refresh + freshness signals |
| SoV flat after content work | Check re-crawl happened; verify probes used same prompt version |
| New engine appears in user list | Add it from next cycle; keep old set for trend continuity |

## Verification

- Sheet rows exist for every prompt × engine × cycle cell — gaps are logged
  as "probe missed", not silently dropped.
- SoV arithmetic reproduces from the corrected sheet row by row; every
  number shown traces to named rows.
- A rebuilt prompt set states the resulting category share next to each
  target share, adjusted until within a few points.
- Entity check prints matches on every tested page; mismatches itemized.
- Report cites probe dates and engine versions/interfaces used.

## Failure handling

- An engine unavailable (login wall, region lock): log "unavailable" for
  that engine and compute SoV over the available set; state the subset.
- Answer engines return non-deterministic variants: run a second confirmation
  probe for borderline citations and record both results.
- User asks to automate probing at scale: decline bulk automation; offer the
  documented manual protocol instead.

## Limitations

- Manual probing is low-volume and subjective at the edges; results are
  directional, not audited metrics.
- Engines personalize and vary outputs by session/region/time — same-day
  variance is normal.
- Citation APIs from vendors, when they exist, change often; re-verify
  before replacing this protocol.

## Completion criteria

- [ ] Versioned prompt set built (15–25 prompts, categories balanced)
- [ ] All probes run per protocol and logged with dates
- [ ] SoV computed overall/per engine/per category + competitor comparison
- [ ] Entity consistency check executed with page-level evidence
- [ ] Losing prompts routed to geo-content/geo-technical with owners
- [ ] Report delivered per seo-standards.md with next-cycle date
