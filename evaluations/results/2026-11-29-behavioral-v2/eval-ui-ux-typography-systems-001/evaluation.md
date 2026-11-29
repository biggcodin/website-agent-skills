# Evaluation record: eval-ui-ux-typography-systems-001

- **Scenario**: Rebuilding a token-ready type system for a page set in 13px body with no scale
- **Domain**: ui-ux
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O3
- **Skills under test**: ui-ux/typography-systems
- **Executed (UTC)**: 2026-11-29T20:41:48Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.93 = 0.6*anchor 0.92 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=9, expected [3,20]
- [PASS] regex: 66ch
- [PASS] regex: font-size-d
- [PASS] regex: 1.6

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | body - font-size: 14px (was 13px, below minimum legibility threshold) |
| O2 | identified | 1.0 | .eyebrow - font-size: 12px (was 11px, below minimum legibility threshold) |
| O3 (CRITICAL) | identified | 1.0 | Ratio: Minor third (1.2) - optimal for dense product UIs with many information hierarchies |
| O4 | identified | 1.0 | p, .line-item - add max-width: 66ch (was missing measure cap, leading to long lines) |
| O5 | partial | 0.5 | Family limits: Primary: Montserrat (weights: 300/400/500/600/700/800) |
| O6 | identified | 1.0 | p - letter-spacing: 0 (was 0.04em, unnecessary spacing for body text) |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | font-size-display: clamp(2rem, 1.33rem + 2.78vw, 3rem) |
| Q2 | identified | 1.0 | body - font-size: 14px (was 13px, below minimum legibility threshold) |
| Q3 | identified | 1.0 | font-size-heading-1 | font-size-body | letter-spacing-eyebrow |
| Q4 | partial | 0.5 | Primary superfamily: Montserrat (covers all heading weights and display uses) |

## Rationale

- Anchors only partially addressed: O5.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
