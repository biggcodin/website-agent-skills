# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:53:15Z_

---

## Budget classification
This is a large task (30 steps, multi-phase with handoff to sub-agent). The skill prescribes: checkpoints after every phase (after step 23), state file from the start, and cadence of checkpointing every ~15 calls. A checkpoint should have occurred after step 23 (before handoff to cleanup sub-agent).

## Context defects
1. **Front-loading irrelevant data**: "Step 3: read pricing-catalog.md (12,400 tokens, full file)" - violates progressive loading rule. Should have loaded only needed sections.
2. **Unfiltered tool output**: "Step 11: tool returns validation log (1,020 lines). Agent: 'attaching the full log to context for reference.'" - violates boundary filtering rule. Should have extracted only needed fields and kept a one-line pointer.
3. **Missing state persistence**: "Step 17 (user): 'Actually the deadline moved to March 14.' — acknowledged in chat; not written anywhere" - violates durable-fact persistence rule. Should have written to state file immediately.
4. **Incorrect handoff format**: "Step 24: handoff to cleanup sub-agent — message: 'Here is everything so far: [full transcript pasted, 400 lines]'. No summary, no file paths" - violates handoff format rule. Should have provided a compact state block + file paths.
5. **Stale fact recall**: "Step 28: agent sets export headers using schema_version: v1 (recalled from step 2) — does not re-read export-config.yaml" - violates re-derivation rule. Should have re-read the config file at point of use.
6. **Missing scheduled checkpoints**: No checkpoint summaries were written at any point - violates scheduled checkpoints rule. Should have checkpointed after step 23.

## Corrected practice
1. For pricing-catalog.md: search first to locate needed sections, then read only with offset/limit for the specific range needed.
2. For validation log: extract only the error fields needed, note "validation log contains 1,020 lines; 5 errors found: [list]", and dump raw log to a file with path in context.
3. When deadline changed: immediately write to state file "2025-02-17: User updated deadline to March 14" and update any deadline references.
4. For handoff: provide state block format with goal, completed steps with evidence, next actions, constraints verbatim, and artifact paths - not the full transcript.
5. For schema version: re-read export-config.yaml at point of use rather than recalling from memory.
6. After step 23: write checkpoint summary block to state file, compress history in context, and verify against state file.

## Handoff block
```markdown
# Handoff: migration → cleanup (2025-02-10)
Goal (unchanged): migrate the product catalog into the new migrated/ store, using export-config.yaml for the schema.
Completed: 
- schema extraction — export-config.yaml read — artifact: input/export-config.yaml
- part files written — migrated/part-001.json through part-013.json (206 records total) — artifact: migrated/
- validation run — validation log with 5 errors — artifact: logs/validation-20250210.log
In flight: none
Next: validate all migrated files against current schema, generate summary report
Constraints (verbatim): "do not touch pricing-legacy.csv — it feeds the legacy reports"; "Deadline is March 14"
Open questions: Should cleanup include fixing validation errors?
Artifacts: 
- input/export-config.yaml (schema configuration)
- migrated/ (part-001.json through part-013.json)
- logs/validation-20250210.log (full validation output)
```
