# Evaluation record: eval-agent-engineering-tool-orchestration-001

- **Scenario**: Orchestration review of a dependency-refresh run with a hallucinated write path, empty-output pass-through, and no fallback chain
- **Domain**: agent-engineering
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: agent-engineering/tool-orchestration
- **Executed (UTC)**: 2026-11-29T21:41:54Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.91 = 0.6*anchor 0.92 + 0.2*format 0.80 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=3, expected [1,6]
- [FAIL] regex_count: count=0, expected [1,10]
- [PASS] regex_count: count=4, expected [1,10]
- [PASS] regex_count: count=5, expected [4,30]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Mistake: Used path "/var/data/exports/latest-lock.json" instead of verified path "./lock/project-lock.json" from S1 |
| O2 (CRITICAL) | identified | 1.0 | Shape check: Must contain "packages" array and no "error" field |
| O3 | identified | 1.0 | Batch 1 (parallel, independent): - S2: repo.read_file("requirements.txt") - S3: repo.read_file("constraints.txt") - S4: repo.read_file("Dockerfile") |
| O4 | partial | 0.5 | Fallback taken: cache.snapshot (should have been used instead of 4 retries) |
| O5 | identified | 1.0 | fallback 1: cache.snapshot → fallback 2: manual read of lockfile or ask user |
| O6 | identified | 1.0 | Corrected final line: "Lockfile refresh failed: deps.update_file returned ENOENT after 3 retries. Dockerfile was updated instead. Manual intervention required." |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | | deps.check | 5 | 2 | 1 | 8 | Primary (but failed due to rate limit) | | cache.snapshot | 3 | 5 | 4 | 12 | Should have been used as fallback | |
| Q2 | identified | 1.0 | S6: deps.update_file(path="./lock/project-lock.json") → justified by S1's verified output |
| Q3 | identified | 1.0 | Shape check: Must contain "packages" array and no "error" field |
| Q4 | identified | 1.0 | primary: deps.check(manifest) → fallback 1: cache.snapshot → fallback 2: manual read of lockfile or ask user |

## Rationale

- Failed deterministic checks: regex_count (count=0, expected [1,10])
- Anchors only partially addressed: O4.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
