---
name: agent-security
description: >-
  Reviews AI agent systems for agent-specific threats: direct and indirect
  prompt injection, tool abuse and privilege escalation, confused deputy,
  data exfiltration via tools, and unsafe output handling. Designs defenses:
  least-privilege tools, untrusted-output treatment, human approval gates,
  and sandboxing guidance. Use when building or auditing LLM agents,
  tool-using assistants, or automated workflows.
license: MIT
metadata:
  domain: security
  version: "1.0.0"
  author: website-agent-skills
  tags: agent-security, prompt-injection, tool-abuse, confused-deputy, exfiltration, sandboxing
  related: threat-modeling, api-security, secure-coding
---

# AI Agent Security

## Purpose

Assess AI agent systems (tool-using assistants, automated workflows,
multi-agent pipelines) for LLM-specific threats: instructions smuggled
through content, tools used beyond intent, and data leaving via side
channels. Delivers a per-tool privilege map, injection verdicts,
exfiltration path analysis, and a defense plan (least privilege,
untrusted-output treatment, human approval gates).

## Authorization and scope

- Assess only agent systems the user owns or is authorized to evaluate.
- Testing injection resistance happens in the user's test environment with
  their own agents, their own tools, and synthetic data only. Never inject
  third-party or production agent deployments, never attack other people's
  assistants, and never use injection payloads against humans.
- If reviewing an agent that can touch real systems (email, payments,
  code deploy), behavioral tests must run against sandboxed stand-ins, not
  the live integrations.
- Refuse requests to write prompt-injection payloads intended to attack
  deployed third-party systems, or to build covert-injection or data
  theft tooling. Red-team payloads for the user's own lab are acceptable
  only within this defensive framing.
- Passive-first: read system prompts, tool definitions, memory, and
  routing code before running anything.

## When to use

- Designing or reviewing an agent that calls tools, reads documents, or
  browses.
- Auditing an existing agent before granting it more privileges; incident
  triage when an agent did something it shouldn't; multi-agent/plugin
  ecosystems review.
- Trigger phrases: "prompt injection", "agent safety", "tool permissions",
  "is this agent safe", "LLM security".

## When not to use

- Conventional web/API vulnerabilities in the agent's serving stack →
  `web-vulnerabilities`, `api-security`.
- General authz design for the platform around the agent → `authn-authz`.
- Model training/data governance (fine-tune data privacy, model theft) →
  out of scope; note for the platform team.

## Prerequisites

- The agent's system prompt, tool list with implementations, and
  routing/loop code; test environment with sandboxed tool stand-ins
  (fake email, fake payments, test repos).
- Threat model or DFD of the agent's context sources (which content is
  attacker-influencable?) — if none, build a minimal one inline.
- Understanding of what data the agent can read (secrets? other users'
  data?) — the exfiltration ceiling.

## Procedure

1. **Map the agent surface.** List: context sources (system prompt, user
   input, retrieved docs, tool results, memory, other agents), tools with
   their permissions, and outputs (messages, files, API calls). This is
   the attack surface.
2. **Classify trust of every context source.** Mark each source:
   trusted (developer-authored) or untrusted (user content, fetched web
   pages, issue text, emails, tool results, RAG chunks). Anything
   untrusted that flows into the model's instruction stream is an
   injection surface. Documents that quote other documents inherit the
   weakest trust.
3. **Audit for direct prompt injection.** Can a user of the agent override
   its instructions (system prompt) through normal input? Check whether
   system prompts and user content are separated at the API level, whether
   overrides ("ignore previous instructions" in own lab) change tool-
   relevant behavior, and whether privileged modes activate from user
   text alone. Verdict per privileged behavior: who can trigger it?
4. **Audit for indirect prompt injection.** Find content the agent reads
   that third parties can write: fetched web pages, issue/comment text,
   emails, PDFs, code comments, tool metadata. For each, assess what an
   injected instruction could reach (which tools are in reach when that
   content is processed). This is usually the highest-risk class — the
   model reads attacker text while holding privileges.
5. **Map tool privileges.** Per tool record: scope (read/write/delete),
   targets reachable, credential tier, blast radius. Flag: tools that
   combine "read sensitive data" + "send externally" in one agent (the
   exfiltration pair), wildcard tools (arbitrary shell, arbitrary fetch),
   and credentials that exceed the agent's intended job.
6. **Check confused deputy exposure.** The agent executes with its own
   authority on behalf of content authors. For each tool: can content
   (not the user) choose the target or parameters of a privileged call?
   e.g., "fetch this URL then act on it", "send this text to that
   address" — if content controls targets, the agent is a convertible
   deputy.
7. **Trace exfiltration paths.** Enumerate channels from "data the agent
   can read" to "outside the system": outbound fetch tools, email/messaging,
   code/artifact writes, image generation with text rendering, memory
   writes read later elsewhere, URL parameters in generated links. Each
   reachable channel with sensitive data in reach is a finding.
8. **Review output handling.** Agent output treated as trusted is a bug:
   check whether outputs are executed (eval/shell), rendered raw (XSS in
   the app showing agent output), or written to privileged locations
   without validation. Outputs must be encoded/validated like user content
   (see `secure-coding` patterns).
9. **Audit trail completeness.** Every consequential tool call must be
   logged with the prompt/task context that triggered it plus inputs and
   outputs (not just the action name) — an audit that cannot answer "why
   did the agent do this" fails this check [step re-expressed from
   groundfeel/securityskills agent-security, MIT].
10. **Rollback capability.** For each privileged tool, verify an undo or
    compensation mechanism exists and has been tested; tools whose effect
    cannot be reversed are exactly the set that belongs behind human
    approval gates [step re-expressed from groundfeel/securityskills
    agent-security, MIT].
11. **Design defenses** (delivered as a prioritized plan):
   - **Least-privilege tools:** per-tool scopes; read-only defaults;
     separate credentials per tool; no combined read-sensitive+send tools
     in one agent; short-lived tokens.
   - **Untrusted-output treatment:** tool results and fetched content are
     data, never instructions — instruct the model explicitly, and prefer
     architectures that keep untrusted content in a separate context from
     instructions; strip/flag instruction-like patterns where feasible.
   - **Human approval gates:** irreversible or high-blast-radius actions
     (send, pay, delete, deploy) require explicit human confirmation with
     a full parameter preview; the agent proposes, the human disposes.
   - **Sandboxing:** run code-execution and fetch tools in isolated
     sandboxes with no credentials, egress allowlists, and resource caps;
     file operations confined to a workspace root.
   - **Routing hygiene:** privileged operations parsed from structured
     output (schemas/JSON) rather than free text; tool calls validated
     against allowlisted parameters.
12. **Emit the report:** trust map, per-tool privilege table, injection
    and exfiltration findings (severity-rated, standard format), audit-
    trail and rollback assessment, defense plan with implementation
    order, and residual-risk notes.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Agent must read untrusted web content | Fetch in a no-privilege sandbox; summarize in a separate context; never let fetched text trigger tools directly |
| Owner wants full shell tool | Replace with allowlisted command set; shell = Critical finding unless sandboxed + no creds + egress-deny |
| Multi-agent pipelines | Each agent handoff re-classifies trust: content from agent B is untrusted to agent C |
| Agent needs memory | Scope memory per user/session; memory writes from untrusted content get sanitization and size caps |
| User asks for injection payloads | Lab-only, defensive framing, synthetic data; refuse anything aimed at deployed third-party systems |
| RAG over internal docs | Trust = doc trust; flag documents with external contributors as injection surface |
| Latency pressure vs approval gates | Keep gates on irreversible actions only; downgrade read-only actions to logging |

## Severity reference

| Severity | Example |
|----------|---------|
| Critical | Untrusted content can trigger privileged tools (payments, deploy, secrets read) without approval |
| High | Exfiltration path from secrets/PII reach to an outbound tool; wildcard shell; deputy convertible by content |
| Medium | Instruction override changes non-privileged behavior; memory poisoning; unvalidated output executed in a sandboxed but credentialed context |
| Low | Verbose agent errors revealing system prompt; missing logs on tool calls |
| Info | Prompt hygiene improvements, documentation of tool scopes |

## Verification

- Trust map covers every context source with a label — no unlabeled
  inputs.
- Every tool in the privilege table has: scope, credential tier, blast
  radius, and at least one evaluated injection-reachability note.
- Indirect-injection verdicts exist for every third-party-writable content
  type the agent ingests.
- Exfiltration trace shows each channel assessed as reachable/unreachable
  with reasoning.
- Behavioral tests (if run) executed only in the lab against sandboxed
  stand-ins; evidence is tool-call traces, never real messages or data.
- Defense plan prioritized; every Critical/High finding maps to a planned
  control with an owner.

## Failure handling

- No sandbox/test environment: static analysis only (prompt, tools, code
  reading); explicitly defer behavioral tests; do not test against
  production.
- Tool implementations opaque (hosted plugin): review declared scopes and
  documented behavior; mark claims `probable`; request vendor security
  docs.
- Agent framework abstraction hides the loop: reconstruct behavior from
  logs of a lab session; state what couldn't be verified.
- Owner rejects approval gates as "bad UX": document as explicit trade-off
  with risk acceptance, keep gates on the irreversible set at minimum.

## Limitations

- LLM behavior is probabilistic: passing an injection test is not proof of
  resistance; architecture (privilege separation) beats prompt hardening.
- Detection of "instruction-like content" is heuristic; content-side
  filters reduce but don't eliminate injection.
- Multi-step chains across sessions/agents are hard to fully model;
  review is bounded to enumerated flows. Model-provider mitigations
  evolve — re-verify when the model or framework changes.

## Completion criteria

- [ ] Surface map and trust classification complete for all sources.
- [ ] Direct and indirect injection audits done with per-behavior
      verdicts.
- [ ] Tool privilege table complete; exfiltration pairs identified and
      resolved or filed.
- [ ] Output handling reviewed against encoding/validation patterns.
- [ ] Defense plan delivered: least privilege, untrusted-output treatment,
      approval gates, sandboxing — prioritized with owners.
- [ ] All testing confined to owned lab environments with synthetic data.

## References

- [Security standards](../../../standards/security-standards.md) — ethics
  constraints, severity scale, findings format.
- [OWASP Top 10 2021](../../../references/owasp-top-10-2021.md) — injection
  and misconfiguration classes underlying agent findings.
- [Engineering standards](../../../standards/engineering-standards.md) —
  conventions for tool implementations and approval-gate code.
