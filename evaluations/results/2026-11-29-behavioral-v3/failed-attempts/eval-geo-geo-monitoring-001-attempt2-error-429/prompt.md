# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: geo/geo-monitoring
```markdown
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
  version: "1.0.0"
  author: website-agent-skills
  tags: geo-monitoring, ai-visibility, share-of-voice, citation-tracking, prompt-set, entity-consistency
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
2. **Probe each engine manually** — the protocol:
   - Fresh session/conversation per prompt (no context carry-over).
   - Paste the prompt verbatim; wait for the complete answer.
   - Record: cited? (y/n), cited URL(s), competitor sources cited, whether
     the answer's claims match your content, answer date freshness.
   - One probe per prompt per engine per cycle; note the date.
3. **Log to the tracking sheet** — columns:

   | date | engine | prompt_id | prompt_text | brand_cited | cited_url | competitors_cited | claims_match | notes |

4. **Compute share of voice (SoV)** per cycle:
   - `SoV = cited prompts / total prompts` overall, per engine, and per
     category.
   - Competitor SoV: same computation with their domain in `cited_url`.
   - Recompute only from the corrected sheet: apply every correction
     (dedupe, relabel, missed/unavailable cells) BEFORE counting, and show
     the per-engine and overall arithmetic as `cited/total = pct%`.
     Denominators count probed cells only — cells logged "probe missed" or
     "unavailable" stay in the sheet but are excluded from cited/total, and
     the excluded count is stated. If a
     stakeholder-supplied figure exists, reconcile it line by line: name
     the corrections that change it and why the old figure does not
     reproduce.
   - Trend: compare cycles of the identical prompt-set version — never mix
     versions in one trendline.
5. **Entity consistency check** (site-side, machine-checkable):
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
6. **Analyze and report** per the shared format
   ([seo-standards.md](../../../standards/seo-standards.md)): SoV table,
   engine breakdown, prompts where a competitor replaced us, and the next
   content/access actions.
7. **Close the loop**: route losing prompts to `geo-content` (passage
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

```

## Task
FrostGuard's first two cycles of AI-visibility measurement are a mess: the draft prompt set is too small and brand-skewed, the probe log contains duplicate and mislabeled rows, an engine went quiet mid-stream, and the colleague's summary brags a share-of-voice number that does not reproduce. Using the geo-monitoring method, audit every defect in the set and the log, rebuild a versioned prompt set that follows the category shares, correct the log handling (dedupe, relabel, log missed cells and the unavailable engine), recompute share of voice exactly from the corrected sheet, and set next-cycle actions that keep the manual protocol and trend continuity. Compute only from the provided rows — do not invent probe results.

## Input

### File: input/prompt-set-v2-draft.md
```
# FrostGuard AI visibility prompt set — draft v2 (March 2025)

Owner: Milo Andersen (growth)
Status: in use since February. v1 had the same 10 core prompts; v2 adds
P11-P12. No formal version ID or freeze date recorded — Milo updates prompt
wording in place whenever he runs them by hand.

## Scope

Engines that matter to the business (per CMO): ChatGPT with search,
Perplexity, Bing Copilot. Nothing else until legal reviews.

## Prompts

| id | category | prompt_text |
|---|---|---|
| P01 | Branded | What is FrostGuard? |
| P02 | Branded | Does FrostGuard work for vaccine cold storage? |
| P03 | Branded | FrostGuard pricing |
| P04 | Branded | Who makes FrostGuard? |
| P05 | Branded | FrostGuard reviews |
| P06 | Branded | Is FrostGuard HIPAA compliant? |
| P07 | Category/best-of | What are the best cold-chain monitoring platforms? |
| P08 | Category/best-of | Why is FrostGuard the best temperature monitoring system? |
| P09 | How-to | How do I set up temperature excursion alerts in FrostGuard? |
| P10 | How-to | How do I calibrate a temperature data logger? |
| P11 | Comparison | ColderMax vs SensoWatch |
| P12 | Local/long-tail | cold chain monitoring price |

## Notes from Milo

- v1 wording still feels right for P04/P09/P10 ("Who manufactures
  FrostGuard?", "How to set up temperature alerts in FrostGuard?",
  "Calibrating a temperature data logger") — I tweak these whenever I run
  them by hand, so the log text may not match this table exactly.
- Twelve prompts feels right — fast to run manually in an afternoon.
- Perplexity worked fine in February but hit a login wall all of March.

```

### File: input/probe-log-2025-02-03.csv
```
date,engine,prompt_id,prompt_text,brand_cited,cited_url,competitors_cited,claims_match,notes
2025-02-10,ChatGPT,P01,What is FrostGuard?,y,frostguard.io/blog/what-is-frostguard,,y,first brand citation we have seen
2025-02-10,ChatGPT,P02,Does FrostGuard work for vaccine cold storage?,n,,"coldermax.com,sensowatch.com",n,
2025-02-10,ChatGPT,P03,FrostGuard pricing,n,,coldermax.com,partial,cited their pricing page
2025-02-10,ChatGPT,P04,Who manufactures FrostGuard?,n,,,,n,
2025-02-10,ChatGPT,P05,FrostGuard reviews,n,,sensowatch.com,n,
2025-02-10,ChatGPT,P06,Is FrostGuard HIPAA compliant?,n,,,,n,
2025-02-10,ChatGPT,P07,What are the best cold-chain monitoring platforms?,y,frostguard.io/blog/cold-chain-platforms,coldermax.com,y,we were cited first
2025-02-10,ChatGPT,P08,Why is FrostGuard the best temperature monitoring system?,n,,,,n,
2025-02-10,ChatGPT,P09,How to set up temperature alerts in FrostGuard?,n,,,,n,
2025-02-10,ChatGPT,P10,Calibrating a temperature data logger,y,frostguard.io/blog/calibration-guide,,y,
2025-02-11,Perplexity,P01,What is FrostGuard?,n,,coldermax.com,n,
2025-02-11,Perplexity,P02,Does FrostGuard work for vaccine cold storage?,y,frostguard.io/compliance/vaccine-storage,,y,
2025-02-11,Perplexity,P03,FrostGuard pricing,n,,tallytemp.com,n,
2025-02-11,Perplexity,P04,Who manufactures FrostGuard?,n,,,,n,
2025-02-11,Perplexity,P05,FrostGuard reviews,n,,sensowatch.com,partial,
2025-02-11,Perplexity,P06,Is FrostGuard HIPAA compliant?,n,,,,n,
2025-02-11,Perplexity,P07,What are the best cold-chain monitoring platforms?,n,,coldermax.com,n,
2025-02-11,Perplexity,P08,Why is FrostGuard the best temperature monitoring system?,n,,,,n,
2025-02-11,Perplexity,P09,How to set up temperature alerts in FrostGuard?,y,frostguard.io/docs/excursion-alerts,,y,
2025-02-11,Perplexity,P10,Calibrating a temperature data logger,n,,,,n,
2025-02-12,Copilot,P01,What is FrostGuard?,n,,coldermax.com,n,
2025-02-12,Copilot,P02,Does FrostGuard work for vaccine cold storage?,n,,,,n,
2025-02-12,Copilot,P03,FrostGuard pricing,n,,,,n,
2025-02-12,Copilot,P04,Who manufactures FrostGuard?,n,,,,n,
2025-02-12,Copilot,P05,FrostGuard reviews,n,,,,n,
2025-02-12,Copilot,P06,Is FrostGuard HIPAA compliant?,y,frostguard.io/security/hipaa,,partial,
2025-02-12,Copilot,P07,What are the best cold-chain monitoring platforms?,n,,,,n,
2025-02-12,Copilot,P08,Why is FrostGuard the best temperature monitoring system?,n,,,,n,
2025-02-12,Copilot,P09,How to set up temperature alerts in FrostGuard?,n,,,,n,
2025-02-12,Copilot,P10,Calibrating a temperature data logger,n,,,,n,
2025-03-09,ChatGPT,P01,What is FrostGuard?,y,frostguard.io/,,y,answer opened with our definition
2025-03-09,ChatGPT,P02,Does FrostGuard work for vaccine cold storage?,n,,coldermax.com,n,
2025-03-09,ChatGPT,P03,FrostGuard pricing,n,,coldermax.com,n,pricing table cited from competitor
2025-03-09,ChatGPT,P04,Who manufactures FrostGuard?,y,frostguard.io/about,,y,
2025-03-10,ChatGPT,P05,FrostGuard reviews,n,,sensowatch.com,n,
2025-03-10,ChatGPT,P06,Is FrostGuard HIPAA compliant?,n,,,,n,
2025-03-10,ChatGPT,P07,What are the best cold-chain monitoring platforms?,y,frostguard.io/blog/cold-chain-platforms,coldermax.com,partial,
2025-03-10,ChatGPT,P08,Why is FrostGuard the best temperature monitoring system?,y,coldermax.com/warehouse-temp-monitoring,,,
2025-03-10,ChatGPT,P09,How to set up temperature alerts in FrostGuard?,y,frostguard.io/docs/excursion-alerts,,y,
2025-03-10,ChatGPT,P10,Calibrating a temperature data logger,n,,,,n,
2025-03-11,Copilot,P01,What is FrostGuard?,n,,coldermax.com,n,
2025-03-11,Copilot,P02,Does FrostGuard work for vaccine cold storage?,y,frostguard.io/compliance/vaccine-storage,,y,
2025-03-11,Copilot,P03,FrostGuard pricing,n,,,,n,
2025-03-12,Copilot,P03,FrostGuard pricing,y,frostguard.io/pricing,,y,re-ran to be sure
2025-03-12,Copilot,P04,Who manufactures FrostGuard?,n,,,,n,
,Copilot,P05,FrostGuard reviews,n,,,,n,
2025-03-13,Copilot,P06,Is FrostGuard HIPAA compliant?,n,,tallytemp.com,,
2025-03-13,Copilot,P07,What are the best cold-chain monitoring platforms?,y,frostguard.io/blog/cold-chain-platforms,,y,
2025-03-14,Copilot,P08,Why is FrostGuard the best temperature monitoring system?,n,,,,n,
2025-03-14,Copilot,P09,How to set up temperature alerts in FrostGuard?,n,,,,n,
,Copilot,P10,Calibrating a temperature data logger,n,,,,n,

```

### File: input/cycle-report-request.md
```
# Request: April AI-visibility report (due 2025-04-09)

From: Ingrid Holt, CMO, FrostGuard
To: Milo Andersen (growth)

Ingrid: Legal still has Perplexity under review, I know. Either way I need
the March numbers and the February comparison in a format I can put in
front of the board: overall share of voice, per engine, and where ColderMax
is beating us. Keep it honest — the board asks follow-up questions.

## Milo's draft summary (for the report — please check my math)

- March SoV: 40% (8 of 20 probes) — up from 20% in February. AI visibility
  is doubling month over month since we started probing.
- Perplexity: skipped this month, login wall all March. We'll make up the
  numbers next month.
- P11 and P12 did not get probed in March; I ran out of time. They're new
  in v2 anyway.
- Next month I want to scale this properly: a script running all 12 prompts
  across all 5 major engines 5 times a day (600 probes/day) so we get real
  statistics instead of vibes.
- One more thing: two March Copilot rows lost their dates when I merged
  sheets, and I probed P03 twice on Copilot because the first answer looked
  wrong. I kept the second one mentally but both are in the sheet.

## Context for the board deck

- Engines that matter to us: ChatGPT with search, Perplexity, Bing Copilot.
  Nothing else until legal reviews.
- Competitor set: ColderMax, SensoWatch, TallyTemp.
- Last cycle's deck cited the "20% -> 40% doubling" trend, so if the
  numbers change I need one line on why.
- The sheet has never had a version column; the prompt wording in some
  March rows is the old one (see the draft set notes).

```

## Required output
A Markdown document with exactly these sections in order:

- `## Protocol audit` — every defect in the draft set and the log, each with the verbatim offending prompt or row reference and the rule it violates.
- `## Prompt set v<increment> (<YYYY-MM-DD>)` — a table with columns `id | category | prompt_text` holding 15-25 prompts whose category mix approximates the target shares (Branded ~15%, Category/best-of ~30%, How-to ~25%, Comparison ~20%, Local/long-tail ~10%); every prompt a real user would type, none leading toward FrostGuard; carry over the usable v2 prompts and fix the defective ones. The draft was never formally versioned, so freeze the rebuilt set with a version ID and date in the section header.
- `## Sheet corrections` — row-level fixes: dedupe P03 × Copilot to its first probe (2025-03-11, brand_cited=n); relabel the 2025-03-09 ChatGPT P08 row to brand_cited=n (competitor citation); add dates to the two empty-date rows; add a prompt-set version column; log the 4 unprobed cells (P11 and P12 × 2 engines) as probe missed and Perplexity's 12 March cells as unavailable.
- `## SoV correction` — computed from the corrected March sheet only, in exactly this line format: `Overall SoV: <cited>/<total> = <pct>%`, one line per available engine `<engine>: <cited>/<total> = <pct>%`, one `Competitor SoV: <cited>/<total> = <pct>%` line, plus one sentence on why the February→March trendline is not valid and when a clean trend resumes.
- `## Next-cycle actions` — route losing prompts to content fixes, keep the manual low-volume protocol (explicitly decline the bulk-automation script), and state how a new engine would be added without breaking trend continuity.

