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
  version: "1.1.0"
  author: website-agent-skills
  tags: threat-modeling, stride, dfd, trust-boundaries, risk-scoring, mitigations, actor-scoping, attack-mapping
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
   one sentence per asset on why it matters. Then scope the attacker set
   with an actor table — who could plausibly target this system, with
   what capability (adapted from groundfeel/securityskills, MIT):

   | Actor | Capability | Primary STRIDE focus |
   |-------|-----------|----------------------|
   | External internet attacker | Unauthenticated network access | Spoofing, DoS, EoP |
   | Authenticated low-privilege user | Valid account, own data only | Spoofing, EoP, Disclosure |
   | Malicious or compromised insider | Legitimate partial access | Tampering, Repudiation, Disclosure |
   | Third-party service / supply chain | Trusted integration path | Tampering, EoP |
   | Automated bot / crawler | Bulk cheap requests | DoS, Disclosure |
   | Physical / ops bystander | Console or network-adjacent access | Spoofing, DoS |

   Record the table above the register; threats later get a likelihood
   modifier from actor reach (step 5).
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
   (TB1, TB2, ...) — threats cluster at boundaries. Sweep for the implicit
   boundaries teams forget: container/pod edges, VPC or subnet joins, cloud
   account/tenancy edges, CI runners reaching prod, third-party SDKs
   phoning home, admin tooling bypassing the app, and any server-to-server
   call assumed safe because it is inconvenient to reach. Annotate each
   flow with its failure mode: a flow whose failure mode is fail-open
   (auth bypass on error, default-allow) is an immediate threat-analysis
   trigger.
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

6. **Aggregate a component-threat heatmap** (for systems with more than
   ~10 threats). One row per component, one column per STRIDE letter,
   cell = worst risk from that component's rows. Derive component risk:
   Critical if any cell is High likelihood x High impact; High if the
   component accumulates two or more High rows; otherwise the max row
   value. Raise a threat's likelihood one step when three or more
   distinct actors from the actor table can reach its component. The
   heatmap decides reading order; the register stays the source of
   truth. For mature models, optionally annotate Spoofing/EoP rows with
   the matching MITRE ATT&CK technique name (e.g., T1078 Valid Accounts)
   so operators can search their playbooks.
7. **Map mitigations.** For each threat choose exactly one: existing control
   (name the file/config), planned control (ticket + owner), or accepted
   risk (owner + review date). A threat with no mapping is an open finding.
8. **Emit the threat register** — one row per threat, stable IDs so reviews
   can diff over time:
   `ID | Element | Boundary | STRIDE | Threat (one sentence) | L | I | Risk | Mitigation | Status`
9. **Review with the owner.** Walk Critical/High rows first; capture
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
