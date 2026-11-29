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
