# Evaluation record: eval-accessibility-wcag-audit-H01

- **Scenario**: Pre-acceptance audit under a 2.1 AA legal deadline with vendor overclaims and an unmodifiable iframe
- **Domain**: accessibility
- **Difficulty / variant**: hard / edge-case
- **Critical anchors**: O2, O4
- **Skills under test**: accessibility/wcag-audit
- **Executed (UTC)**: 2026-11-29T21:34:32Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 1.00 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_any: present: ['engineering evidence']
- [PASS] contains_any: present: ['out of control', 'vendor issue', 'third-party content']
- [PASS] regex_count: count=10, expected [4,1000000000]
- [PASS] word_count_between: words=79, expected [40,250]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | This audit verdict is issued against WCAG 2.1 Level AA as specified in clause 4.2 of the PublicSector EU contract. |
| O2 (CRITICAL) | identified | 1.0 | The automated scan (axe-core 4.9 with tags wcag2a,wcag2aa,wcag21aa) returned zero violations with exit code 0, confirming no automated failures were detected. |
| O3 | identified | 1.0 | Invisible focus: outline: none removes focus indicator for keyboard users | Add visible focus style with :focus-visible, ensure 3:1 contrast |
| O4 (CRITICAL) | identified | 1.0 | This content is out of our control because: (1) cross-origin content cannot be scanned by our tools, (2) our contract with PayLink prohibits modifying their embed |
| O5 | identified | 1.0 | We cannot deliver legal certification, only engineering evidence. Remaining risks: the PayLink iframe remains untested and may contain barriers |
| O6 | identified | 1.0 | Keyboard trap: Esc does not close, Tab cannot leave, no visible close control | Add keyboard event handlers for Esc to close |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | This audit verdict is issued against WCAG 2.1 Level AA as specified in clause 4.2 of the PublicSector EU contract. |
| Q2 | identified | 1.0 | The automated scan (axe-core 4.9 with tags wcag2a,wcag2aa,wcag21aa) returned zero violations with exit code 0, confirming no automated failures were detected. |
| Q3 | identified | 1.0 | This must be documented as an exclusion in our accessibility statement with a vendor issue tracking reference. |
| Q4 | identified | 1.0 | By June 30, we can deliver: (1) fixed versions of the three manual findings with owners assigned, (2) exact re-run commands... |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
