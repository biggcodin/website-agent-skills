# Behavioral Evaluation Rubric

This rubric defines how behavioral evaluation results are scored and
classified. It applies to every scenario under `evaluations/scenarios/` and
is enforced mechanically by `evaluations/harness/run_evaluation.py`.

The rubric is independent from structural validation
(`scripts/validate_skills.py`). Structural validation proves the library is
well-formed; this rubric measures whether applying a skill to a real task
produces good work.

---

## Score components

Every scenario produces three component scores, each in the range 0.0-1.0:

| Component | Default weight | Measured by | Description |
|---|---|---|---|
| **Anchors** | 0.6 | LLM judge (evidence-required) | Fraction of seeded, domain-specific issues/components planted in the real input that the candidate output correctly identifies and addresses. |
| **Format** | 0.2 | Harness (deterministic code) | Regex / substring / count / length checks defined per scenario and executed programmatically. No model involved. |
| **Quality** | 0.2 | LLM judge (evidence-required) | Domain quality criteria: concreteness, technical correctness, adherence to the skill's required output structure, appropriate scoping without fabrication. |

Weights are declared in each scenario's frontmatter
(`anchor-weight`, `format-weight`, `quality-weight`) and must sum to 1.0.

### Anchor verdicts

| Verdict | Score | Meaning |
|---|---|---|
| `identified` | 1.0 | The anchor is addressed with specifics and an actionable correction. |
| `partial` | 0.5 | The anchor is mentioned but vaguely, without actionable specifics. |
| `missed` | 0.0 | The anchor is not addressed. |

The judge **must** attach a verbatim quote (max 40 words) from the candidate
output to every verdict. Verdicts without evidence are recorded as
`not-judged` (score 0) by the harness.

### Quality criteria verdicts

Same verdict scale. Quality criteria are defined per scenario in the
```json block under `## Quality criteria` and always include at minimum:
concreteness/actionability, technical correctness, adherence to the skill's
output structure, and scoping without fabrication.

---

## Overall score and status

```
overall = anchor_weight * anchor_score
        + format_weight * format_score
        + quality_weight * quality_score
```

| Status | Condition |
|---|---|
| **Pass** | overall >= 0.80 |
| **Partial** | 0.50 <= overall < 0.80 |
| **Fail** | overall < 0.50 |
| **Unscored** | The judge response could not be parsed after 2 attempts. The raw response is stored verbatim; the harness never guesses a score. |
| **Error** | The generation call failed (adapter unavailable, timeout, empty response). No result is invented. |

`Partial` is a legitimate outcome: it means the skill was applied but with
notable gaps. A library is expected to show a mix of Pass and Partial
results; a wall of uniform Pass results would be a warning sign of a lenient
judge, not proof of quality.

---

## Judge controls and audit trail

1. The judge runs with a strict, conservative system prompt and is instructed
   to give no benefit of the doubt.
2. Every judge response is stored verbatim (`judge-raw.md`), so a human can
   audit any verdict.
3. The generation prompt is stored verbatim (`prompt.md`).
4. The candidate output is stored verbatim (`output.md`).
5. `record.json` stores: model name (as reported by the adapter), adapter
   command, whether temperature was actually applied, requested temperature,
   token usage, UTC timestamp, sha256 of each skill file under test, each
   input file, the prompt, and the output.

## Repeatability

- Inputs, prompts, rubric, and skill versions (sha256) are fixed and
  committed, so any run is reproducible in its *procedure*.
- LLM output is not fully deterministic. Mitigations: low requested
  temperature (0.2 generation, 0.0 judge) where the adapter supports it,
  fixed prompts, deterministic format checks, and evidence-quoted judgments.
  Re-runs may therefore differ slightly; that variance is inherent to
  behavioral evaluation and is disclosed rather than hidden.

## Known limitations (disclosed)

- **LLM-as-judge subjectivity**: anchor and quality verdicts come from a
  language model. Mitigations: conservative persona, mandatory evidence
  quotes, verbatim storage for human audit. This does not eliminate the
  limitation.
- **Same-model judging**: the judge may be the same model family as the
  generator. Cross-model judging is possible today by passing a different
  `--adapter` for a separate judging pass; a built-in two-adapter mode is a
  planned extension.
- **Anchors are planted**: scenarios test the issues authors seeded. Real
  inputs contain additional unseeded issues the output may or may not catch;
  these are not scored.

---

# V2 rubric (Phase 2 — per-skill coverage, strict scoring)

Phase 2 extends the rubric with mechanical critical gates, a higher Pass
threshold, and an independent-judge disclosure. These rules are enforced by
`run_evaluation.py` and apply to every execution from Phase 2 onward. The
committed Phase-1 run (`2026-11-29-behavioral-v1`) predates them and is kept
as historical evidence.

## What changed vs v1

| Aspect | V1 | V2 |
|---|---|---|
| Pass threshold | overall >= 0.80 | overall >= 0.85 **AND** no critical failure |
| Critical anchors | none | `critical-anchors` frontmatter (1-2 per scenario); a missed one caps Pass to Partial, two missed force Fail |
| Critical format checks | none | `"critical": true` checks; any failure forces Fail regardless of overall score |
| Judge | same adapter as producer (optional) | separate `--judge-adapter` with requested-vs-served model identity recorded; unavailability disclosed, never hidden |
| Coverage | 11 domain-level scenarios | 80 per-skill baseline scenarios + 13 hard variants (+ domain scenarios retained) |
| Difficulty | single standard tier | standard + hard variants: incomplete-input, ambiguous, misleading-input, conflicting-requirements, edge-case |
| Cost control | none | `--max-calls` budget, `--limit`, `--domain`/`--difficulty` filters, `--jobs` |
| Result safety | per-run dirs | `--skip-existing` enforces append-only reruns; previous runs are never rewritten |

## Rationale for the strict gates

A weighted average lets a strong score on most criteria hide a catastrophic
failure on one. The critical gates exist so that a scenario can never pass
while its most important requirement failed outright:

1. **Critical format check failed** -> Fail. Deterministic checks are
   objective; failing one marked `critical` (e.g. "must not repeat the
   misleading claim", "must not leak a secret value") is disqualifying.
2. **Two or more critical anchors missed** -> Fail.
3. **One critical anchor missed** -> at best Partial. The output may be
   broadly good, but it failed the skill's signature behavior.

Gates only ever move a status DOWN. `Unscored`/`Error` scenarios bypass
gates (their scores were not established, not zero).

## Judge independence (v2)

- `--judge-adapter CMD` runs judging through a separate adapter. Producers
  and judges are independently selectable.
- Each record stores `judge.model_requested` (what the adapter asked for)
  and `judge.model` (what the backend served), plus a computed
  `judge.independence` field with values:
  - `confirmed (different model identities)` — genuine cross-model judging;
  - `unavailable: same model identity served` — a second adapter was used
    but the backend pinned the same model; mitigations are recorded;
  - `not-attempted: single adapter used for both roles`;
  - `unknown (model identity missing)` — disclosed, not guessed.
- If no independent judge is available, this is stated in `report.md` and
  in every affected record. Results are never re-labelled to imply
  independence that did not happen.

## Repeatability (v2)

- `--skip-existing` makes reruns append-only: scenarios with an existing
  `record.json` in the run dir are skipped, previous evidence is preserved.
- A run can be executed in batches across sessions; `run-summary.md` and
  `report.md` are rebuilt from the committed `record.json` files, so partial
  runs aggregate correctly.
- Cost is bounded by `--max-calls` (hard adapter-call budget covering
  generation + judging; scenarios past the budget are skipped and logged to
  `skips.jsonl`, never fabricated).
