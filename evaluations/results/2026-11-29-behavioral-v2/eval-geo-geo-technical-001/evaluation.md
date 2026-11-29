# Evaluation record: eval-geo-geo-technical-001

- **Scenario**: Rebuild an AI crawler policy with explicit robots.txt rules, llms.txt draft, and SSR fixes
- **Domain**: geo
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: geo/geo-technical
- **Executed (UTC)**: 2026-11-29T20:13:18Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.96 = 0.6*anchor 1.00 + 0.2*format 0.80 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] regex: # Plainsignal
- [FAIL] contains_all: missing: ['grep -c']

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | OAI-SearchBot, ChatGPT-User, and PerplexityBot are not explicitly mentioned (falls back to *) |
| O2 (CRITICAL) | identified | 1.0 | Google-Extended controls Gemini/Vertex grounding use and does not affect Google Search indexing |
| O3 | identified | 1.0 | Homepage and pricing need server rendering first; the robots.txt comment 'AI crawlers execute JavaScript anyway' is likewise wrong |
| O4 | identified | 1.0 | llms.txt is an unproven emerging convention (proposed at llmstxt.org, 2024; engine ingestion is unproven) |
| O5 | identified | 1.0 | Claude cited the blog because some engines pull from third-party search indexes that robots.txt cannot control |
| O6 | identified | 1.0 | The replacement block preserves the existing User-agent: * disallows (/private/, /internal-demo/, /search) |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | The robots.txt block is syntactically clean with one rule pair per agent, the * group first, no stray directives |
| Q2 | identified | 1.0 | The inventory correctly classifies each agent as training, search-retrieval, or user-initiated |
| Q3 | identified | 1.0 | llms.txt draft follows the convention shape (H1 site identity, blockquote summary, sectioned links) |
| Q4 | identified | 1.0 | The deliverable respects constraints: written confirmation on Google Search indexing, no cloaking, verification commands |

## Rationale

- Failed deterministic checks: contains_all (missing: ['grep -c'])
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
