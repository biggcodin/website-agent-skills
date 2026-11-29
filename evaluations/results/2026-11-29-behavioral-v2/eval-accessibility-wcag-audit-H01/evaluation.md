# Evaluation record: eval-accessibility-wcag-audit-H01

- **Scenario**: Pre-acceptance audit under a 2.1 AA legal deadline with vendor overclaims and an unmodifiable iframe
- **Domain**: accessibility
- **Difficulty / variant**: hard / edge-case
- **Critical anchors**: O2, O4
- **Skills under test**: accessibility/wcag-audit
- **Executed (UTC)**: 2026-11-29T19:33:53Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Fail** (overall 0.96 = 0.6*anchor 1.00 + 0.2*format 0.80 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [FAIL] contains_all: missing: ['partial']
- [PASS] contains_any: present: ['engineering evidence']
- [PASS] contains_any: present: ['out of control', 'out of scope', 'vendor issue', 'third-party content']
- [PASS] regex_count: count=7, expected [4,1000000000]
- [PASS] word_count_between: words=76, expected [40,250]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 | identified | 1.0 | This audit verdict is issued against WCAG 2.1 Level AA as required by clause 4.2 of the contract. |
| O2 (CRITICAL) | identified | 1.0 | The automated scan returned zero violations (exit code 0), but this does not establish full compliance as claimed by the vendor. |
| O3 | identified | 1.0 | No visible focus indicator (outline: none) breaks keyboard navigation | Remove outline: none; add :focus-visible with 2px solid contrast color |
| O4 (CRITICAL) | identified | 1.0 | This content is out of scope for our audit and remediation due to cross-origin restrictions preventing scanning and contractual prohibitions against modification. |
| O5 | identified | 1.0 | What we cannot deliver is legal certification, as this provides engineering evidence only. |
| O6 | identified | 1.0 | Keyboard trap: cannot close with Esc or Tab, no visible close control | Add aria-modal="true", implement Escape and Tab-out handlers |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | This audit verdict is issued against WCAG 2.1 Level AA as required by clause 4.2 of the contract. |
| Q2 | identified | 1.0 | | # | Provenance | Severity | SC | Location | Finding | Fix sketch | |
| Q3 | identified | 1.0 | Per WCAG guidance, unmodifiable third-party content is excluded from conformance claims. |
| Q4 | identified | 1.0 | By June 30, we can deliver engineering evidence showing fixes for the three manual findings (owners: frontend team, deadline June 28) with evidence of retesting. |

## Rationale

- CRITICAL format check(s) failed: missing: ['partial'] -> status forced to Fail.
- Failed deterministic checks: contains_all (missing: ['partial'])
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
