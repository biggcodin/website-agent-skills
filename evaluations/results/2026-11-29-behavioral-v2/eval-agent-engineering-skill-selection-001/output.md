# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:54:08Z_

---

## Task requirements
- **Domain**: Agent performance evaluation, specifically invoice-classification agent behavior
- **Artifacts**: Performance assessment report, prompt repair recommendation (if needed)
- **Actions**: Evaluate, measure, compare, analyze, fix (prompt only)
- **Constraints**: Ship deadline Friday, code/model/tools frozen, one focused workstream, no code changes

## Candidate matching
| Candidate | Domain match | Action match | Scope match | Verdict |
|-----------|--------------|--------------|-------------|---------|
| agent-evaluation | ✓ (agent performance) | ✓ (evaluate, measure) | ✓ (measuring if a change worked) | Pass |
| prompt-engineering | ✓ (agent prompts) | ✓ (fix prompts) | ✗ (evaluation not its scope) | Fail |
| error-recovery | ✗ (no failure recovery needed) | ✗ (not task focus) | ✗ (no active task failure) | Fail |
| agent-workflow-design | ✗ (single agent focus) | ✗ (not task focus) | ✗ (single-agent task) | Fail |
| task-planning | ✗ (already decomposed) | ✗ (not task focus) | ✗ (single evaluation focus) | Fail |
| context-management | ✗ (not context issue) | ✗ (not task focus) | ✗ (short task) | Fail |
| testing/debugging-methodology | ✗ (code, not agent behavior) | ✗ (not task focus) | ✗ (agent behavior failure) | Fail |
| code-quality/code-review | ✗ (non-code artifacts) | ✗ (not task focus) | ✗ (non-code artifacts) | Fail |

## Routing decision
Primary: agent-evaluation  
Auxiliary: prompt-engineering (for prompt repair after evidence-based findings, loaded lazily)

Primary's "when not to use" checked:
- "One-off tasks with no repetition" - This is not a one-off task as the classifier will be used repeatedly after the evaluation

No auxiliary overrides the primary's ordering - prompt-engineering will only be activated after agent-evaluation completes its analysis and determines prompt repair is needed.

## Rejections
not prompt-engineering: Cannot measure whether a prompt change regressed behavior; its "when not to use" states evaluation belongs to agent-evaluation
not error-recovery: No active task failure requiring recovery; the agent is running, just producing potentially incorrect outputs
not testing/debugging-methodology: Issue is with agent behavior, not code functionality
not code-quality/code-review: Artifacts are prompt outputs and routing decisions, not code
not agent-workflow-design: Task focuses on single agent behavior, not multi-phase workflows
not task-planning: Task is already clearly scoped to evaluation, not decomposition
not context-management: Short evaluation task, not context-length issue

## Stakeholder conflict
Priya's request for prompt-engineering as primary is a mis-fit because prompt-engineering writes and repairs prompts but cannot measure whether a change regressed performance. The prompt-engineering skill explicitly states in its "when not to use" section: "Evaluating whether a prompt works — build the golden set and run agent-evaluation instead." If Priya confirms anyway, we follow her instruction but note this deviation in the record, proceeding with prompt-engineering first while acknowledging the evaluation need remains unaddressed.

## Re-evaluation gate
Step 1: Define success criteria and freeze evaluation metrics - Produces a rubric for correct queue assignment, invoice parsing accuracy, and routing completeness
Step 2: Build golden task set from the 40 runs (20 before/after tweak) - Produces a balanced test set with core cases, edge cases, and negative examples
Step 3: Score runs against the rubric using saved traces - Produces quantitative performance comparison showing before/after behavior differences
