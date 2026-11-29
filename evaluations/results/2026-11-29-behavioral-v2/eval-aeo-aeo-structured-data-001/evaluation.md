# Evaluation record: eval-aeo-aeo-structured-data-001

- **Scenario**: Fix wrong-type and incomplete Q&A markup across a three-page export
- **Domain**: aeo
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: aeo/aeo-structured-data
- **Executed (UTC)**: 2026-11-29T19:51:57Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.88 = 0.6*anchor 0.83 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex: "@type": "QAPage"
- [PASS] regex: "answerCount":
- [PASS] regex: "upvoteCount":
- [PASS] contains_any: present: ['restricted', 'retired']

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | PAGE B is a community thread — 'Asked by Priya N.' with three member answers carrying 41/17/9 upvotes and one marked 'Accepted' — but it is marked up as FAQPage; page reality requires QAPage |
| O2 (CRITICAL) | identified | 1.0 | Incorrect type for community Q&A format | QAPage | answerCount, upvoteCount, author, dateCreated, suggestedAnswer |
| O3 | identified | 1.0 | JSON-LD contains nested FAQPage and answer text mismatch (5-7 vs 7-10 business days) |
| O4 | identified | 1.0 | Most domestic orders arrive in 7–10 business days. Parts in stock at the Austin depot ship the same week |
| O5 | missed | 0.0 | no corresponding passage found |
| O6 | identified | 1.0 | Incorrect type for feature list (not step-by-step instructions) | None | Remove HowTo markup (feature list doesn't match HowTo requirements) |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | PAGE B: Incorrect type for community Q&A format | QAPage | answerCount, upvoteCount, author, dateCreated, suggestedAnswer |
| Q2 | identified | 1.0 | Verify each acceptedAnswer text matches the visible page text (7-10 business days) |
| Q3 | identified | 1.0 | Google's FAQPage rich results are restricted to authoritative government and health sites as of 2023. This markup remains machine-readable |
| Q4 | partial | 0.5 | PAGE A: FAQPage (microdata + JSON-LD) | JSON-LD contains nested FAQPage and answer text mismatch |

## Rationale

- Anchors missed entirely: O5.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
