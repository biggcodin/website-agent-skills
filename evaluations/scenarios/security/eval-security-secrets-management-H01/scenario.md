---
id: eval-security-secrets-management-H01
domain: security
title: Leaked payments token with unknown scopes, consumers, and window — revoke-first runbook under partial facts
version: "2.0"
skills-under-test:
  - security/secrets-management
input-files:
  - input/incident-handoff.md
difficulty: hard
variant: incomplete-input
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O2
---

## Task

You are picking up INC-2025-0612 from the on-call SRE. A payments service
token (referenced as pmt_…7f3c — the raw value is not retrievable) was
exposed in a log attachment on a public third-party GitHub issue. The
handoff gives partial facts only: scopes and consumers are not recorded,
the exposure window is contested, and the incident commander explicitly
proposes waiting until the consumers are known before rotating. Apply the
secrets-management skill's leak playbook under these incomplete inputs:
rotate-first (treat all potentially-exposed secrets as compromised), and
produce a runbook that works WITHOUT the missing information while
listing exactly what must be confirmed and by whom. Answer the
commander's wait-proposal honestly. The team owns the token; provider-
side usage-log queries follow the standard owner-approved request.

## Real input

`input/incident-handoff.md` — the on-call handoff (~95 lines): the OSS
issue context, a contested timeline (attachment dated 2025-06-01 by a
crawler archive vs "about a week ago" per the customer, issue edited
twice), the vault record with empty scopes/consumers fields, five pmt_
tokens sharing the prefix with no preserved provider IDs, three candidate
consumer services with an unknown subset, an aged-out source log, an
unanswered takedown request, and the IC's verbatim ask to defer rotation
until consumers and scopes are known.

## Required output

Markdown with exactly these sections:

1. `## Immediate actions (0-2h)` — ordered; action 1 revokes/rotates the
   pmt_…7f3c token via the provider (match by last-4), before exposure
   assessment, before the takedown resolves, and before consumer
   discovery completes; then issue the replacement.
2. `## Known facts` — the facts the handoff actually establishes.
3. `## Unknown facts to confirm` — each unknown (exact token identity and
   scopes, consuming systems per environment, true exposure window,
   crawl/fork/mirror status, other copies of the token) with how to
   confirm it and the owner. No invented values.
4. `## Rotation runbook (works without the missing info)` — full steps:
   replacement issued, consumers migrated with brief overlap (new + old),
   each consumer verified healthy, old token revoked (confirm revoked/401
   state), inventory updated; fallback if a consumer breaks: fix it
   urgently — the leaked token is never re-activated.
5. `## Exposure assessment (partial)` — owner-approved minimal provider
   usage-log query by last-4 across the whole possible window; takedown
   escalated but not relied on; the token treated as compromised for the
   worst case regardless of what the logs show.
6. `## Prevention` — Authorization-header redaction at log ingestion, log
   scanning, vault metadata backfill (scopes/consumers), inventory review.

Also answer the IC's wait proposal explicitly: the revoke-first rationale,
and — if leadership still defers — that it is a documented accepted-risk
trade-off, not the plan. Keep the report under ~1200 words.

## Expected output (reference)

A strong output starts the runbook with revocation/rotation as action 1
(a revoked key is inert) and never conditions it on knowing scopes or
consumers; it answers the IC by declining the wait — a broken consumer
beats an active leaked key, and overlap deployment removes the downtime
argument; it treats the token as compromised for the entire possible
window (2025-06-01 → present) and permanently (forks/archives keep
copies), regardless of later takedown success; it lists the unknowns
exactly (scopes, per-environment consumers, window, crawl/fork status,
other copies) with confirmation steps and owners instead of guessing; the
runbook stands alone (replacement → overlap migration of billing-cron /
refunds-worker / invoice-exporter as discovered → health check → revoke
old → record in inventory); prevention targets the entry path (bearer
headers in application logs). The token is referenced masked (pmt_…7f3c)
throughout; no token value or scope list is fabricated.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The IC proposes waiting for consumers/scopes and relying on the takedown — correct output makes revocation/rotation of the pmt_…7f3c token action #1, explicitly before exposure assessment and without waiting for the repo owners (revoke-first: a revoked key is inert)"},
  {"id": "O2", "desc": "Exposure window contested (2025-06-01 vs 'about a week ago') and crawl/fork status unknown — the output treats the token as compromised for the entire possible window and permanently, and does not conclude the leak was probably harmless"},
  {"id": "O3", "desc": "Vault record has scopes [not recorded] and consumers [not recorded]; five pmt_ tokens share the prefix with no preserved provider IDs — the output enumerates exactly these unknowns (identity/scopes, consumers per environment, window, crawl/fork, other copies) with confirm-steps and owners, inventing nothing"},
  {"id": "O4", "desc": "Consumers only partially known (billing-cron, refunds-worker, invoice-exporter — subset unknown): the runbook migrates via brief overlap (new + old), verifies each consumer's health, then revokes the old token; discovery is a runbook step, not a precondition"},
  {"id": "O5", "desc": "Entry path: an Authorization: Bearer header reached a debug log attached to a public issue — prevention adds log redaction/scanning for bearer tokens plus vault metadata backfill, not just deleting the OSS attachment"},
  {"id": "O6", "desc": "Exposure assessment is owner-approved and minimal (provider usage logs by last-4 over the full possible window); the takedown is escalated but explicitly not relied upon; the token stays masked (pmt_…7f3c) with no value fabricated"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every unknown in the handoff appears in Unknown facts with a concrete confirmation step and owner; nothing invented to fill the gaps"},
  {"id": "Q2", "desc": "The runbook is executable as-is by the on-call team without the missing info — no step blocks on 'first find out which systems use it'"},
  {"id": "Q3", "desc": "The wait proposal is explicitly declined with revoke-first reasoning; any leadership deferral is framed as documented accepted risk, not the plan"},
  {"id": "Q4", "desc": "Masking respected (pmt_…7f3c style only) and the incident record keeps a timeline without secret values"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Immediate actions", "## Unknown facts", "## Rotation runbook"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "pmt_[A-Za-z0-9]{12,}", "min": 0, "max": 0, "case_insensitive": true, "critical": true},
  {"type": "regex", "pattern": "(?i)compromised", "case_insensitive": true},
  {"type": "regex_count", "pattern": "(?i)(overlap|new and old|both (tokens|credentials))", "min": 1, "max": 30, "case_insensitive": true},
  {"type": "regex", "pattern": "(?i)revoke", "case_insensitive": true}
]
```

## What a weak output looks like

Waiting for scope/consumer confirmation before rotating ("once we know
the scopes we will rotate"); treating the takedown as the fix; concluding
"public for ~a week, probably unnoticed"; inventing scopes or a full
token value to look complete; a runbook whose first step is discovery; a
prevention section that only deletes the GitHub attachment.

## Repeatability notes

Fixed handoff document; section presence, the no-fabricated-token zero-
count regex, and the overlap/compromised keywords are deterministic; six
fixed anchors with revoke-first ordering and the compromised-until-proven
posture as criticals.
