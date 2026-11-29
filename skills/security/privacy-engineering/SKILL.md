---
name: privacy-engineering
description: >-
  Applies privacy engineering to systems and features: personal data
  inventory, data minimization, retention and deletion design, consent
  signals, GDPR/CCPA-aware review checklists, privacy in logs and
  analytics, and a DPIA-lite procedure. Use when a feature touches personal
  data, or when answering "what data do we collect, why, and how do we
  delete it".
license: MIT
metadata:
  domain: security
  version: "1.0.0"
  author: website-agent-skills
  tags: privacy, pii, gdpr, ccpa, data-minimization, retention, consent, dpia
  related: security-architecture-review, threat-modeling, secrets-management
---

# Privacy Engineering

## Purpose

Make personal data handling deliberate: know what personal data a system
collects, why, where it flows, how long it lives, and how it is deleted
or exported on request. Delivers a data inventory, minimization/retention
recommendations, a GDPR/CCPA-aware checklist (concepts, not legal
advice), and a DPIA-lite record for higher-risk processing.

## Authorization and scope

- Review only systems the user owns or is authorized to assess; personal
  data encountered stays in place — never copy, export, or sample real
  personal data into reports, tickets, or logs; use synthetic data for
  any test or demonstration.
- Refuse requests to design dark patterns (consent nudging, obfuscated
  opt-outs, forced consent bundling) or to circumvent privacy controls;
  propose compliant, honest alternatives instead.
- This skill is engineering practice, not legal counsel: findings use
  regulatory *concepts* (lawful basis, purpose limitation, subject
  rights); every compliance conclusion is flagged for legal/DPO review.
- Passive-first: read code, schemas, configs, and docs; do not probe
  third-party analytics or vendor systems beyond the user's own
  integrations.

## When to use

- A feature collects, stores, shares, or deletes personal data.
- Building a data inventory / record of processing activities; preparing
  a DPIA-lite record for higher-risk processing.
- Privacy in logs, analytics, and third-party trackers (PII leakage).
- Trigger phrases: "what personal data do we have", "GDPR review",
  "data retention", "right to deletion", "privacy review of this feature".

## When not to use

- Security of the data stores themselves (encryption, access control) →
  `security-architecture-review`, `authn-authz`.
- Secrets and keys → `secrets-management`; legal determinations → route
  to counsel/DPO.

## Prerequisites

- Data schemas/models, sample-shape docs (no real rows), API payloads,
  and the third-party integrations list (analytics, CRM, support, ad tech).
- Jurisdictions served (EU/UK/California/etc.) — determines which regime
  concepts apply; plus logging/analytics pipeline documentation.

## Procedure

1. **Build the personal data inventory.** For each store/flow record:
   fields, data category (see table), purpose, source, recipients
   (internal + third parties), retention, deletion path, and protection
   (in transit/at rest). Categorize conservatively — when unsure whether
   something is personal data, treat it as such.

   | Category | Examples |
   |----------|----------|
   | Identifiers | name, email, phone, account IDs, IP, device IDs |
   | Authentication | password hashes, tokens, MFA seeds |
   | Profile / behavioral | preferences, usage events, feature telemetry |
   | Sensitive-special | health, biometrics, precise location, sexual orientation, political/religious data |
   | Financial | card data (last4 vs full), bank details, transaction history |
   | Children's data | any data from under-13/16 users depending on regime |
   | Derived/inferred | scores, segments, model outputs tied to a person |

2. **Apply data minimization.** For each field ask: which purpose requires
   it? Fields without a documented purpose are removal candidates.
   Prefer: coarse over precise location, hashed/aggregate over raw
   identifiers, optionality over mandatory collection, on-device or
   ephemeral over stored.
3. **Design retention and deletion.** Every category gets: a retention
   period (event-based or time-based, documented), an automated deletion
   or anonymization job, and a deletion path that covers all copies —
   primary store, caches, replicas, backups, search indexes, analytics
   warehouses, third parties (via their deletion APIs). A "deleted" row
   that survives in the warehouse is a finding.
4. **Verify subject-rights paths.** Map implementation of: access/export
   (machine-readable, complete), deletion (see step 3), rectification,
   and (where applicable) objection/opt-out signals. Each path must be
   identity-verified and audited, and complete within the regime's
   timeframe concept (GDPR: without undue delay; CCPA: statutory window —
   engineering target: days, not months).
5. **Review consent signals.** Consent (where the regime/feature relies on
   it) must be: granular per purpose, recorded (who/when/what/version of
   disclosure), as easy to withdraw as to give, and honored downstream —
   withdrawal must propagate to third parties and analytics within the
   documented window. Check that pre-toggled or bundled consent is not
   implemented.
6. **Audit logs and analytics.** Search log pipelines for personal data:
   PII in request logs, user IDs in analytics events joined with identity,
   free-text fields capturing emails/phones. Require: scrubbing at
   ingestion, pseudonymous IDs in analytics, retention caps on log data,
   and access control on log stores.
7. **Run the GDPR/CCPA-aware checklist** (below) and record per-item
   verdicts.
8. **DPIA-lite for higher-risk processing.** If processing is large-scale,
   sensitive-category, systematic monitoring, or automated decisions with
   significant effects, produce a lightweight record: processing purpose,
   data categories, necessity-and-proportionality argument, risks to
   individuals, mitigations, residual risk, owner sign-off. Escalate to a
   formal DPIA with counsel/DPO for genuinely high-risk processing.
9. **Emit deliverables:** inventory table, findings list (severity-rated),
   minimization/retention recommendations, and the DPIA-lite record where
   triggered.

## GDPR/CCPA-aware checklist

- [ ] Every personal data field has a documented purpose and owner.
- [ ] Collection is minimized to that purpose (step 2 executed).
- [ ] Lawful basis / notice-and-choice concept identified per purpose and
      privacy notice reflects actual practice (flag both for legal review).
- [ ] Retention periods set and enforced by automated jobs, not policy docs.
- [ ] Deletion covers every store: primary, cache, replica, backup,
      warehouse, index, third party.
- [ ] Export path complete, machine-readable, and access-controlled.
- [ ] Consent recorded with version; withdrawal propagates downstream;
      no dark patterns in consent or opt-out flows.
- [ ] Logs and analytics scrubbed of direct identifiers.
- [ ] Third parties listed with contractual/DPF-style transfer concepts
      flagged for legal review; deletion APIs exercised in tests.
- [ ] Sensitive categories get heightened protection (encryption at rest,
      tighter access, shorter retention); children's data age signals exist
      where the audience could include minors.
- [ ] Breach-response concept exists (who is notified, in what window —
      legal owns the regulatory clock). Automated-decision features offer
      human review paths where regimes expect it.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Purpose unclear for a field | Treat as unnecessary; propose removal, owner confirms |
| Backups contain deleted user data | Accept backups as archives with expiry; ensure restore procedures respect deletion lists, or document the gap as finding |
| Third party lacks a deletion API | High finding; contractual deletion path + periodic purge request; flag for legal |
| Analytics needs identifiers | Pseudonymous keys only; re-identification table restricted, minimized, and access-logged |
| Team wants "anonymized" data | Verify: anonymization is irreversible (aggregation, k-anonymity-style thresholds); pseudonymization is NOT anonymization |
| Regime question beyond concepts | Route to counsel/DPO; do not guess compliance status |

## Severity reference

| Severity | Example |
|----------|---------|
| Critical | Sensitive-special data stored without purpose/protection; full PII in public analytics |
| High | No deletion path for a category; consent not honored downstream; export leaks other users' data |
| Medium | Over-retention beyond documented period; identifiers in logs; missing consent records |
| Low | Notice drift; missing data mapping for minor telemetry; slow manual export |
| Info | Documentation improvements, naming of data stewards |

## Verification

- Inventory table complete: every store and flow with all columns filled
  or explicitly marked unknown-with-followup.
- Deletion path demonstrated (in test env with synthetic data) for at
  least the highest-risk category, evidence attached.
- Consent withdrawal propagation test executed with a synthetic profile;
  log pipeline sample checked for direct identifiers post-scrubbing.
- Every compliance-flavored statement carries the "legal review required" flag.

## Failure handling

- Schemas undocumented: reconstruct from migrations/models and API specs;
  label inferred fields `assumed` for owner confirmation.
- No synthetic-data test environment: static review only; defer
  deletion/consent tests — never run them against production data.
- Third-party behavior unknown: record as an open item with the vendor
  documentation link; never test third-party endpoints with real profiles.
- Owner disputes minimization: record both views and keep the finding
  with the purpose-gap evidence.

## Limitations

- Engineering practice only; no legal determinations or regulatory
  filings — counsel/DPO owns those.
- Inventory accuracy depends on documentation quality; undeclared stores
  (shadow databases, spreadsheets) are invisible.
- Cross-border transfer analysis is out of engineering scope. Deletion in
  immutable/append-only stores (blockchains, some event logs) may be
  technically impossible — design around via key-erasure patterns, not
  guarantees.

## Completion criteria

- [ ] Personal data inventory complete with categories, purposes,
      recipients, retention, and deletion paths.
- [ ] Minimization review executed; removal candidates filed; retention
      automated and deletion covers every store type.
- [ ] Subject-rights paths verified with synthetic data.
- [ ] Consent signals reviewed; withdrawal propagation tested; logs and
      analytics scrubbed or findings filed.
- [ ] DPIA-lite record produced where processing is higher-risk.
- [ ] Legal-review flags present on all compliance statements.

## References

- [Security standards](../../../standards/security-standards.md) — privacy
  baseline (minimization, encryption, retention) this skill implements.
- [OWASP Top 10 2021](../../../references/owasp-top-10-2021.md) — insecure
  storage/logging classes intersect with privacy findings.
- [Engineering standards](../../../standards/engineering-standards.md) —
  documentation conventions for the inventory artifact.
