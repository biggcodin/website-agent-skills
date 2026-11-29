# Workflow: GEO/AEO Content Optimization

## Purpose

Optimize content for citation by AI answer engines and direct-answer
surfaces: audit current extractability, restructure content for quotability,
add answer-oriented schema, and set up monitoring.

## Trigger conditions

- "Why doesn't AI mention/cite us", AI-visibility program launch, content
  refresh for answer engines, FAQ/answer redesign.

## Required inputs

| Input | Required? | Source if missing |
|-------|-----------|-------------------|
| Target pages/domain | yes | ask |
| Priority topics/prompts users would ask | yes | derive from keyword research if absent |
| Brand/entity facts (official descriptions) | yes | ask or extract from site |

## Skill sequence

| # | Skill | Phase | Produces |
|---|-------|-------|----------|
| 1 | geo-foundations | orient | strategy frame, readiness check |
| 2 | geo-monitoring | baseline | current citation/visibility snapshot |
| 3 | geo-technical | assess | crawler access findings |
| 4 | geo-content + aeo-content | redesign | extractable content plan |
| 5 | aeo-structured-data + featured-snippets | implement | answer markup and formats |
| 6 | geo-monitoring (re-run) | verify | post-change visibility delta |

Phases 3-5 are the core; 2 before and 6 after make the impact measurable.

## Decision points

- Phase 3: if AI crawlers are deliberately excluded by policy → document the
  trade-off, optimize on-site extractability only.
- Phase 4: content changes that alter factual claims → user approval before
  implementation.

## Deliverables

- GEO/AEO findings report; rewritten content blocks (answer-first structure,
  40-60 word quotable passages); FAQ/answer schema code; monitoring sheet
  with prompt set and re-probe schedule.

## Verification

- Baseline vs post-change probe results compared; deltas reported honestly
  (including "no measurable change yet" — AI re-indexing lags).
- Extractability check: can the key answer be quoted from the rendered page
  in one coherent passage?

## Error handling

- No AI-search access for probing → manual probe procedure only, with
  documented prompts and dates.
- Client-side rendered content → flag as GEO risk; recommend SSR path.

## Completion criteria

- Content restructured; schema validated; monitoring established; report
  delivered with honest measurement caveats.
