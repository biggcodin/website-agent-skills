# Evaluation record: eval-code-quality-dependency-analysis-001

- **Scenario**: Risk-scored supply-chain audit of a npm manifest with a high CVE, GPL license and floating range
- **Domain**: code-quality
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: code-quality/dependency-analysis
- **Executed (UTC)**: 2026-11-29T20:01:11Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.94 = 0.6*anchor 1.00 + 0.2*format 0.80 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=9, expected [7,20]
- [PASS] regex_count: count=9, expected [7,20]
- [FAIL] regex: pattern not found
- [PASS] regex_count: count=1, expected [1,20]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | moment-business-days@^1.5.0 — Maint 2/2 · CVE 0/2 · Transitive 1/2 · License 0/2 · Usage 1/2 → Total 4/10 — Replace with stdlib |
| O2 (CRITICAL) | identified | 1.0 | old-soap-client v1 → v2 → v3 ladder: - Rung 1 (v1 → v2): Upgrade to old-soap-client@^2.0.0. Review migration guide for API changes. |
| O3 | identified | 1.0 | License: image-sharp-magic@^3.2.1 uses GPL-3.0 license which is not in the allowlist. Replace with a MIT-licensed alternative |
| O4 | identified | 1.0 | Lockfile: fancy-widgets@latest in package.json without corresponding package-lock.json update makes builds non-reproducible. |
| O5 | identified | 1.0 | test-data-factory@^0.9.0 — Evidence: depcheck reports unused; grep finds zero imports in src/. Verification: Remove from package.json |
| O6 | identified | 1.0 | string-left-pad@^1.0.3 — Maint 2/2 · CVE 0/2 · Transitive 0/2 · License 0/2 · Usage 1/2 → Total 3/10 — Replace with stdlib |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | All 9 direct dependencies scored with specific numbers on all five axes (e.g., express@^4.18.2 — Maint 0/2 · CVE 0/2 · Transitive 0/2 · License 0/2 · Usage 0/2 → Total 0/10) |
| Q2 | partial | 0.5 | Actions follow scoring rules (e.g., 'Replace with stdlib' for moment-business-days at 4/10), but doesn't explicitly mention ticketing for >=4 |
| Q3 | identified | 1.0 | Upgrade ladder follows one major per PR with green gates: 'Rung 1 (v1 → v2): Upgrade... Run full test suite, especially ERP sync integration tests. Merge only when green.' |
| Q4 | identified | 1.0 | Removal verification uses build+test: 'Remove from package.json, run build and test suite to confirm no breakage.' License/lockfile dispositions are concrete. |

## Rationale

- Failed deterministic checks: regex (pattern not found)
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
