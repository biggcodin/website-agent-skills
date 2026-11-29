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
  RUBRIC.md                  scoring model: Pass / Partial / Fail, weights, judge rules,
                             v2 strict rules (critical gates)
  README.md                  this file
  harness/
    run_evaluation.py        the runner (stdlib-only Python, no validator imports)
    report.py                aggregate per-skill coverage report (Phase 2)
    adapters/
      zai_cli.py             adapter for the `z-ai` CLI (environment-specific)
      zai_model.mjs          adapter for the z-ai SDK with model selection
                             (independent-judge mode; records requested vs
                             served model identity honestly)
      openai_compat.py       adapter for any OpenAI-compatible endpoint
  scenarios/
    <domain>/<scenario-id>/
      scenario.md            task, required output, anchors, rubric (frontmatter + JSON blocks)
      input/...              the real input artifact(s) the model must work on
  results/
    <run-id>/                one directory per executed run (committed sample runs exist;
                             append-only — previous runs are never rewritten)
      run-summary.md         generated aggregate table
      report.md              Phase-2 per-skill coverage report (generated)
      coverage.json          machine-readable coverage map (generated)
      skips.jsonl            scenarios not executed, with reasons (if any)
      eval-...-001/
        record.json          machine-readable evidence: model, hashes, scores, status
        prompt.md            verbatim prompt sent to the model
        output.md            verbatim model output (never edited)
        judge-raw.md         verbatim judge response
        evaluation.md        human-readable scoring with evidence quotes
```

## Coverage model (Phase 2)

- **Per-skill scenarios** (`version: "2.0"`, one `skills-under-test` entry):
  every skill in the library has at least one dedicated scenario that tests
  that skill's specific guidance, not a generic domain task. 80/80 skills
  covered.
- **Hard variants** (`difficulty: hard`) for 13 flagship skills, rotating
  five difficulty types: `incomplete-input`, `ambiguous`,
  `misleading-input`, `conflicting-requirements`, `edge-case`.
- **Domain-level scenarios** (phase 1, `version: "1.0"`, several skills per
  scenario): retained for history and re-executable under the same runner.
- Scenario frontmatter v2 additions: `difficulty`, `variant`,
  `critical-anchors` (anchor ids whose outright failure caps the verdict —
  enforced mechanically, see RUBRIC.md), and `"critical": true` on any
  format check that is a hard requirement.

## Independent judge (v2)

Judging can run through a separate adapter and a different model:

```bash
python3 evaluations/harness/run_evaluation.py --all \
  --adapter "python3 evaluations/harness/adapters/zai_cli.py" \
  --judge-adapter "node evaluations/harness/adapters/zai_model.mjs"   # EVAL_MODEL=<judge model>
```

Every record stores the requested judge model and the model identity the
backend actually served. If the backend pins both roles to the same model,
the record says `independence: "unavailable: same model identity served"`
and lists the mitigations — it never claims a cross-model verdict that did
not happen. For true cross-model judging, point `--judge-adapter` at any
OpenAI-compatible endpoint (see `adapters/openai_compat.py`).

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

1. Create `evaluations/scenarios/<domain>/<scenario-id>/` with
   `scenario.md`. Phase-2 frontmatter: `id`, `domain`, `title`,
   `version: "2.0"`, `skills-under-test` (exactly one skill), `input-files`,
   `difficulty` (standard|hard), `variant` (baseline|incomplete-input|
   ambiguous|misleading-input|conflicting-requirements|edge-case),
   `critical-anchors` (1-2 anchor ids), optional `anchor-weight`,
   `format-weight`, `quality-weight`; body sections `## Task`,
   `## Required output`, `## Expected output (reference)`,
   `## Seeded anchors` + ```json, `## Quality criteria` + ```json,
   `## Format checks` + ```json.
2. Put the real input artifact(s) under `input/`.
3. Run `--dry-run` to validate, then execute.

Naming: baseline scenarios `eval-<domain>-<skill-slug>-001`; hard variants
`eval-<domain>-<skill-slug>-H01`. The runner discovers scenarios
automatically; no registration step exists.

## Design boundaries

- **No shared code with the structural validator.** The harness parses
  scenarios with its own frontmatter/JSON-block parser.
- **CI does not run behavioral evaluations** — they require model access.
  CI runs the structural pipeline only (`.github/workflows/validate.yml`).
- **Results are evidence-first.** Every score can be traced to verbatim
  quotes; `record.json` makes each run machine-auditable.
- Full operational guide: `docs/evaluation.md`.
