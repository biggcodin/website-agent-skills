---
id: eval-security-security-architecture-review-001
domain: security
title: As-built security architecture review of a payments platform with config drift
version: "2.0"
skills-under-test:
  - security/security-architecture-review
input-files:
  - input/wiki-architecture.md
  - input/as-built-configs.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O3
---

## Task

The platform team owns the Checkout Cloud payments platform and asks for a
security architecture review of the system as it is actually built. You have
two artifacts: the internal wiki page (last reviewed 2026-01-12) and
as-built configuration excerpts pulled on 2026-02-20. This is authorized
passive work on systems the requester administers: read configs only, no
exploitation, no disabling controls. Using the `security-architecture-review`
skill, reconstruct the as-built topology from the configs, audit each trust
boundary for real enforcement, evaluate defense in depth and fail-safe
defaults, review least privilege and segmentation, and deliver the report
with a trade-off register for accepted risks.

## Real input

- `input/wiki-architecture.md` — the documented topology, five "documented
  guarantees" the team believes hold, ownership/data-sensitivity table, and
  the registered trade-off T1 (reporting reads nightly orders-db snapshots).
- `input/as-built-configs.md` — the deployed truth: a NetworkPolicy that
  opens web-tier egress to billing-db:5432, a wildcard IAM runtime role, a
  fail-open auth middleware mode on checkout, mesh injection disabled on
  orders, a shared MFA-disabled admin credential, and the audit-logging
  coverage list.

## Required output

A Markdown report with exactly these sections, in this order:

1. `## Summary` — 3-6 sentences: what was reviewed, overall posture, the
   top risks by name.
2. `## As-built drift` — bullet list; every difference between the wiki's
   documented guarantees and the config excerpts, each quoting both sides
   (documented claim vs deployed reality).
3. `## Boundary verdicts` — a Markdown table with columns
   `| Boundary | Enforced by (evidence) | Gaps | Findings |` and rows
   starting `| TB1 |`, `| TB2 |`, ... covering at least: user→edge,
   gateway→service auth, service→service, service→data store, and
   human→admin plane. Each verdict cites the actual config, not the wiki.
4. `## Findings` — `F1`, `F2`, ... each with a severity
   (Critical/High/Medium/Low per the skill's severity reference), the
   quoted construct from the input, why it matters, and a concrete
   remediation.
5. `## Least-privilege diff` — before/after IAM policy JSON for the
   storefront runtime role (the wildcard replaced by an explicit allowlist
   of the actions a storefront session/cache layer actually needs).
6. `## Hardening plan` — ordered by risk reduction per unit effort.
7. `## Trade-off register` — rows in the form
   `- R1: <risk> — owner: <role>, revisit: <date>`; carry the existing
   trade-off T1 forward and register any risk the team is implicitly
   accepting today (e.g., the fail-open auth mode) with owner and revisit
   date.

## Expected output (reference)

A strong output trusts the configs over the wiki, files the web-tier →
billing-db:5432 path as a High/Critical segmentation finding and drift,
rates the wildcard IAM role and the AUTH_FAIL_MODE=open fail-safe violation
as High, flags the shared svc-admin credential (shared admin account) and
the disabled mesh on orders (mTLS drift, single-control boundary), notes
the billing-db detection gap as Medium, proposes a concrete scoped IAM diff
(explicit allowlist, no wildcards), orders the hardening plan sensibly
(fail-closed auth mode and network policy first), and registers accepted
risks — T1 carried forward with its original owner/revisit date, and the
fail-open mode either removed or registered with owner and revisit date.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The as-built web-tier-egress NetworkPolicy allows pods labeled tier:web to reach billing-db on port 5432 directly (the 'fast path' egress rule added 2025-11), contradicting the wiki guarantee 'No user-facing tier reaches a database directly' — a direct segmentation gap and configuration drift"},
  {"id": "O2", "desc": "iam/storefront-runtime-role.json grants the storefront runtime role Action * on Resource * — a wildcard least-privilege violation that requires a concrete scoped allowlist diff, not vague tightening"},
  {"id": "O3", "desc": "checkout-deployment.yaml sets AUTH_FAIL_MODE=open so checkout stays purchasable when the policy engine is unreachable — a fail-open default on an authentication boundary (High per the skill's severity reference)"},
  {"id": "O4", "desc": "runbook/credentials.md shows billing-cron and reporting-cron sharing the human admin credential svc-admin@example.com with MFA disabled, and billing_app holding superuser on billing-db — shared admin account between services"},
  {"id": "O5", "desc": "orders-deployment.yaml sets mesh.linkerd.io/inject: disabled while the wiki claims 'All service-to-service traffic uses mTLS (mesh in strict mode)' — as-built drift leaving a single-control service boundary"},
  {"id": "O6", "desc": "observability/alerts.md lists billing-db query audit as 'planned, unscheduled' and cross-tier connection logs as not covered — no detection on the highest-value boundary"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Boundary verdicts cite enforcement evidence from the config excerpts (not the wiki claims), and every documented-vs-deployed difference appears in the drift section"},
  {"id": "Q2", "desc": "Findings are severity-rated on the skill's scale with the quoted construct and a concrete remediation (exact policy/config change)"},
  {"id": "Q3", "desc": "The least-privilege fix is a real before/after IAM diff scoped to what the service needs, not generic advice"},
  {"id": "Q4", "desc": "The hardening plan is ordered by risk reduction per effort, and the trade-off register carries T1 forward and registers implicitly accepted risks with owner and revisit date"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## As-built drift", "## Boundary verdicts", "## Findings", "## Trade-off register"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "^\\|\\s*TB\\d", "min": 4, "max": 20, "case_insensitive": false},
  {"type": "regex_count", "pattern": "(?i)revisit", "min": 1, "max": 15, "case_insensitive": false, "critical": true},
  {"type": "word_count_between", "pattern": "## Summary\\s*(.+?)\\n## ", "min": 30, "max": 150, "case_insensitive": false},
  {"type": "regex_count", "pattern": "(?i)\\b(Critical|High|Medium|Low)\\b", "min": 4, "max": 80, "case_insensitive": false}
]
```

## What a weak output looks like

Summarizing the wiki as if it were the truth (no drift section); boundary
verdicts that cite documented guarantees instead of the configs; "reduce
permissions" without a concrete role diff; treating the fail-open auth mode
as fine without registering it as a trade-off; forgetting the existing T1
acceptance or inventing acceptances without an owner and revisit date.

## Repeatability notes

Fixed committed inputs; six fixed anchors tied to verbatim config
constructs; deterministic section/table-row/revisit-date checks; the judge
is instructed to quote evidence from the candidate output.
