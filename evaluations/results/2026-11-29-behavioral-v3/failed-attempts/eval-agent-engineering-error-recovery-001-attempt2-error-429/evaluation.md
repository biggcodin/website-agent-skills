# Evaluation record: eval-agent-engineering-error-recovery-001

- **Scenario**: Failure report for an export run that retried blindly, deleted a verified artifact, and declared total success
- **Domain**: agent-engineering
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: agent-engineering/error-recovery
- **Executed (UTC)**: 2026-11-29T21:46:04Z
- **Model**: None (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: None; requested: 0.2)
- **Status**: **Error** (overall 0.00 = 0.6*anchor 0.00 + 0.2*format 0.00 + 0.2*quality 0.00)

## Deterministic format checks (runner-executed, no model)


## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|

## Rationale

- Generation call failed: adapter failed after 5 attempts: adapter exit 1: eChat (/home/z/.bun/install/global/node_modules/z-ai-web-dev-sdk/dist/cli.js:495:52)\n      at async main (/home/z/.bun/install/global/node_modules/z-ai-web-dev-sdk/dist/cli.js:1065:23)\n\n\u274c Error: API request failed with status 429: {\"error\":\"Too many requests, please try again later\"}\n"}

## Judge

- **Adapter**: `n/a`
- **Model served**: unknown
- **Independence**: n/a
