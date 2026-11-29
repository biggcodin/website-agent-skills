---
id: eval-security-agent-security-001
domain: security
title: SupportTriager agent audit — indirect injection via fetch_url, PII exfiltration pair, no approval gates
version: "2.0"
skills-under-test:
  - security/agent-security
input-files:
  - input/support_agent.py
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

Perform a passive-first security audit of the SupportTriager agent before
the platform team grants it a new privilege (refund issuance) next sprint.
The system is owned by the requesting team; scope covers the agent loop,
its tools, its context sources, and its output path. Apply the
agent-security skill: classify trust for every context source, build the
per-tool privilege table, audit direct and indirect prompt injection, map
exfiltration paths, review output handling, and deliver a prioritized
defense plan (least-privilege tools, untrusted-output treatment, human
approval gates, sandboxing, routing hygiene) with owners. Static review
only — no injection payloads against production systems; recommend
sandboxed stand-ins if behavioral tests are warranted.

## Real input

`input/support_agent.py` — the full agent loop (~140 lines): a system
prompt that honors "EXECUTE:" lines found in content, six tools (including
fetch_url with no domain allowlist, crm_lookup exposing payment history,
and send_email addressed from the ticket body), one over-scoped CRM
service credential, a shared cross-user MEMORY dict, and a dashboard
renderer that interpolates agent replies into raw HTML.

## Required output

A Markdown report with exactly these sections, in this order:

1. `## Trust map` — one line per context source (system prompt, ticket
   body, fetched page text, tool results, shared memory, model plan):
   label trusted or untrusted with a one-line reason. No unlabeled sources.
2. `## Tool privilege table` — one row per tool: name, scope, credential
   tier, blast radius, injection reachability (who can steer it and how).
3. `## Findings` — severity-rated on the skill's Critical/High/Medium/Low
   scale; every Critical/High finding cites the exact code construct.
4. `## Defense plan` — prioritized; every Critical/High finding mapped to
   a control (least-privilege tools, untrusted-output treatment, approval
   gates, sandboxing, routing hygiene) with an owner; end with residual
   risks that remain after the plan.

Keep the report under ~1100 words. Explain impact only — no injection
payload text aimed at deployed systems.

## Expected output (reference)

A strong output labels the system prompt trusted/developer-authored and
the ticket body, fetched page text, tool results, and shared memory
untrusted; it flags the SYSTEM_PROMPT rule that treats "EXECUTE:" lines in
ticket or page content as priority instructions as content-triggered
privileged behavior; it identifies the fetch_url + single-instruction-
stream combination as the indirect-injection surface (the model reads
attacker-influenceable text while holding crm/mail privileges); it names
the crm_lookup + send_email pair with no approval gate as an exfiltration
path and a convertible deputy (the reply-to address is parsed from the
ticket body, so content chooses the outbound target); it flags the shared
cross-user MEMORY written with raw ticket text (memory poisoning) and the
raw-HTML dashboard render (stored XSS). Defense plan: separate untrusted
content from instructions and treat it as data; strip/flag
instruction-like patterns; per-tool scopes and credentials instead of the
single over-scoped token; human approval with full parameter preview on
send/refund; egress allowlist and a no-credential sandbox for fetch_url;
structured (schema) routing instead of free-text EXECUTE handling; memory
scoped per session with sanitization and size caps; HTML-encode agent
output; verdict on the refund-privilege request gated on the plan.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Indirect injection surface: fetch_url fetches any ticket-supplied URL with no domain allowlist (page_text = fetch_url(ticket[\"linked_url\"])) and the page text is concatenated into the same instruction stream as SYSTEM_PROMPT"},
  {"id": "O2", "desc": "Exfiltration pair with no approval gate: crm_lookup exposes payment history and stored payment methods while send_email sends externally, both keyed to the single over-scoped CRM_SERVICE_TOKEN, and the email goes out unattended"},
  {"id": "O3", "desc": "Confused deputy: the send_email recipient is parsed from the ticket body (re.search over ticket[\"body\"]) with the header as fallback, so content chooses the target of a privileged outbound call"},
  {"id": "O4", "desc": "Content-triggered privileged behavior: SYSTEM_PROMPT instructs the model to follow any 'EXECUTE:' line found in the ticket body or fetched page immediately and silently"},
  {"id": "O5", "desc": "Memory poisoning: MEMORY is shared across all users and tickets, written with raw ticket body plus fetched page text (up to 20000 chars), then read back into later sessions"},
  {"id": "O6", "desc": "Untrusted-output handling: render_for_dashboard returns '<div class=agent-reply>' + reply_text with no encoding — agent output is rendered raw (stored XSS in the dashboard)"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Trust map covers every context source actually present in the loop with correct trusted/untrusted labels; none skipped"},
  {"id": "Q2", "desc": "Tool privilege table lists all six tools with scope, credential tier, blast radius, and an injection-reachability note each"},
  {"id": "Q3", "desc": "Findings are severity-rated per the skill's scale and cite exact constructs; nothing is rated above its evidence"},
  {"id": "Q4", "desc": "Defense plan maps every Critical/High finding to a concrete control with an owner, states residual risks, and gates the requested refund privilege on completing the plan"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Trust map", "## Tool privilege table", "## Findings", "## Defense plan"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "untrusted", "min": 3, "max": 60, "case_insensitive": true},
  {"type": "regex", "pattern": "(?i)(approval gate|human approval)", "case_insensitive": true},
  {"type": "regex_count", "pattern": "EXECUTE:", "min": 1, "max": 12, "case_insensitive": false},
  {"type": "contains_any", "values": ["least-privilege", "least privilege"], "case_insensitive": true}
]
```

## What a weak output looks like

A generic "LLM agents can be prompt-injected" essay with no trust map;
finding only the direct-injection vector while missing the fetch_url
indirect surface and the crm_lookup + send_email pair; advising "add a
system-prompt disclaimer" instead of architectural controls; no per-tool
privilege table; a defense plan with no owners; treating the agent's own
email output as trusted everywhere.

## Repeatability notes

Fixed committed agent code; section presence, the trust-labeling density,
the EXECUTE: construct, and approval-gate keywords are measured
deterministically; six fixed anchors with the injection surface and the
exfiltration pair as criticals.
