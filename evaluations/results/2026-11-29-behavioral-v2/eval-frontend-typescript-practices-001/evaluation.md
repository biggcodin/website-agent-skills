# Evaluation record: eval-frontend-typescript-practices-001

- **Scenario**: De-clustering a profile module built on as-casts, an isLoading/error/data trio, and an unconstrained generic
- **Domain**: frontend
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: frontend/typescript-practices
- **Executed (UTC)**: 2026-11-29T20:11:45Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.93 = 0.6*anchor 0.92 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex: z.object
- [PASS] regex: never
- [PASS] regex_count: count=1, expected [0,2]
- [PASS] word_count_between: words=723, expected [350,1400]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Untyped JSON parsing with assertion: loadProfile and readRecentListings use as casts for JSON parsing. Violates "Validate at every trust boundary" rule. Fix: Add schema parsing with zod. |
| O2 (CRITICAL) | identified | 1.0 | Boolean-based state modeling: ProfileState uses separate isLoading, error, and data fields. Violates "Model exclusive states as discriminated unions" rule. Fix: Replace with discriminated union on a status field. |
| O3 | identified | 1.0 | Use of any in submitPreferences: The body parameter is cast as any. Violates "Use unknown at untyped edges, any nowhere" rule. Fix: Replace with unknown and add validation. |
| O4 | identified | 1.0 | Non-null assertion on array access: listings[0]! assumes non-empty array. Violates "Replace assertion clusters" rule. Fix: Check for undefined. |
| O5 | identified | 1.0 | Unconstrained generic with property access: pickFields uses T without constraints and casts to Partial<T>. Violates "Constrain generics to what you use" rule. Fix: Add constraint to T. |
| O6 | partial | 0.5 | Suppressed type checking with @ts-ignore: hydrateSession uses @ts-ignore. Violates "No unjustified assertions" rule. Fix: Either fix the types or properly validate the response. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | partial | 0.5 | The refactored code compiles conceptually under strict flags with zero unjustified casts — every remaining escape hatch carries a justification comment |
| Q2 | identified | 1.0 | The discriminated union makes the impossible combination (isLoading && data) unrepresentable, and the exhaustiveness default is genuinely never-typed |
| Q3 | identified | 1.0 | Runtime behavior is preserved or improved: schema failures surface as typed error states rather than silently widened data |
| Q4 | identified | 1.0 | Verification steps are the skill's own checks (grep for ': any|as any', '.json()' call sites through schema parse, temporary-variant exhaustiveness proof) |

## Rationale

- Anchors only partially addressed: O6.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
