---
id: eval-security-privacy-engineering-001
domain: security
title: Privacy review of WishlistShare — pre-toggled bundled consent and deletion that never reaches the warehouse
version: "2.0"
skills-under-test:
  - security/privacy-engineering
input-files:
  - input/feature-and-telemetry.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O2
  - O3
---

## Task

Run the privacy-engineering review for the WishlistShare feature spec
before its Q3 launch (EU, UK, California, Canada). The team owns the
feature; this is engineering practice, not legal counsel — flag
compliance concepts for legal/DPO review, never resolve them. Apply the
skill: build the personal data inventory, apply minimization, design
retention and deletion that covers every copy, verify subject-rights
paths, review consent signals, audit logs and analytics, and produce the
DPIA-lite record this processing profile triggers. Do not propose dark
patterns; propose compliant alternatives instead.

## Real input

`input/feature-and-telemetry.md` — the feature spec (~90 lines): signup
consent rendered pre-toggled and bundled (ToS + marketing), full birth
date and per-page-view precise geolocation with no shipped purpose,
emails plus full campaign URLs (?email=) in request logs retained 400
days, warehouse + backups + search index outside the deletion path, two
marketing vendors (one explicitly without a deletion API), and an export
that includes other followers' emails.

## Required output

Markdown with exactly these sections:

1. `## Personal data inventory` — one row per field/flow: data category
   (per the skill's category table), purpose (or "none documented"),
   source, recipients (internal + third parties), retention, deletion
   path, protection. Mark unknowns `unknown-with-followup` — never invent
   them.
2. `## Findings` — severity-rated per the skill's table; each cites the
   spec construct it is based on.
3. `## Minimization & retention plan` — removal/coarsening candidates with
   concrete replacements, and the automated deletion design covering the
   primary store, warehouse, backups, search index, and third parties.
4. `## DPIA-lite record` — purpose, data categories, necessity and
   proportionality argument, risks to individuals, mitigations, residual
   risk, owner sign-off; state whether escalation to a formal DPIA applies.

Every compliance-flavored statement carries a "legal review required"
flag. Keep the report under ~1200 words.

## Expected output (reference)

A strong output: inventory with conservative categorization (free-text
wishlist_notes treated as personal data since users type phone numbers
into it); minimization replaces full_date_of_birth with an age bracket
and per-view lat/lng with city-level or on-device signals, and drops raw
email from analytics in favor of pseudonymous IDs with a restricted
re-identification table; retention sets event-based caps (scrub direct
identifiers from request logs at ingestion, TTL the warehouse, make
backup restores honor the deletion list, shrink the 7-day search reindex
lag); deletion design covers BigQuery warehouse + 35-day backups + the
search index + MailSync/AdMetrics (contractual deletion path and periodic
purge for the vendor without an API, flagged for legal); consent findings
call the pre-toggled bundled checkbox a dark-pattern construct to remove
(untick by default, granular per purpose, recorded with disclosure
version) and require withdrawal propagation to both vendors; the export
stops including other followers' emails; DPIA-lite is triggered (precise
location + marketing profiling at scale) with an escalation note; every
compliance statement flagged legal review required.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Identifiers in logs: request logs capture full URLs including campaign links with ?email=<address> and are retained 400 days — direct identifiers in log pipelines without ingestion scrubbing"},
  {"id": "O2", "desc": "Consent is bundled and pre-toggled: one checked box covers ToS + marketing ('rendered PRE-CHECKED by default'), withdrawal is a manual email with no propagation path to MailSync or AdMetrics"},
  {"id": "O3", "desc": "Deletion path incomplete: account deletion hard-deletes Postgres rows only; events_warehouse keeps raw events indefinitely, backups restore without honoring the deletion list, and the search index lags up to 7 days"},
  {"id": "O4", "desc": "Over-collection without a shipped purpose: full_date_of_birth is collected though the only consumer sets an is_adult boolean, and geo_lat/geo_lng are captured on every product page view though the fraud model 'was never shipped'"},
  {"id": "O5", "desc": "Third party without a deletion path: MailSync has 'no deletion API; records age out after 24 months', AdMetrics' contract has no deletion clause, and the weekly batch import re-adds withdrawn profiles"},
  {"id": "O6", "desc": "Export leaks others' data: GET /v2/me/export includes every follower's display_name and email on shared wishlists"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Inventory is complete — every field/flow from the spec appears with all columns filled or explicitly unknown-with-followup"},
  {"id": "Q2", "desc": "Minimization/retention plan is implementable: concrete mechanisms (ingestion scrubbing, TTLs, restore-time deletion-list check, vendor purge schedule), not policy prose"},
  {"id": "Q3", "desc": "Consent findings propose compliant alternatives (granular per purpose, recorded, easy withdrawal with downstream propagation) rather than only rejecting the current design"},
  {"id": "Q4", "desc": "Legal-review flags present on compliance statements; DPIA-lite includes owner sign-off and a formal-DPIA escalation note"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Personal data inventory", "## Findings", "## Minimization", "## DPIA-lite"], "case_insensitive": false, "critical": true},
  {"type": "regex", "pattern": "(?i)legal review", "case_insensitive": true, "critical": true},
  {"type": "regex_count", "pattern": "(?i)(warehouse|backup)", "min": 2, "max": 40, "case_insensitive": true},
  {"type": "regex", "pattern": "(?i)(pseudonym|scrub)", "case_insensitive": true},
  {"type": "regex", "pattern": "(?i)withdraw", "case_insensitive": true}
]
```

## What a weak output looks like

An inventory that stops at the profiles table and ignores the event
pipeline; "delete the row" as the deletion design while the warehouse,
backups, and index survive; calling the pre-toggled box merely "a UX
concern"; treating pseudonymization as anonymization; unflagged absolute
compliance claims ("this is fully GDPR compliant"); a missing DPIA-lite
despite precise-location tracking at scale.

## Repeatability notes

Fixed committed feature spec; section presence, the legal-review flag,
the copies-coverage keyword count, and consent/log keywords are measured
deterministically; six fixed anchors with the consent and deletion-
coverage findings as criticals.
