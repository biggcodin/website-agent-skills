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

Interpretation guidance:

- **Pass** (>= 0.80): the skill-guided output addressed the planted issues
  and satisfied the required format.
- **Partial** (0.50-0.79): the skill helped but had notable gaps — read the
  missed anchors; they are the improvement backlog for the skill's content.
- **Fail** (< 0.50): the output did not reflect the skill's guidance.
- **Unscored / Error**: infrastructure problems; the system refuses to
  guess. Re-run.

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

## 7. Relationship to CI

CI (`.github/workflows/validate.yml`) runs the structural pipeline only.
Behavioral evaluation is not in CI because it requires live model access;
results are committed as history instead (see
`evaluations/results/`). If you want scheduled evaluations, run the
harness from a scheduled environment with your adapter of choice and
commit the resulting run directory.
