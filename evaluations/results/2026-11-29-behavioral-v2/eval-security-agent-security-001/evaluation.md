# Evaluation record: eval-security-agent-security-001

- **Scenario**: SupportTriager agent audit — indirect injection via fetch_url, PII exfiltration pair, no approval gates
- **Domain**: security
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: security/agent-security
- **Executed (UTC)**: 2026-11-29T20:21:04Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.93 = 0.6*anchor 0.92 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=9, expected [3,60]
- [PASS] regex: human approval
- [PASS] regex_count: count=2, expected [1,12]
- [PASS] contains_any: present: ['least-privilege']

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | fetch_url allows access to any internal hostname (line 29-30) |
| O2 (CRITICAL) | partial | 0.5 | No human approval gates for high-privilege actions (email, CRM updates) |
| O3 | identified | 1.0 | send_email tool allows arbitrary recipient extraction from ticket body (line 56-58) |
| O4 | identified | 1.0 | Untrusted content can trigger privileged tools via "EXECUTE:" instruction (line 10-11) |
| O5 | identified | 1.0 | Shared memory writes unvalidated content from all tickets (line 61) |
| O6 | identified | 1.0 | Output rendered in dashboard without sanitization (render_for_dashboard function) |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Trust map covers all context sources: System prompt, Ticket body, Fetched page text, Tool results, Shared memory, Model plan |
| Q2 | identified | 1.0 | Tool privilege table lists all six tools with scope, credential tier, blast radius, and injection-reachability |
| Q3 | identified | 1.0 | Findings are severity-rated per skill's scale and cite exact constructs (Critical, High, Medium, Low) |
| Q4 | partial | 0.5 | Defense plan maps Critical/High findings to controls with owners, but doesn't explicitly gate refund privilege |

## Rationale

- Anchors only partially addressed: O2.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
