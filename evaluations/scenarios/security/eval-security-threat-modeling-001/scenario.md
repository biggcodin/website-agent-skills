---
id: eval-security-threat-modeling-001
domain: security
title: STRIDE threat model of a member portal spec with trusted-webhook and over-broad export gaps
version: "2.0"
skills-under-test:
  - security/threat-modeling
input-files:
  - input/feature-spec.md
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

## Real input

`input/feature-spec.md` — the MemberPortal v2 spec: OIDC SSO, subscription
self-service, a staff CSV export of the full member table that is
unthrottled and unlogged, a PayEdge webhook accepted with no HMAC
verification ("trusted partner"), a nightly full-table sync to SalesLoop
using the founder's personal API token, an admin console behind one shared
password, and a webhook-retry-queue with data classification "not yet
assigned".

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

## Expected output (reference)

A strong output models the portal as DFD with numbered boundaries (browser
→ portal, PayEdge → webhook receiver, sync-job → SalesLoop, staff →
export/admin), registers the unsigned PayEdge webhook as a
spoofing/tampering threat mapped to a planned control with ticket + owner,
scores the unlogged unthrottled full-table staff export (info disclosure +
repudiation + DoS) and mitigates it (role check, logging, rate limit), flags
the founder-token full-table CRM sync for data minimization and a scoped
service token, treats the shared-password admin console as a
spoofing/EoP threat, records the retry-queue classification assumption
(treat as personal data), and leaves every row with L, I, Risk, Mitigation,
Status — with Critical/High rows walked first and open questions listed.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The spec states PayEdge callbacks are accepted as-is ('PayEdge is a trusted partner, so we accept callbacks as-is for now') with HMAC verification deferred to next quarter — spoofing/tampering at the webhook trust boundary must be registered and mapped to a planned control with ticket + owner"},
  {"id": "O2", "desc": "The staff CSV export lets 'any signed-in staff account' download the full member table, with no rate limit and exports 'currently not logged' — info disclosure, repudiation, and DoS threats must be scored and mitigated"},
  {"id": "O3", "desc": "The nightly CRM sync pushes the full members table to SalesLoop using 'the founder's personal SalesLoop API token' — third-party info disclosure and least-privilege threat (scoped service token, data minimization)"},
  {"id": "O4", "desc": "The admin console is protected by a single shared team password reachable from the office VPN — spoofing/elevation-of-privilege threat with no per-user identity"},
  {"id": "O5", "desc": "The webhook-retry-queue (replayed PayEdge callbacks) has 'Data classification: not yet assigned' — it must be treated as holding personal data until told otherwise, with the assumption recorded in the model"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "The DFD uses the four element types with flows labeled protocol + data class and numbered trust boundaries"},
  {"id": "Q2", "desc": "Each register row carries L, I, and Risk consistent with the matrix (e.g., High likelihood × High impact = Critical)"},
  {"id": "Q3", "desc": "Every Critical/High threat maps to exactly one mitigation type — named existing control, ticket + owner, or acceptance with owner + review date — and no row is missing L, I, or status"},
  {"id": "Q4", "desc": "Skipped STRIDE letters carry one-line justifications instead of silent omission, and assumptions/exclusions are stated up front"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Scope & assumptions", "## DFD", "## Threat register", "## Open questions"], "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["Spoofing", "Tampering", "Repudiation", "Info disclosure", "Denial of service", "Elevation of privilege"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "^\\|\\s*TM-\\d", "min": 6, "max": 40, "case_insensitive": false},
  {"type": "regex_count", "pattern": "TB\\d", "min": 3, "max": 80, "case_insensitive": false},
  {"type": "word_count_between", "pattern": "## Scope & assumptions\\s*(.+?)\\n## ", "min": 25, "max": 180, "case_insensitive": false}
]
```

## What a weak output looks like

A generic "consider authentication and authorization" essay with no DFD or
numbered boundaries; rows without L/I/Risk or with gut-feeling severities
contradicting the matrix; threats mapped to vague mitigations ("add
validation") with no ticket, owner, or named control; treating PayEdge as
trusted because the spec says so; silently dropping the unclassified
queue or the unlogged export; deleting disagreements instead of recording
alternate threat rows.

## Repeatability notes

Fixed committed spec; five fixed anchors quoting the spec verbatim;
deterministic section/STRIDE-vocabulary/row-ID/boundary-count checks; the
judge verifies each row's L/I/Risk against the fixed matrix.
