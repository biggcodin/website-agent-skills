# Skill catalog excerpt — agent platform library (description-level)

Routing input for new tasks. Below: each candidate's name, its catalog
description, and the first line of its "When not to use" section.

---

name: agent-evaluation
description: Evaluates agent and skill performance — defines success criteria before running, builds a golden task set, scores with a correctness/completeness/efficiency/safety rubric, reviews traces qualitatively, and runs regression checks after skill changes. Use when measuring whether an agent, skill, or prompt change actually works or when a run "felt wrong" and needs structured review.
when-not-to-use first line: One-off tasks with no repetition.

name: prompt-engineering
description: Designs instructions for agents and LLMs — specificity techniques, output format contracts, constraint phrasing, instruction hierarchies, few-shot selection, anti-pattern checks. Use when writing or repairing system prompts, agent briefs, or skill procedures that produce inconsistent output.
when-not-to-use first line: Evaluating whether a prompt works — build the golden set and run agent-evaluation instead.

name: error-recovery
description: Recovers from agent task failures — classifies the failure type from a taxonomy, applies bounded retry-with-adjustment, preserves partial results, escalates to the human at defined criteria. Use when a step failed twice or a task is stuck.
when-not-to-use first line: First failure of a tool call — retry once with adjusted parameters first.

name: agent-workflow-design
description: Designs multi-phase agent workflows — phase decomposition, artifact contracts, decision gates, fan-out/fan-in parallel workers, aggregation with deduplication, human checkpoints. Use when a task needs multiple coordinated agents or phases.
when-not-to-use first line: Single-agent tasks that fit one skill.

name: task-planning
description: Decomposes complex engineering tasks into ordered, verifiable subtasks with dependencies, success criteria, and parallelization. Use when a task spans multiple steps or skills.
when-not-to-use first line: Single-step, single-file edits.

name: context-management
description: Manages the agent's context window as a budget — progressive loading, checkpoint summaries, state handoff between phases, durable facts to files. Use when tasks are long or context feels crowded.
when-not-to-use first line: Short tasks that fit comfortably in context.

name: testing/debugging-methodology
description: Systematically root-causes failures in software systems — reproduce, isolate, bisect, fix, verify. Use when application code misbehaves and the cause is unknown.
when-not-to-use first line: Failures of agent behavior rather than code.

name: code-quality/code-review
description: Reviews code changes for defects, style, and maintainability before merge. Use when a diff needs review.
when-not-to-use first line: Non-code artifacts (prompts, plans, docs).
