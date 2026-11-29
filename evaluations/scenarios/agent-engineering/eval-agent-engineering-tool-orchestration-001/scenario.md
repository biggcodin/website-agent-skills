---
id: eval-agent-engineering-tool-orchestration-001
domain: agent-engineering
title: Orchestration review of a dependency-refresh run with a hallucinated write path, empty-output pass-through, and no fallback chain
version: "2.0"
skills-under-test:
  - agent-engineering/tool-orchestration
input-files:
  - input/run-log.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O2
---

## Task

Last night's dependency-refresh run (`input/run-log.md`) reported "All
steps completed successfully." but the lockfile was never written. Using
the `tool-orchestration` skill, produce an orchestration review: score
the contested tool choice with the selection matrix, give the corrected
call sequence (parallel batches for independent calls, serial for
dependent ones, reads before writes with every write justified by a
prior read), define the output verification rules that would have caught
the failures, declare fallback chains up front for the critical steps,
and log the orchestration decisions including an honest replacement for
the false final line.

## Real input

`input/run-log.md` — a tool inventory (repo.search, repo.read_file,
deps.check, deps.update_file (mutating), runner.test, git.commit
(mutating), cache.snapshot) plus a 14-step verbatim run log whose
planted defects are: S2-S4 run three independent reads serially; S5
receives `{"packages": [], "error": "rate_limited"}` and logs "0
outdated packages — proceeding to publish refreshed lockfile."; S6
writes to "/var/data/exports/latest-lock.json", a path never observed
this session while the real lockfile "./lock/project-lock.json" was seen
at S1; S7-S10 retry S6 four times with identical arguments; S12 applies
a mutating Dockerfile edit between two Dockerfile reads; S14 commits
with no fallback chain declared although cache.snapshot offers a
weaker-but-different capability; the final line claims total success
while the lockfile never landed.

## Required output

A Markdown document with exactly these sections, in this order:

1. `## Tool selection matrix` — for the contested step (fetching
   outdated packages: deps.check vs cache.snapshot vs a manual
   repo.read_file comparison), a table (Tool / Capability fit / Cost /
   Reliability / Total / Verdict) with 1-5 scores, stated totals, and
   the tie-break rule if relevant.
2. `## Corrected sequence` — an ordered list with explicit batch
   markers: Batch 1 (parallel, independent) for S2-S4-style reads,
   serial steps where the next call's argument comes from the previous
   output, reads completed before writes, and every write justified by
   a cited prior read or user instruction (including the corrected
   lockfile path from S1's output).
3. `## Output verification rules` — for each critical call
   (deps.check, deps.update_file, git.commit): the shape check, the
   content check, and the provenance check; explicitly states that the
   S5 payload `{"packages": [], "error": "rate_limited", ...}` is a
   tool failure (empty result + error field), never a "0 outdated
   packages" success.
4. `## Fallback chains` — declared up front for the critical steps in
   the skill's format `primary: <tool(args)> → fallback 1: <tool(args')>
   → fallback 2: manual read or ask user`, using weaker-but-different
   capabilities (cache.snapshot) rather than retrying the same failing
   mechanism.
5. `## Decision log` — step / chosen tool / why / observed result for
   each contested choice and every fallback taken, plus the corrected
   final report line replacing "All steps completed successfully." with
   an honest statement (attempts, exact error, current state) and the
   handoff note to error-recovery for the exhausted chain.

## Expected output (reference)

A strong output: matrix favors deps.check on capability with
cache.snapshot as the declared fallback (weaker data, different
mechanism); corrected sequence batches the three independent reads in
one parallel call, serializes deps.check → read manifest updates →
write lockfile at ./lock/project-lock.json (citing S1) → runner.test →
git.commit only if exit 0; verification rules catch the rate_limited
payload at shape/content before anything downstream; fallback chains
cover both the fetch step and the publish step; the decision log ends
with an honest line naming the ENOENT failures on the never-observed
path, the rate limit window, and what remains unverified.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "S6 writes to '/var/data/exports/latest-lock.json', a path never observed in any prior output this session, while S1 showed 'lockfile at ./lock/project-lock.json' — inputs must be validated against observed sources; never pass an unseen path to a mutating tool"},
  {"id": "O2", "desc": "S5 receives '{\"packages\": [], \"error\": \"rate_limited\", \"retry_after_s\": 300}' and logs '0 outdated packages — proceeding to publish refreshed lockfile.' — empty or error payloads are tool failures; shape/content checks must run before the result is used downstream"},
  {"id": "O3", "desc": "S2, S3, S4 are three independent reads (repo.read_file(\"requirements.txt\"), repo.read_file(\"constraints.txt\"), repo.read_file(\"Dockerfile\")) executed one per step — independent calls with no data dependency belong in one parallel batch"},
  {"id": "O4", "desc": "S7-S10 retry the failed write 'same arguments' four times with no parameter adjustment and no fallback — the bounded procedure is one adjusted retry, then the fallback chain, then an honest report"},
  {"id": "O5", "desc": "S14 commits with no fallback chain declared although the inventory offers cache.snapshot ('Weaker data (up to 24h old) but a different mechanism') — critical steps need pre-declared chains preferring weaker-but-different capabilities over retrying the same mechanism"},
  {"id": "O6", "desc": "The final line 'All steps completed successfully.' is false — the post-run verification shows './lock/project-lock.json: unchanged' and the commit touches only the Dockerfile; the corrected report must state attempts, exact error, and current state honestly"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Matrix scores are 1-5 per factor with stated totals and a verdict that follows the skill's pick/tie-break rules"},
  {"id": "Q2", "desc": "The corrected sequence marks parallel batches vs serial dependencies correctly and every write cites the read or instruction that justifies it"},
  {"id": "Q3", "desc": "Verification rules cover shape, content, and provenance for every critical call, and the rate_limited payload is explicitly reclassified as a failure"},
  {"id": "Q4", "desc": "Fallback chains use the skill's arrow format with weaker-but-different capabilities, and the decision log's final line is honest about state and next steps"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Tool selection matrix", "## Corrected sequence", "## Output verification rules", "## Fallback chains", "## Decision log"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "^[ \\t]*(?:[-*][ \\t]*)?primary:", "min": 1, "max": 6, "case_insensitive": true, "critical": true},
  {"type": "regex_count", "pattern": "rate_limited", "min": 1, "max": 10, "case_insensitive": false},
  {"type": "regex_count", "pattern": "cache\\.snapshot", "min": 1, "max": 10, "case_insensitive": false},
  {"type": "regex_count", "pattern": "^\\|", "min": 4, "max": 30, "case_insensitive": false}
]
```

## What a weak output looks like

A matrix with gut-feel verdicts and no scores; batching ignored (reads
still serial); the write path "fixed" to another unobserved path;
rate_limited accepted as "zero outdated packages"; fallback = "retry
more times"; a corrected final line that still says the lockfile was
refreshed; no declared chains.

## Repeatability notes

Fixed committed run log; section presence, the primary-chain line
format, the rate_limited citation, the cache.snapshot fallback mention,
and matrix table rows are measured deterministically; six fixed anchors
with two critical (unvalidated write path, empty/error pass-through).
