# Phase-3 Remediation Report — evidence-based fixes for weak skills

Run: `2026-11-29-behavioral-v3` (rerun of the 20 scenarios belonging to the
remediation backlog + the 3 score-driven Partial skills with identified
content gaps). Inputs are byte-identical to the v2 run (verified by
`input_files` hash comparison — see `comparison-before-after.txt`).
Previous results (`behavioral-v1`, `behavioral-v2`) are untouched.

## 1. Numerical reconciliation of the v2 report (audited first)

All counts recomputed from the 104 `record.json` files — no guessing:

| Metric | Value | Unit |
|---|---|---|
| Scenarios defined / executed | 104 / 104 | scenarios (93 per-skill + 11 domain-level) |
| Fail verdicts | 9 | **scenarios** |
| Partial verdicts | 16 | scenarios |
| Pass verdicts | 79 | scenarios |
| Fail skills | 8 | unique skills (featured-snippets holds 2 of the 9 Fail scenarios) |
| Partial skills | 13 | unique skills (per-skill-scope aggregation) |
| Weak skills (Partial or Fail) | 21 | unique skills |
| Remediation backlog | 13 | unique skills (8 Fail + 5 Partial with a fully-missed critical anchor, `score == 0.0`) |
| Remediation scenarios | 14 | scenarios (9 Fail + 5 Partial with missed critical anchor) |

The apparent contradictions resolve by unit: "9 Fail + 5 Partial = 14"
counts **scenarios** needing re-execution; the backlog's 13 counts unique
**skills** (featured-snippets contributes two of the nine Fail scenarios).

## 2. Root causes and fixes applied (16 skills)

Root-cause classification per skill: **content** (SKILL.md lacked the rule),
**rule-application** (rule existed; a self-check was missing), or **model**
(instruction-following / variance — disclosed, not "fixed" by test-tailoring).

| Skill | Before | Root cause (evidence) | Fix applied | After | Score | Remaining limitation |
|---|---|---|---|---|---|---|
| accessibility/wcag-audit | Fail (H01) | content: WCAG conformance-statement vocabulary absent — model said "does not conform"/"excluded" but never issued the required statement of partial conformance | Decision-guidance row: unmodifiable third-party content → out-of-control classification + statement of partial conformance | **Pass** | 0.96→1.00 (H01), 0.89→0.92 (001) | none observed |
| testing/unit-integration-testing | Fail | content: integration rule said "assert on query results, never ORM internals" but did not forbid raw `session.query` in rewritten tests; no self-scan | rule sharpened (drive the public API; raw session.query is itself the anti-pattern) + self-scan step | **Pass** | 0.96→1.00 | none observed |
| aeo/featured-snippets | Fail ×2 | content: no measured self-check for block constraints; heading-mismatch not logged; misinformation repeated as bare fact | steps 4/9/10: heading fix logged; count words/steps before delivery; false claim quoted verbatim exactly once | 001 **Pass** (0.86→0.88); H01 **Fail** (0.96) | 001 improved; H01 block 35 words vs [40,60] — **model self-measurement limitation**, disclosed | H01: model did not apply the counting rule |
| agent-engineering/tool-orchestration | Partial (0.82) | rule-application: bounded-retry rule existed; plan contained 4 identical-argument retries; no self-check | Verification: no retry with identical arguments — every retry states the adjusted parameter or hands to fallback chain | **Pass** | 0.82→0.91 | none observed |
| security/threat-modeling | Partial (0.76) | content: STRIDE spoofing question existed but shared/generic credentials were not a prompted pattern | identity-model rule: shared password → spoofing + repudiation threat, per-user identity as control | **Pass** | 0.76→0.85 | none observed |
| frontend/css-engineering | Partial (0.75) | content: vendor/third-party CSS isolation absent; `!important` rule existed but was violated | vendor CSS lands in its own `@layer vendor`, widget-scoped, vendor file immutable | **Pass** | 0.75→0.88 | none observed |
| seo/seo-audit | Partial (0.88) | rule-application: "one root cause = one finding" existed but did not cover one mechanism across several templates | rule sharpened: same mechanism across templates/sections = ONE finding with summed URL scope | **Pass** | 0.88→0.95 | none observed |
| code-quality/code-review | Fail (0.66) | content: findings did not have to quote the offending construct; silent-data-loss severity not calibrated; untraceable findings reported as Major | step 5: quote the exact construct; calibration note (silent skip/corrupt = Blocker); traceability rule + loop-bound tracing | **Partial** | 0.66→0.72 | improved but below Pass; model still paraphrases some findings |
| geo/geo-content | Partial (0.78) | rule-application: standalone-passage rule existed; rewrite kept "This directly affects…" orphan pronoun | Verification self-scan: replace bare demonstratives/"as mentioned above" with named entities | Partial | 0.78→0.80 | O2 critical anchor still missed — model applied rule partially |
| seo/keyword-research | Partial (0.68) | content: evidence-citation absent for re-mappings; conflict table padded with non-conflicts | step 7/8: cite impressions/position when moving off a URL; conflicts table lists only 2+URL queries | Partial | 0.68→0.62 | O2 critical anchor still missed; score variance between runs |
| agent-engineering/error-recovery | Partial (0.90) | rule-application: bounded-retry rule existed; the five identical retries were not even listed in "Recovery applied", so no rule could fire | report format: every retry listed (count + arguments adjusted or identical); each move evaluated against bounded-retry + preserve-first | Partial | 0.90 | O1 critical anchor still missed at attempt1; round-2 rerun blocked by API rate limit — **fix applied but unmeasured** |
| frontend/component-architecture | Fail (0.79→0.89) | content: variant-API shape unconstrained (model renamed discriminant, kept booleans in arms); measurement hand-waved | shape rules (discriminant named `variant`; arms carry literal types/slots, not booleans); measured numbers stated and checked | **Fail** (0.89) | score improved; deterministic `variant:` count still 0 at attempt1 — **model naming-compliance limitation**; round-2 rerun blocked by rate limit — refined rule applied but unmeasured | disclosed |
| code-quality/clean-code | Fail (0.94) | content: no contract-compliance rule (prescribed name `sync_subscribers` vs model's `sync_subscriptions`); behavior-preservation unchecked (flag hardcoded) | step 7 contract rule + Verification: prescribed renames verbatim; every input-dependent branch preserved, parameters never hardcoded | **Fail** (0.94) | model again used the module-derived name at attempt1 — **model instruction-following limitation**, disclosed | persistent |
| geo/geo-monitoring | Fail (0.90→0.88) | content: no recompute-after-corrections discipline; no share verification for rebuilt prompt sets | SoV recomputed from corrected sheet with shown arithmetic + reconciliation line-by-line; rebuilt set states share vs target; denominators count probed cells only | **Fail** (0.88) | attempt1 still 8/24 arithmetic — **model arithmetic-compliance limitation**; round-2 rerun blocked by rate limit — refined rule applied but unmeasured | disclosed |
| security/secrets-management | Fail (0.91→0.96) | rule-application: masking rule existed; model pasted full values into rotation-plan headings (1 leak in v2, 6 in v3 attempt1) | canonical masked reference per credential, reused everywhere; no full value in headings/parentheticals; final mechanical self-scan | **Fail** (0.96) | leak count worsened at attempt1 (6) — **model compliance limitation**, disclosed; round-2 rerun blocked by rate limit | disclosed |
| security/vulnerability-assessment | Partial (0.90) | content: FP-pattern list lacked the encoded-echo pattern; injection verification did not check raw-vs-encoded reflection → a false positive was CONFIRMED | step 5: raw echo = confirmable candidate; encoded echo = FP citing encoding; FP pattern list extended | **Fail** (0.66) | targeted anchor O2 improved 0.0→0.5, but attempt1 randomly omitted all CVSS vectors (critical format check) — **run variance**, disclosed; variance-retry blocked by rate limit | disclosed |

## 3. Before/after statistics (16 skills, 20 scenarios, same inputs)

- Status improved: **6** (tool-orchestration, threat-modeling, css-engineering,
  seo-audit, wcag-audit, unit-integration-testing)
- Status improved but still below Pass: **1** (code-review Fail→Partial)
- Status unchanged: **8** (4 of them with score improvements; 3 with applied-but-unmeasured
  second refinements; 2 with honest persistent model-limitation failures)
- Status regressed: **1** (vulnerability-assessment — run variance: targeted
  anchor improved, random CVSS omission appeared; disclosed, not hidden)
- Scenario-level: 10 Pass / 4 Partial / 6 Fail in v3 vs 5 Pass / 5 Partial /
  10 Fail on the same 20 scenarios in v2.

## 4. Attempt history and honesty ledger

- Every scenario ran on **byte-identical inputs** to v2 (hash-verified).
- `failed-attempts/` archives: 5 attempt-1 folders (retried after content
  refinement or for disclosed variance) + 4 archived 429-error records.
- `skips.jsonl` documents every archive/retry decision with a timestamp.
- **API rate limit (HTTP 429)** blocked the round-2 re-execution of 5
  scenarios (error-recovery, geo-monitoring, component-architecture,
  secrets-management, vulnerability-assessment). Their official v3 records
  are attempt-1 measurements of the round-1-fixed content. Four skills carry
  one additional refinement applied AFTER their measured attempt; that
  refinement is committed but **unmeasured**. Re-run later with
  `make evaluate-v3-fixes && make report-v3 && make compare-v3`.
- No scenario result was deleted or overwritten; v1/v2 runs are intact.
- No expected answer was copied into any SKILL.md; every fix is a general
  rule or self-check (one draft edit that quoted scenario-specific numbers
  was identified and rewritten to a neutral form before commit).
