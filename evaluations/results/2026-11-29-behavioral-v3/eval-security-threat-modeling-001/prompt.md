# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: security/threat-modeling
```markdown
---
name: threat-modeling
description: >-
  Runs structured STRIDE threat modeling on a system design, feature spec, or
  codebase: builds data flow diagrams, identifies trust boundaries, produces a
  prioritized threat register with mitigations. Use when designing new
  features, reviewing architecture, or answering "what could go wrong here".
license: MIT
metadata:
  domain: security
  version: "1.0.0"
  author: website-agent-skills
  tags: threat-modeling, stride, dfd, trust-boundaries, risk-scoring, mitigations
  related: secure-coding, security-architecture-review, web-vulnerabilities
---

# Threat Modeling (STRIDE)

## Purpose

Produce a living threat register for a system or feature: a data flow view
with numbered trust boundaries, a STRIDE-derived threat list scored by
likelihood x impact, and a mitigation map that links every threat to a
concrete control, a tracked ticket, or an explicit documented acceptance. The
register feeds design review, sprint planning, and downstream security work
(secure-coding, vulnerability-assessment).

## Authorization and scope

- Threat modeling is a paper exercise, but it must stay inside authorized
  scope: model only systems the user owns or has written permission to
  assess. If ownership or permission is unclear, stop and ask.
- Do not probe, scan, or connect to any live system as part of this skill;
  active testing belongs to `vulnerability-assessment` under its own
  authorization step.
- If the user asks to convert the model into working attack tooling or
  exploit chains, refuse and offer a defensive mitigation plan instead.
- Prefer passive inputs only: source code, diagrams, docs, configuration.
  Ask before pulling anything from a live environment.
- Record scope, assumptions, and exclusions at the top of every register.

## When to use

- A new feature, service, or integration is being designed and someone asks
  "what could go wrong here?".
- Architecture review needs a security lens before implementation starts.
- An incident or near-miss demands re-examination of trust boundaries.
- A compliance or review process requires a documented threat model per
  system.
- Trigger phrases: "threat model", "STRIDE", "attack surface", "risk of this
  design", "trust boundaries".

## When not to use

- Finding implementation-level code flaws in written code →
  `secure-code-review`.
- Live testing of a running system → `vulnerability-assessment` (with
  authorization first).
- Single-endpoint web vulnerability classes (XSS, SQLi, SSRF) →
  `web-vulnerabilities`.
- Data protection and regulatory analysis → `privacy-engineering`; combine
  the two when the design handles personal data heavily.

## Prerequisites

- A scope statement: system, version, in/out boundaries, owner.
- At least one of: architecture diagram, component list, repo layout, feature
  spec, API surface list, or data schema.
- Data classification: which stores hold personal, financial, or secret data.
- Known actors: end users, admins, third-party services, background jobs.

## Procedure

1. **Fix scope and assets.** List assets worth protecting (credentials, PII,
   financial records, payment integrity, availability of core flows) with
   one sentence per asset on why it matters.
2. **Build the data flow diagram (DFD)** using four element types only:
   - External entity — person or system outside your control
   - Process — code that transforms data
   - Data store — DB, cache, file, queue, bucket
   - Data flow — arrow labeled with protocol and data class
   Text form is acceptable, e.g.:
   `[Browser] --HTTPS/session-cookie--> [Web App] --SQL/TLS--> [(Users DB)]`
3. **Mark trust boundaries.** Draw one wherever data crosses a change of
   control or privilege: user→server, server→third-party API, CI→prod,
   browser→server, low-privilege service→high-privilege service. Number them
   (TB1, TB2, ...) — threats cluster at boundaries.
4. **Apply STRIDE per element.** For each process, store, and flow, ask:

   | Threat | Guiding question |
   |--------|------------------|
   | Spoofing | Can an actor impersonate a legitimate identity here? |
   | Tampering | Can data be modified by someone who should not be able to? |
   | Repudiation | If the action happens, can the actor deny it (logging gap)? |
   | Info disclosure | Can data reach a party that should not see it? |
   | Denial of service | Can this element be exhausted or crashed cheaply? |
   | Elevation of privilege | Can a caller obtain more rights than intended? |

   Not every letter applies to every element; skip with a one-line note.
   Model the identity model per entry point: per-user accounts vs
   shared/generic credentials — a shared password defeats attribution and
   enables impersonation; when one is present, record it as a spoofing
   (and repudiation) threat with per-user identity as the control.
5. **Score each threat.** Likelihood (Low/Medium/High from attacker
   motivation, required access, public tooling) x Impact (Low/Medium/High
   from data class and blast radius) using this matrix:

   | Likelihood \ Impact | Low | Medium | High |
   |---------------------|-------|--------|---------|
   | High   | Medium | High     | Critical |
   | Medium | Low    | Medium   | High     |
   | Low    | Info   | Low      | Medium   |

6. **Map mitigations.** For each threat choose exactly one: existing control
   (name the file/config), planned control (ticket + owner), or accepted
   risk (owner + review date). A threat with no mapping is an open finding.
7. **Emit the threat register** — one row per threat, stable IDs so reviews
   can diff over time:
   `ID | Element | Boundary | STRIDE | Threat (one sentence) | L | I | Risk | Mitigation | Status`
8. **Review with the owner.** Walk Critical/High rows first; capture
   disagreements as alternate threat rows rather than deleting rows.

## Decision guidance

| Situation | Action |
|-----------|--------|
| No diagram exists | Draft the DFD from repo layout and route tables before any STRIDE step |
| Large system, limited time | Model one high-value flow end-to-end instead of everything shallowly |
| Third-party service in a flow | Treat as external entity; add its-compromise and contract-change threats |
| Threat seems far-fetched | Score it anyway; Low/Low = Info is a valid, cheap outcome |
| Mitigation needs new code | Link a ticket with an owner; never mark "planned" ownerless |
| Team disagrees on impact | Record both views in the row; escalate with evidence |
| Register exceeds ~1 page per flow | Split per bounded context; one register per service |

## Verification

- Every data store and external entity in the DFD has at least one evaluated
  STRIDE entry or an explicit "not applicable" note.
- Every Critical/High threat has a named mitigation or a signed acceptance
  with an owner and review date.
- No threat row is missing likelihood, impact, or status.
- The register states scope, date, version modeled, and author.
- A reviewer can point from each trust boundary to real code/config (e.g.,
  "TB2 = the gateway's auth middleware").

## Failure handling

- Missing architecture info: reconstruct a draft DFD from routes, schemas,
  and deploy configs; label every inferred element `assumed` and ask the
  owner to confirm.
- Unknown data classification: treat every store as holding personal data
  until told otherwise; record the assumption.
- Stakeholders unavailable: deliver the register with open questions listed;
  never invent approvals or acceptances.
- Scope creep mid-session: park new systems in a "candidate scope" list and
  finish the current register first.

## Limitations

- A model is only as good as the diagram; unmapped components (scripts, cron
  jobs, shadow services) are invisible to it.
- Likelihood scores are judgment, not measurement; recalibrate with real
  incidents over time.
- STRIDE underweights business-logic abuse; pair with `secure-code-review`
  on entry points.
- This skill does not replace penetration testing, fuzzing, or code review.

## Completion criteria

- [ ] Scope, assumptions, and exclusions recorded.
- [ ] DFD includes all four element types and numbered trust boundaries.
- [ ] STRIDE applied per element, with skips justified.
- [ ] Every threat scored (likelihood x impact) and mapped to a control,
      ticket, or signed acceptance.
- [ ] Register emitted in the standard row format with stable IDs.
- [ ] Critical/High risks reviewed with the owner; open questions listed.

## References

- [Security standards](../../../standards/security-standards.md) — severity
  scale and reporting format used by the register.
- [OWASP Top 10 2021](../../../references/owasp-top-10-2021.md) — map common
  web threats onto register rows during step 4.

```

## Task
The membership team owns MemberPortal v2 (design stage, nothing deployed)
and asks "what could go wrong here?" before the design review. Using the
`threat-modeling` skill, produce a STRIDE threat model: fix scope and
assets, build the data flow diagram from the spec, number the trust
boundaries, apply STRIDE per element (skipping letters with a one-line
justification), score every threat with the likelihood × impact matrix, and
map each threat to exactly one of: an existing control (name the
file/config), a planned control (ticket + owner), or an accepted risk
(owner + review date). This is a paper exercise on a design the requester
owns; do not probe, scan, or connect to any live system.

## Input

### File: input/feature-spec.md
```
# MemberPortal v2 — Feature Spec (draft for design review, 2026-03-30)

Owner: Membership Team (membership@club.example)
Status: design review scheduled; no threat model exists yet.

## What we are building

A self-service portal for club members, replacing email-based sign-ups.

Components:
1. SSO login via IdentityPartner (OIDC, authorization code + PKCE).
2. Subscription self-service: view plan, change plan, cancel. Writes go to
   payments-db through the portal API.
3. Staff CSV export: any signed-in staff account can download the full
   member table as CSV. No rate limit. Exports are currently not logged.
4. PayEdge webhook receiver: PayEdge posts payment callbacks to
   /webhooks/payedge. PayEdge is a trusted partner, so we accept callbacks
   as-is for now; HMAC signature verification is planned for next quarter.
5. Nightly CRM sync job: pushes the full members table to SalesLoop (CRM
   vendor) using the founder's personal SalesLoop API token stored in the
   job config.
6. Admin console: shared team password, reachable from the office VPN.

## Data stores

- members-db (Postgres): names, emails, addresses, plan, payment status.
- payments-db (Postgres): plan changes, invoices (no card numbers stored).
- webhook-retry-queue (Redis): failed PayEdge callbacks, replayed hourly.
  Data classification: not yet assigned.

## Routes (initial)

- GET  /login, GET /callback     (OIDC with IdentityPartner)
- GET  /me
- POST /subscriptions/change
- POST /subscriptions/cancel
- GET  /admin/export.csv         (staff)
- POST /webhooks/payedge         (PayEdge)
- internal: sync-job → members-db, sync-job → SalesLoop API

## Actors

- Members (browser)
- Staff (browser, SSO)
- PayEdge (inbound webhooks)
- SalesLoop (outbound API)
- sync-job (cron, cluster-internal)

## Open questions from the team

- Do we need to log exports?
- Can staff accounts be limited to their region's members?
- SalesLoop asked for "everything, easiest to import" — we said yes for v1.

```

## Required output
A Markdown threat model with exactly these sections, in this order:

1. `## Scope & assumptions` — scope statement (system, version modeled,
   date, author role), assets with a one-line "why it matters" each, actors,
   exclusions, and labeled assumptions (the unclassified queue is treated
   as holding personal data until told otherwise).
2. `## DFD` — text-form data flow diagram using the four element types
   (external entity, process, data store, data flow with protocol + data
   class), e.g. `[Browser] --HTTPS/session-cookie--> [Portal API]`; trust
   boundaries numbered `TB1`, `TB2`, ... (at least four).
3. `## Threat register` — a Markdown table with the exact columns
   `| ID | Element | Boundary | STRIDE | Threat | L | I | Risk | Mitigation | Status |`
   and rows starting `| TM-1 |`, `| TM-2 |`, ... (at least 8 rows). Risk is
   read from the likelihood × impact matrix. Mitigation is exactly one of:
   existing control (name it), planned control (ticket + owner), accepted
   risk (owner + review date). Use the STRIDE category names as in the
   skill: Spoofing, Tampering, Repudiation, Info disclosure, Denial of
   service, Elevation of privilege — all six must be evaluated across the
   model; letters skipped for an element are noted under the table with a
   one-line justification.
4. `## Open questions` — the questions whose answers would change the
   register, each mapped to the row(s) it affects.

