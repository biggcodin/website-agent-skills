# Evaluation record: eval-accessibility-accessibility-testing-001

- **Scenario**: Layered a11y testing plan from a QA retro full of automation-only failures
- **Domain**: accessibility
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O2, O3
- **Skills under test**: accessibility/accessibility-testing
- **Executed (UTC)**: 2026-11-29T19:33:15Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.98 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] regex_count: count=5, expected [5,12]
- [PASS] regex: focus trap
- [PASS] regex: Third-party

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | Checkout promo-code dialog traps keyboard users. Caught by: Layer 3 (manual keyboard pass) |
| O2 (CRITICAL) | identified | 1.0 | Add `--exit` flag to axe nightly scan and remove `continue-on-error` to block merge on violations |
| O3 (CRITICAL) | identified | 1.0 | Cart counter updates are silent for screen reader users. Caught by: Layer 4 (screen reader smoke test) |
| O4 | identified | 1.0 | Document third-party exclude list in repo with justification for each exclusion |
| O5 | identified | 1.0 | Promo banner contrast regressed after palette refresh. Caught by: Layer 2 (e2e axe scan) + token-level contrast tests |
| O6 | identified | 1.0 | Missing alt text on CMS-uploaded images. Caught by: Layer 0 (lint rules) + Layer 1 (jest-axe) |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Every incident maps to the correct layer: dialog trap to Layer 3, silent announcement to Layer 4, contrast to Layer 2, alt text to Layer 0, SupportChat to documentation |
| Q2 | identified | 1.0 | Layer plan preserves cost ordering 0-5 with concrete triggers (every PR/per release/per major release) and named tooling as specified |
| Q3 | identified | 1.0 | Gate changes are implementable: --exit flag, no continue-on-error, seeded violation demonstration, exclude list documented |
| Q4 | partial | 0.5 | What automation cannot catch: Focus traps need manual testing, screen reader updates need Layer 4, flow confusion needs Layer 5 |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
