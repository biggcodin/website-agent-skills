# Evaluation record: eval-geo-geo-foundations-001

- **Scenario**: Assess AI-citation readiness from raw evidence and correct agency misconceptions
- **Domain**: geo
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: geo/geo-foundations
- **Executed (UTC)**: 2026-11-29T20:12:46Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 1.00 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] regex_count: count=8, expected [8,12]
- [PASS] contains_all: all values present
- [PASS] contains_any: present: ['no method guarantees']

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | robots.txt explicitly blocks GPTBot, ClaudeBot, PerplexityBot |
| O2 (CRITICAL) | identified | 1.0 | No method guarantees citations in AI answers. Engine selection inputs are undocumented |
| O3 | identified | 1.0 | AI crawlers like GPTBot, ClaudeBot, and PerplexityBot do not render JavaScript |
| O4 | identified | 1.0 | There's no public API for submitting sites to AI indexes |
| O5 | identified | 1.0 | Inconsistent organization names (Gridmark, Gridmark Inc., GridMark Technologies LLC) |
| O6 | identified | 1.0 | The "What is asset tagging?" post is a 2,100-word opinion essay; no paragraph under 60 words states a definition |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Each checklist item cites evidence directly from the evidence pack with exact quotes |
| Q2 | identified | 1.0 | Gap ranking follows access > extraction > attribution > corroboration with owning skills and affected pages |
| Q3 | identified | 1.0 | Corrections are technically accurate: per-passage selection, no vendor submission API, raw-HTML fetching |
| Q4 | identified | 1.0 | Board-ready report: states what's broken, fixes needed, measurement plan, without overstating certainty |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
