# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:54:22Z_

---

# Plan: CRM migration
Outcome: done means a migration report exists at output/reconciliation-report.md, satisfies complete data transfer with no critical errors, verified by reconciliation report and spot checks.
Constraints: deadline end of sprint (10 working days), use existing validation script and field mapping, use staging API sandbox access.

## Subtasks
| ID | Subtask | Depends on | Parallel-safe | Success criteria | Skill/tool |
|----|---------|-----------|---------------|------------------|------------|
| S1 | Run existing validation script on source data | — | yes — no shared writes | PASS when script exits with code 0 and no errors logged — verified by `./scripts/validate_rows.py customers-2023.csv` | script-execution |
| S2 | Build data importer using field mapping | S1 | no — depends on S1 output | PASS when importer script compiles without errors — verified by `python -m py_compile importer.py` | script-development |
| S3 | Run data importer against staging API | S2 | no — depends on S2 output | PASS when importer script completes with exit code 0 — verified by `python importer.py` | script-execution |
| S4 | Verify migration results | S3 | no — depends on S3 output | PASS when migration report shows all records processed with <5% error rate — verified by `grep "processed" output/migration-report.txt` | report-analysis |
| S5 | Write reconciliation report | S4 | yes — no shared writes | PASS when reconciliation report exists with summary statistics — verified by `ls output/reconciliation-report.md` | document-creation |
| S6 | Spot-check 10 random customers in staging UI | S3 | yes — no shared writes | PASS when all 10 spot checks pass validation — verified by `grep "PASS" output/spot-checks.log` | ui-testing |
| S7 | Draft ops sign-off summary | S5 | yes — no shared writes | PASS when signoff summary exists with key metrics — verified by `ls output/signoff-summary.md` | document-creation |
| S8 | Add risk appendix to signoff summary | S7 | no — depends on S7 output | PASS when signoff summary includes risk section — verified by `grep "Risk" output/signoff-summary.md` | document-creation |

## Execution order
Wave 1 (parallel): S1, S6* → Wave 2: S2 → Wave 3: S3 → Wave 4: S4 → Wave 5: S5 → Wave 6: S7 → Wave 7: S8 → Verify: S4, S5, S6, S7, S8

*\*Note: S6 can start in parallel with S1 but verification must wait until after S3 completes*

## Open assumptions
- Field mapping in docs/crm-field-map.md is current for this migration — validation: confirm with CRM team before execution
- Staging API sandbox has sufficient capacity for full migration — validation: test with small batch first
- Source data format matches expectations from last migration — validation: S1 validation will catch format issues
- No schema changes in new CRM since field mapping was last updated — validation: compare with API documentation during S2
