.PHONY: validate catalog test ci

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
