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

# Phase-3 remediation rerun: only scenarios of skills refined after the v2
# evidence review; same inputs as v2, append-only, separate judge adapter.
evaluate-v3-fixes:
	for sid in eval-code-quality-code-review-001 eval-seo-keyword-research-001 \
	           eval-frontend-component-architecture-001 eval-code-quality-clean-code-001 \
	           eval-geo-geo-monitoring-001 eval-accessibility-wcag-audit-001 \
	           eval-accessibility-wcag-audit-H01 eval-security-secrets-management-001 \
	           eval-security-secrets-management-H01 eval-testing-unit-integration-testing-001 \
	           eval-aeo-featured-snippets-001 eval-aeo-featured-snippets-H01 \
	           eval-agent-engineering-error-recovery-001 eval-security-vulnerability-assessment-001 \
	           eval-geo-geo-content-001 eval-geo-geo-content-H01 eval-seo-seo-audit-001 \
	           eval-agent-engineering-tool-orchestration-001 eval-security-threat-modeling-001 \
	           eval-frontend-css-engineering-001; do \
	  EVAL_MODEL=$(EVAL_MODEL) python3 evaluations/harness/run_evaluation.py --run $$sid \
	    --run-id 2026-11-29-behavioral-v3 --skip-existing --max-calls 60 --max-tokens 3500 \
	    --adapter "python3 evaluations/harness/adapters/zai_cli.py" \
	    --judge-adapter "node evaluations/harness/adapters/zai_model.mjs"; \
	done

# Aggregate the Phase-3 rerun into report.md + coverage.json (v3 run)
report-v3:
	python3 evaluations/harness/report.py --run-id 2026-11-29-behavioral-v3

# Before/after comparison for the Phase-3 remediation
compare-v3:
	python3 evaluations/harness/compare_phase3.py
