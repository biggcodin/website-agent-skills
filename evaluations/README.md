# Behavioral Evaluation System

This layer measures how the library's skills **actually perform** when a
real AI model applies them to concrete tasks — as opposed to
`scripts/validate_skills.py`, which only proves structure and spec
compliance. The two systems are fully independent (no shared code, separate
pipelines, separate failure modes).

> Structural validation answers: "Is the library well-formed?"
> Behavioral evaluation answers: "Does following a skill produce good work?"

## Layout

```
evaluations/
  RUBRIC.md                  scoring model: Pass / Partial / Fail, weights, judge rules
  README.md                  this file
  harness/
    run_evaluation.py        the runner (stdlib-only Python, no validator imports)
    adapters/
      zai_cli.py             adapter for the `z-ai` CLI (environment-specific)
      openai_compat.py       adapter for any OpenAI-compatible endpoint
  scenarios/
    <domain>/eval-<domain>-001/
      scenario.md            task, required output, anchors, rubric (frontmatter + JSON blocks)
      input/...              the real input artifact(s) the model must work on
  results/
    <run-id>/                one directory per executed run (committed sample run exists)
      run-summary.md         generated aggregate report
      eval-<domain>-001/
        record.json          machine-readable evidence: model, hashes, scores, status
        prompt.md            verbatim prompt sent to the model
        output.md            verbatim model output (never edited)
        judge-raw.md         verbatim judge response
        evaluation.md        human-readable scoring with evidence quotes
```

## Running an evaluation

A model adapter is required — the harness refuses to produce results without
one and never fabricates output.

```bash
# List scenarios
python3 evaluations/harness/run_evaluation.py --list

# Validate scenario files without any model calls
python3 evaluations/harness/run_evaluation.py --dry-run

# Run one scenario with the z-ai CLI adapter (used for the committed sample run)
python3 evaluations/harness/run_evaluation.py --run eval-seo-001 \
  --adapter "python3 evaluations/harness/adapters/zai_cli.py"

# Run everything
make evaluate            # same as --all with the z-ai CLI adapter

# Run with your own model (any OpenAI-compatible endpoint)
export EVAL_MODEL=gpt-4o-mini
export OPENAI_API_KEY=...
python3 evaluations/harness/run_evaluation.py --all \
  --adapter "python3 evaluations/harness/adapters/openai_compat.py"
```

Per-scenario cost: one generation call + one judge call. Results are written
under `evaluations/results/<run-id>/` and are meant to be committed as the
library's evaluation history.

## What a scenario contains

1. **Real input** (`input/`): a concrete artifact with seeded, realistic
   issues (broken markup, vulnerable code, a weak draft...). Inputs are
   committed, hashed in every record, and never regenerated.
2. **Task + required output** (`scenario.md`): what the model is asked to
   do and the exact output format, derived from the skills under test.
3. **Seeded anchors**: machine-readable list of planted issues the output
   must address; each verdict requires a verbatim evidence quote.
4. **Format checks**: deterministic checks the runner executes itself.
5. **Quality criteria**: judge-scored dimensions (actionability, correctness,
   structure, no fabrication).

## Adding a scenario

1. Create `evaluations/scenarios/<domain>/eval-<domain>-00N/` with
   `scenario.md` (frontmatter: `id`, `domain`, `title`, `version`,
   `skills-under-test`, `input-files`, optional `anchor-weight`,
   `format-weight`, `quality-weight`) and body sections `## Task`,
   `## Required output`, `## Expected output (reference)`,
   `## Seeded anchors` + ```json, `## Quality criteria` + ```json,
   `## Format checks` + ```json.
2. Put the real input artifact(s) under `input/`.
3. Run `--dry-run` to validate, then execute.

The runner discovers scenarios automatically; no registration step exists.

## Design boundaries

- **No shared code with the structural validator.** The harness parses
  scenarios with its own frontmatter/JSON-block parser.
- **CI does not run behavioral evaluations** — they require model access.
  CI runs the structural pipeline only (`.github/workflows/validate.yml`).
- **Results are evidence-first.** Every score can be traced to verbatim
  quotes; `record.json` makes each run machine-auditable.
- Full operational guide: `docs/evaluation.md`.
