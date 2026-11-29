# Evaluation record: eval-ui-ux-ux-research-001

- **Scenario**: Repairing a biased research request — leading script, insider recruiting, undersized survey
- **Domain**: ui-ux
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O3, O4
- **Skills under test**: ui-ux/ux-research
- **Executed (UTC)**: 2026-11-29T20:42:46Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.90 = 0.6*anchor 0.92 + 0.2*format 1.00 + 0.2*quality 0.75)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] line_length_between: length=123, expected [30,140]
- [PASS] regex_count: count=7, expected [2,1000000000]
- [PASS] regex: 5 per round
- [PASS] regex: recipe_import_completed

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | Participant confused by ingredient parsing: "Why did it split '1 cup flour' into three separate ingredients?" |
| O2 | identified | 1.0 | Pilot note: "walk me through the last time" worked better than "how would you do this" as it prompts actual past behavior rather than hypotheticals. |
| O3 (CRITICAL) | identified | 1.0 | Insider/founder-friend recruiting: Excluded as team members and their friends don't represent target users and introduce bias. |
| O4 (CRITICAL) | identified | 1.0 | N=30 survey: Cannot support "users love it" as survey conclusions need ≥100 directional responses for meaningful data |
| O5 | identified | 1.0 | Research question: "Can first-time importers successfully import a recipe from a blog URL without assistance, and where does the process break?" |
| O6 | partial | 0.5 | Budget tier: Budget = 0 → guerrilla mode: community intercepts, sessions under 10 minutes, skip recording, screener still applies |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Removed all jargon like "workflow" and "navigation." and "Walk me through the last time you imported a recipe" prompts actual past behavior. |
| Q2 | identified | 1.0 | Weekly import prevalence question: Should be answered by querying existing analytics event `recipe_import_completed` rather than research |
| Q3 | identified | 1.0 | Rejections cite the skill's thresholds: survey needs ≥100, insider recruiting introduces bias, existing analytics should be used |
| Q4 | missed | 0.0 | no corresponding passage found |

## Rationale

- Anchors only partially addressed: O6.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
