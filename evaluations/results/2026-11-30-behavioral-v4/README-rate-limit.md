# v4 run status: BLOCKED ON EXTERNAL API RATE LIMIT

## What happened

- Run `2026-11-30-behavioral-v4` was initialized to re-execute the 10
  scenarios whose v3 verdicts were Fail or Partial, after the
  source-alignment fixes (commits a2bd912, 1c68621, cca9855, 68453e5).
- First execution attempt (2026-11-30 ~06:20 UTC): every generation call
  returned `HTTP 429 Too many requests` from the z-ai API. The harness
  retried 5x per scenario per the adapter contract; a minimal
  `z-ai chat -p "OK"` probe also returns 429, so the limit is
  account-level, not prompt-size-related.
- Backoff retests continued for 1h40m (retries at ~2, 6, 9, 10-minute
  spacing) — all 429. No scored evidence was produced; the two Error
  records in this directory contain no scores (status Error), consistent
  with the append-only policy: nothing was faked, nothing overwritten.

## What is already true (no API needed)

- Root-cause analysis for all 10 scenarios is committed (see
  `evaluations/results/2026-11-29-behavioral-v3/` records and the v3
  comparison), and the fixes are general, evidence-based skill changes —
  no expected answers were pasted into skills, no rubric loosened, no
  scenario softened.
- `evaluations/harness/compare_phase4.py` (committed) performs the
  v3-vs-v4 before/after comparison with same-input hash verification.

## How to resume (single command, append-only safe)

```
python3 evaluations/harness/run_evaluation.py \
  --run eval-security-secrets-management-001 \
  --run-id 2026-11-30-behavioral-v4 \
  --judge-adapter "node evaluations/harness/adapters/zai_model.mjs" \
  --skip-existing --retry-errors
```

Repeat `--run <id>` for each of:

- eval-security-secrets-management-001
- eval-security-vulnerability-assessment-001
- eval-code-quality-clean-code-001
- eval-frontend-component-architecture-001
- eval-geo-geo-monitoring-001
- eval-aeo-featured-snippets-H01
- eval-code-quality-code-review-001
- eval-seo-keyword-research-001
- eval-agent-engineering-error-recovery-001
- eval-geo-geo-content-001

(`--skip-existing --retry-errors` re-executes only Error-status records
and archives the failed attempts.) Then run
`python3 evaluations/harness/compare_phase4.py` for the comparison.

Inputs are untouched since v2 — hash verification in the comparator will
confirm the same-input guarantee.
