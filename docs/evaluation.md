# Behavioral Evaluation — Operational Guide

How to run, interpret, and extend the behavioral evaluation system. The
system design lives in `evaluations/README.md`; scoring rules live in
`evaluations/RUBRIC.md`. This guide covers operations.

## 1. Why this exists

Structural validation (`scripts/validate_skills.py`, run by CI) proves the
library is well-formed: files, frontmatter, links, duplicates, catalog
freshness. It cannot prove that a skill **produces good work** when an AI
agent applies it to a real task. The behavioral evaluation system answers
that second question by:

1. giving a real model the full SKILL.md content plus a concrete task with
   a real input artifact,
2. collecting the model's output verbatim,
3. scoring it against deterministic format checks and an evidence-required
   LLM judge,
4. classifying the result as **Pass / Partial / Fail** (plus honest
   **Unscored / Error** states) with a full evidence record.

The two pipelines are deliberately independent: no shared code, no shared
configuration, and CI runs only the structural pipeline (behavioral
evaluation requires model access and is run on demand).

## 2. Prerequisites

- Python 3.8+ (stdlib only; no extra packages needed).
- A model adapter. Two ship with the library:

| Adapter | Command | Notes |
|---|---|---|
| z-ai CLI | `python3 evaluations/harness/adapters/zai_cli.py` | Used for the committed sample run. Reports the concrete model name (e.g. `glm-4-plus`). Does not expose temperature/max_tokens; this is disclosed in each record. |
| OpenAI-compatible | `python3 evaluations/harness/adapters/openai_compat.py` | Works with any `/chat/completions` endpoint. Requires `EVAL_MODEL`, `OPENAI_API_KEY`, optional `OPENAI_BASE_URL`. Applies temperature and max_tokens. |

To support a different backend, write an adapter script following the
protocol in `evaluations/harness/adapters/` (JSON on stdin:
`{system, user, temperature, max_tokens}`; JSON on stdout:
`{text, model, temperature_applied, usage, error}`) and pass it via
`--adapter`.

## 3. Running evaluations

```bash
# Discover scenarios
python3 evaluations/harness/run_evaluation.py --list

# Validate scenario files without any model calls
python3 evaluations/harness/run_evaluation.py --dry-run

# Run one scenario
python3 evaluations/harness/run_evaluation.py --run eval-seo-001 \
  --adapter "python3 evaluations/harness/adapters/zai_cli.py"

# Run everything (writes evaluations/results/<timestamp>/)
python3 evaluations/harness/run_evaluation.py --all \
  --adapter "python3 evaluations/harness/adapters/zai_cli.py"

# Batched execution sharing one run directory
python3 evaluations/harness/run_evaluation.py --run eval-aeo-001 \
  --run-id 2026-11-29-behavioral-v1 ...
```

Each scenario costs two model calls (generation + judging). Exit code is
non-zero if any scenario ended Error/Unscored/Fail.

## 4. Reading results

Per scenario, `evaluations/results/<run-id>/<scenario-id>/` contains:

| File | Content |
|---|---|
| `record.json` | Machine-readable evidence: model name, adapter, temperature handling, UTC time, sha256 of every skill file, input file, prompt, and output; component scores; status. |
| `output.md` | The candidate output, verbatim and unedited. |
| `prompt.md` | The exact prompt sent to the model. |
| `judge-raw.md` | The judge's raw response. |
| `evaluation.md` | Human-readable scoring: deterministic check results and anchor/quality verdicts with verbatim evidence quotes. |

`run-summary.md` aggregates the run. For the committed sample run, see
`evaluations/results/2026-11-29-behavioral-v1/run-summary.md` (model
`glm-4-plus`, 11 scenarios, 11 domains).

Interpretation guidance (v2 rules — see RUBRIC.md):

- **Pass** (>= 0.85 AND no critical failure): the skill-guided output
  addressed the planted issues, satisfied the required format, and hit
  every critical anchor/check.
- **Partial** (0.50-0.84, or Pass capped by one missed critical anchor):
  the skill helped but had notable gaps — read the missed anchors; they
  are the improvement backlog for the skill's content.
- **Fail** (< 0.50, or any failed critical format check, or >= 2 missed
  critical anchors): the output did not reflect the skill's guidance, or
  it failed a hard requirement. Scores like 0.96 can still be Fail when a
  critical check fails — by design.
- **Unscored / Error**: infrastructure problems; the system refuses to
  guess. Re-run with `--retry-errors` (Error records are archived under
  `failed-attempts/`, never deleted).

## 5. What the scores can and cannot prove

Can prove (deterministic or evidence-backed):
- Whether specific planted issues were addressed, with verbatim quotes.
- Whether required output format constraints were met (measured by code).
- Which model version produced which result, from which skill content
  versions (sha256).

Cannot prove (disclosed limitations):
- That the judge is perfectly objective (LLM-as-judge subjectivity;
  mitigated by conservative persona + mandatory evidence + verbatim
  audit trail).
- That results generalize beyond the planted scenarios.
- Full determinism across runs: the same scenario can score differently on
  a re-run (e.g. `eval-aeo-001` scored 0.725 in a smoke run and 0.80 in
  the committed run — both stored under `evaluations/results/`). Treat
  small differences as noise; investigate large ones.

## 6. Adding a scenario (extension guide)

1. `mkdir -p evaluations/scenarios/<domain>/eval-<domain>-00N/input`
2. Author `scenario.md`:
   - Frontmatter: `id`, `domain`, `title`, `version`,
     `skills-under-test` (list), `input-files` (list), and optional
     `anchor-weight` / `format-weight` / `quality-weight` (must sum to 1).
   - Body sections (all required): `## Task`, `## Required output`,
     `## Expected output (reference)`, `## Seeded anchors` followed by a
     ```json array, `## Quality criteria` followed by a ```json array,
     `## Format checks` followed by a ```json array.
   - Recommended optional sections: `## What a weak output looks like`,
     `## Repeatability notes` (used by reviewers, ignored by the runner).
3. Put the real input artifact(s) under `input/`.
4. `python3 evaluations/harness/run_evaluation.py --dry-run` — must print
   `OK` for the new scenario.
5. Run it; commit the scenario, input, and (if you want it on record) the
   result directory.

Format-check types available: `contains_all`, `contains_any`,
`contains_none`, `regex`, `regex_count` (per-line), `word_count_between`,
`line_length_between`. Scenario discovery is automatic — no registration.

## 6b. Phase-2 operations: per-skill coverage, independent judge, cost control

The Phase-2 run (`2026-11-29-behavioral-v2`) executes 104 scenarios: 80
per-skill baselines + 13 hard variants + the 11 domain-level Phase-1
scenarios under the same runner.

```bash
# Full Phase-2 run (cost-capped, resumable, append-only)
make evaluate-v2

# Same, explicitly
python3 evaluations/harness/run_evaluation.py --all \
  --run-id 2026-11-29-behavioral-v2 --skip-existing --jobs 3 \
  --max-calls 400 --max-tokens 3500 \
  --adapter "python3 evaluations/harness/adapters/zai_cli.py" \
  --judge-adapter "node evaluations/harness/adapters/zai_model.mjs"

# Retry only scenarios whose record status is Error (rate limits etc.);
# failed attempts are archived under failed-attempts/, never deleted
python3 evaluations/harness/run_evaluation.py --all \
  --run-id 2026-11-29-behavioral-v2 --skip-existing --retry-errors \
  --jobs 1 \
  --adapter "python3 evaluations/harness/adapters/zai_cli.py" \
  --judge-adapter "node evaluations/harness/adapters/zai_model.mjs"

# Aggregate the run into report.md + coverage.json
make report-v2
```

Cost and pacing controls:

- `--max-calls N` — hard budget on adapter calls (generation + judge);
  scenarios past the budget are skipped and logged to `skips.jsonl`.
- `--jobs N` — concurrency; `--jobs 1` is the polite mode when the backend
  rate-limits (HTTP 429). The harness retries with exponential backoff.
- `--limit`, `--domain`, `--difficulty` — subset selection for cheap
  partial runs.
- `--skip-existing` — append-only reruns; committed evidence is preserved.

Judge independence: the v2 run requests a separate judge model through
`adapters/zai_model.mjs` (`EVAL_MODEL`). In the committed environment the
gateway pinned every request to `glm-4-plus`; every record therefore says
`independence: "unavailable: same model identity served"` with the
requested identity stored beside it. This is the honest state: the
architecture supports a true second model (point `--judge-adapter` at any
OpenAI-compatible endpoint), but cross-model judging was NOT verifiable in
the committed run.

## 6c. Reading the Phase-2 report

`evaluations/results/2026-11-29-behavioral-v2/report.md` (generated by
`evaluations/harness/report.py`) answers, with evidence paths:

- skills tested vs. total (80/80 expected), scenarios executed vs. defined;
- Pass / Partial / Fail / Unscored / Error counts;
- per-skill verdict matrix (worst-status aggregation across a skill's
  baseline + hard scenarios) with critical-miss details;
- weak skills and the concrete remediation backlog (which anchor or
  critical check failed, in which scenario, with which evidence file);
- judge-independence disclosure and cost (calls, tokens);
- any unexecuted scenario with its reason.

## 7. Relationship to CI

CI (`.github/workflows/validate.yml`) runs the structural pipeline only.
Behavioral evaluation is not in CI because it requires live model access;
results are committed as history instead (see
`evaluations/results/`). If you want scheduled evaluations, run the
harness from a scheduled environment with your adapter of choice and
commit the resulting run directory.

## 6d. Phase-3 operations: evidence-based remediation of weak skills

Phase 3 closes the loop: the v2 report's remediation backlog (13 skills =
8 Fail + 5 Partial with a fully-missed critical anchor, plus 3 score-driven
Partials with identified content gaps) was root-caused per skill — SKILL.md,
scenario, verbatim model output, judge evidence — and classified as
**content** (rule missing), **rule-application** (rule exists, self-check
missing), or **model** (instruction-following/variance; disclosed, never
"fixed" by test-tailoring).

16 skills were edited with minimal, general fixes (verbatim-evidence rules,
measured self-checks, contract compliance, evidence-citation, encoded-echo
FP pattern, vendor-CSS layering, shared-credential threat prompt, SoV
recompute-after-corrections discipline, and more — see the per-skill table
in the run's `phase3-remediation-report.md`).

Re-verification (`2026-11-29-behavioral-v3`): the 20 affected scenarios were
re-executed on **byte-identical inputs** (hash-verified), as an append-only
run; v1/v2 runs remain untouched. `make compare-v3` prints the machine
checked before/after table (input hashes, per-skill content-hash deltas,
verdict and score deltas). Outcomes: 6 skills improved to Pass, code-review
improved Fail→Partial; persistent failures are reported honestly with their
classified root cause; one regression (vulnerability-assessment) is
disclosed as run variance with its targeted anchor improved.

Operations:

```make
make evaluate-v3-fixes   # rerun the 20 affected scenarios (append-only)
make report-v3           # aggregate the run into report.md + coverage.json
make compare-v3          # before/after comparison vs v2 records
```
