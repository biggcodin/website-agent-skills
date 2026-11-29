.PHONY: validate catalog test ci evaluate-list evaluate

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
