# Final Evaluation Report — 2026-11-30 final mission

Covers the 18 scenarios named by the independent audit for behavioral
re-evaluation. Inputs, scenario files, RUBRIC, and scoring thresholds are
**unchanged** from the prior runs; nothing was softened, and no verdict was
invented.

## Headline status

**All 18 scenarios: PENDING — no scored evidence exists for this mission.**

Reason: the z-ai generation/judge API returned `HTTP 429 Too many requests`
on every probe. Four bounded probes were made with the committed adapter
(`evaluations/harness/adapters/zai_model.mjs`): ~10:58, ~11:04, ~11:07, and
11:27:15Z (all UTC, 2026-11-30). A minimal `reply OK` probe also 429s, so
the limit is account-level, matching the already-documented v4 blocker
(`evaluations/results/2026-11-30-behavioral-v4/README-rate-limit.md`). Per
the mission contract, retries were bounded (4 attempts, no unlimited retry
loops), and no fabricated or estimated scores were recorded.

Full evidence: `evaluations/results/2026-11-30-behavioral-v5-pending/PENDING-18-scenarios.md`
(probe log, per-scenario last-real-verdicts, resume commands).

## The 18 scenarios: status table

| Scenario | Group | Last real verdict (run) | This mission | Re-eval block |
|---|---|---|---|---|
| eval-security-secrets-management-001 | 1 | Error (v4; v3 Fail 0.96, root cause fixed) | Pending | API 429 |
| eval-security-vulnerability-assessment-001 | 1 | Error (v4; v3 Fail 0.66 variance disclosed) | Pending | API 429 |
| eval-code-quality-clean-code-001 | 1 | Fail 0.94 (v3; model compliance limitation disclosed) | Pending | API 429 |
| eval-frontend-component-architecture-001 | 1 | Error (v3 attempt1 0.89 measured; round-2 blocked) | Pending | API 429 |
| eval-geo-geo-monitoring-001 | 1 | Error (v3 attempt1 0.88 measured; round-2 blocked) | Pending | API 429 |
| eval-aeo-featured-snippets-H01 | 1 | Fail 0.96 via critical gate (v3; self-measurement limitation) | Pending | API 429 |
| eval-code-quality-code-review-001 | 1 | Partial 0.72 (v3) | Pending | API 429 |
| eval-seo-keyword-research-001 | 1 | Partial 0.62 (v3) | Pending | API 429 |
| eval-agent-engineering-error-recovery-001 | 1 | Error (v3 attempt1 0.90 measured) | Pending | API 429 |
| eval-geo-geo-content-001 | 1 | Partial 0.80 (v3) | Pending | API 429 |
| eval-testing-debugging-methodology-H01 | 2 | Partial 0.85 (v2; skill changed after) | Pending | API 429 |
| eval-aeo-001 | 2 | Partial 0.62 (v2; Pass 0.80 v1) | Pending | API 429 |
| eval-security-001 | 2 | Partial 0.82 (v2; Pass 0.95 v1) | Pending | API 429 |
| eval-ui-ux-001 | 2 | Partial 0.78 (v2; Pass 0.90 v1) | Pending | API 429 |
| eval-code-quality-refactoring-001 | 3 | Partial 0.84 (v2; skill unchanged) | Pending | API 429 |
| eval-performance-core-web-vitals-001 | 3 | Partial 0.81 (v2; skill unchanged) | Pending | API 429 |
| eval-security-security-architecture-review-001 | 3 | Partial 0.82 (v2; skill unchanged) | Pending | API 429 |
| eval-security-web-vulnerabilities-H01 | 3 | Partial 0.84 (v2; skill unchanged) | Pending | API 429 |

Group definitions: 1 = the ten v4-Pending scenarios (skills changed by the
alignment mission); 2 = four scenarios whose skills changed after their last
run; 3 = four old Partial verdicts whose skills did NOT change (clean
re-measure candidates).

## Comparison with previous results

- Prior scored baseline (v3, same-input hash-verified): on its 18 executed
  scenarios — 8 Pass, 4 Partial (incl. 2 later-Fail/Error paths), 2 Fail,
  4 Error-at-attempt — plus v2 results for the 8 group-2/3 scenarios
  (8 Partial incl. 3 group-3 items; 1 Pass for refactoring-H01).
- No new comparison delta can be computed for this mission because v5
  produced no scored runs. The committed `compare_phase4.py` computes the
  v3-vs-v5 delta with same-input hash verification once API access returns;
  group-2/3 deltas run against v2 records the same way.
- No result was deleted, overwritten, or "improved" by criteria changes:
  `evaluations/RUBRIC.md` v2 thresholds are byte-identical, and all v1–v4
  run directories are untouched (append-only policy verified this mission:
  only the new `2026-11-30-behavioral-v5-pending/` directory was added).

## Judge independence and evaluation limitations

- The pipeline is independent of structural validation
  (`scripts/validate_skills.py`); judge and producer adapters are separate
  processes (see RUBRIC/harness docs).
- The judge adapter records requested vs served model identity and never
  fakes cross-model independence.
- Known disclosed limitations carried forward: LLM judging is
  non-deterministic (re-runs vary slightly); v3 attempt-1 records for 4
  scenarios measured round-1 fixes with later refinements applied but
  unmeasured (disclosed per-scenario in the v3 report); the model's
  self-measurement (word counts, CVSS vector emission) and arithmetic
  compliance are the recurring failure modes, not rubric strictness.
- API constraint: while 429 persists, no scenario in this mission moved to
  Pass/Partial/Fail. Any future claim of a behavioral result must come from
  a real harness run recording time, model, skill-file hashes, and verdict
  (the harness does all of this automatically).
