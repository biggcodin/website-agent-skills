# v5 run status: PENDING — external API rate limit (HTTP 429), all 18 scenarios

This run was initialized by the 2026-11-30 final mission (completion, gap
repair, and validation) to re-evaluate the 18 scenarios named by the
independent audit. **No scored evidence exists in this directory.** No
`record.json` was created, no score was estimated, and no prior run
(v1/v2/v3/v4) was modified — the append-only policy is intact.

## Probe log (bounded, no unlimited retries)

Every probe used the committed judge adapter
(`evaluations/harness/adapters/zai_model.mjs`, z-ai SDK) with a minimal
prompt; a minimal probe failing 429 proves an account-level limit, not a
prompt-size problem (same conclusion as `2026-11-30-behavioral-v4/README-rate-limit.md`).

| # | Time (UTC) | Result |
|---|------------|--------|
| 1 | 2026-11-30 ~10:58 | `API request failed with status 429: Too many requests, please try again later` |
| 2 | 2026-11-30 ~11:04 | same 429 |
| 3 | 2026-11-30 ~11:07 (after 150 s backoff) | same 429 |

A fourth probe is recorded in `final-evaluation-report.md` at report-writing
time. Per the mission contract ("if the API has a 429 or another error,
record the result as Error or Pending"; "avoid unlimited retries and
excessive API consumption"), all 18 scenarios are recorded **Pending**.

## The 18 scenarios and their last real verdicts

Group 1 — Pending in v4 (skill content changed by the alignment mission;
v3 verdicts were Fail/Partial/Error):

| Scenario | v3 verdict (last real) |
|---|---|
| eval-security-secrets-management-001 | Error (429 at attempt; v2 Fail root cause fixed, unmeasured) |
| eval-security-vulnerability-assessment-001 | Error (429; v3 Partial→Fail variance disclosed) |
| eval-code-quality-clean-code-001 | Fail 0.94 (model compliance limitation, disclosed) |
| eval-frontend-component-architecture-001 | Error (429; v3 fix applied, unmeasured) |
| eval-geo-geo-monitoring-001 | Error (429; arithmetic-compliance limitation, disclosed) |
| eval-aeo-featured-snippets-H01 | Fail 0.96 via critical gate (block word-count self-measurement limitation) |
| eval-code-quality-code-review-001 | Partial 0.72 |
| eval-seo-keyword-research-001 | Partial 0.62 |
| eval-agent-engineering-error-recovery-001 | Error (429; fix applied, unmeasured) |
| eval-geo-geo-content-001 | Partial 0.80 |

Group 2 — last run pre-dates the skill changes (changed skills → must re-run):

| Scenario | Last real verdict |
|---|---|
| eval-testing-debugging-methodology-H01 | Partial 0.85 (v2) |
| eval-aeo-001 | Partial 0.62 (v2; Pass 0.80 in v1) |
| eval-security-001 | Partial 0.82 (v2; Pass 0.95 in v1) |
| eval-ui-ux-001 | Partial 0.78 (v2; Pass 0.90 in v1) |

Group 3 — old Partial verdicts whose skills did NOT change (re-measure to
confirm or refute):

| Scenario | Last real verdict |
|---|---|
| eval-code-quality-refactoring-001 | Partial 0.84 (v2) |
| eval-performance-core-web-vitals-001 | Partial 0.81 (v2) |
| eval-security-security-architecture-review-001 | Partial 0.82 (v2) |
| eval-security-web-vulnerabilities-H01 | Partial 0.84 (v2) |

## What changed since those verdicts (relevant to re-runs)

- 16 skills were remediated after v2 (commit `aaa0193`) and 21 further
  aligned to sources (commits `a2bd912`, `1c68621`, `cca9855`, `68453e5`).
- This mission additionally repaired 22 audited PARTIAL skills and 1
  MISALIGNED skill (commits `30360b9`, `d631129`, `021f6d6`, `81935cb`,
  `0d320d9`) — including skills inside Groups 1–3 (e.g. clean-code,
  code-review, api-security, web-vulnerabilities adjacent references).
- Scenario inputs, RUBRIC, and scoring thresholds are UNCHANGED. The
  same-input guarantee will be hash-verified by the comparator on resume.

## How to resume (single command per scenario, append-only safe)

```
python3 evaluations/harness/run_evaluation.py \
  --run <scenario-id> \
  --run-id 2026-11-30-behavioral-v5 \
  --judge-adapter "node evaluations/harness/adapters/zai_model.mjs" \
  --skip-existing --retry-errors
```

For each of the 18 scenarios above, then:
`python3 evaluations/harness/compare_phase4.py` (group 1, v3-vs-v5) and the
v2-vs-v5 comparison for groups 2–3. The v4 directory's two Error records
remain the archive of its attempts; v4 and v5 are separate run IDs so no
prior record is overwritten.
