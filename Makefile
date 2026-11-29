.PHONY: validate catalog test ci evaluate-list evaluate evaluate-v2 report-v2 coverage-v2

# Validate the entire skill library (structure, spec, links, duplicates, ...)
validate:
        python3 scripts/validate_skills.py

# Regenerate docs/skill-catalog.md from live skill metadata
catalog:
        python3 scripts/generate_catalog.py

# Run the validator test suite
test:
        python3 -m unittest discover -s tests -v

# Everything CI runs
ci: validate test

# List behavioral evaluation scenarios
evaluate-list:
        python3 evaluations/harness/run_evaluation.py --list

# Run behavioral evaluations (requires a model adapter; see docs/evaluation.md)
evaluate:
        python3 evaluations/harness/run_evaluation.py --all --adapter "python3 evaluations/harness/adapters/zai_cli.py"

# Phase-2 full run: 80 per-skill scenarios + 13 hard variants, separate judge
# adapter, cost-capped and append-only. Judge model via EVAL_MODEL env.
evaluate-v2:
        python3 evaluations/harness/run_evaluation.py --all \
                --run-id 2026-11-29-behavioral-v2 --skip-existing --jobs 3 \
                --max-calls 400 --max-tokens 3500 \
                --adapter "python3 evaluations/harness/adapters/zai_cli.py" \
                --judge-adapter "node evaluations/harness/adapters/zai_model.mjs"

# Aggregate the Phase-2 run into report.md + coverage.json
report-v2:
        python3 evaluations/harness/report.py --run-id 2026-11-29-behavioral-v2
