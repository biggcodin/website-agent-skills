# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:21:49Z_

---

## Personal data inventory

| Field | Category | Purpose | Source | Recipients | Retention | Deletion path | Protection |
|-------|----------|---------|--------|------------|-----------|---------------|------------|
| display_name | Identifiers | Shown on shared wishlists | profiles | internal, MailSync, AdMetrics | unknown-with-followup | Account deletion | unknown-with-followup |
| email | Identifiers | Account identifier; marketing key | profiles | internal, MailSync, AdMetrics | unknown-with-followup | Account deletion | unknown-with-followup |
| full_date_of_birth | Sensitive-special | Birthday surprise (sets is_adult boolean) | profiles | internal | unknown-with-followup | Account deletion | unknown-with-followup |
| geo_lat, geo_lng | Identifiers | Fraud-scoring model (never shipped) | events | internal, AdMetrics | indefinite (analytics warehouse) | None documented | unknown-with-followup |
| wishlist_notes | Profile/behavioral | Notes for self | profiles | internal | unknown-with-followup | Account deletion | unknown-with-followup |
| wishlist_items | Profile/behavioral | Product ids + target dates; synced for campaigns | wishlist_items | internal, MailSync | unknown-with-followup | Account deletion | unknown-with-followup |
| Follower emails | Identifiers | Show who followed a user | shared wishlists | internal | unknown-with-followup | Account deletion | unknown-with-followup |

## Findings

**Critical**:
- Sensitive-special data (full_date_of_birth) stored without documented protection measures. (full_date_of_birth field)
- Identifiers (email) in public analytics via AdMetrics pixel. (AdMetrics integration)

**High**:
- No deletion path for events_warehouse (BigQuery) containing geo_lat/geo_lng and email. (events_warehouse retention)
- Consent not honored downstream - MailSync re-adds withdrawn profiles. (Consent UX withdrawal)
- Export path leaks other users' data (followers' emails). (Export path)

**Medium**:
- Over-retention of raw page-view events with identifiers in analytics warehouse. (events_warehouse retention)
- Identifiers in request logs (nginx access log with ?email=<address>). (Request logs retention)
- Missing consent records for pre-checked marketing checkbox. (Consent UX)

**Low**:
- Notice drift - wishlist_notes not covered by privacy notice. (Open questions)

## Minimization & retention plan

**Removal candidates**:
- geo_lat, geo_lng - purpose not met (model never shipped), remove collection entirely. Replace with: coarse location (country-level) if needed for analytics.
- full_date_of_birth - replace with birth year only to determine is_adult boolean.

**Retention design**:
- profiles/wishlist_items: 30-day soft delete + automated purge job.
- events_warehouse: 90-day retention for raw events, then aggregate to pseudonymous analytics.
- Backups: 35-day retention but restore procedure must respect deletion lists.
- Search index: reindex job must filter deleted items immediately.
- Third parties: MailSync - implement suppression list; AdMetrics - remove identifiers.

**Automated deletion**:
- Daily job marks accounts deleted in primary DB.
- Weekly job syncs deletion list to MailSync suppression list.
- Daily job filters deleted items from search index.
- Restore procedures consult deletion list before restoring backups.

## DPIA-lite record

**Processing purpose**: Wishlist sharing and marketing sync via public wishlists and third-party integrations.

**Data categories**: Identifiers (email, display_name), Sensitive-special (full_date_of_birth), Profile/behavioral (wishlist_items, wishlist_notes).

**Necessity and proportionality**: Wishlist sharing requires display_name and wishlist_items; email is disproportionate for follower tracking. Marketing sync requires wishlist items but not full_date_of_birth.

**Risks to individuals**: Exposure of follower emails to wishlist owners, geo-location tracking via AdMetrics, retention of deleted data in backups/warehouse, re-identification through wishlist_notes containing PII.

**Mitigations**: Remove geo-location tracking, replace full_date_of_birth with birth year, implement suppression lists for MailSync, remove identifiers from AdMetrics, fix backup restore procedures, filter deleted items from search index immediately.

**Residual risk**: Wishlist_notes may still contain PII typed by users; follower email exposure in export path requires design change.

**Escalation**: Formal DPIA required due to large-scale processing of identifiers and sensitive data.

Owner sign-off: [ ] Pending

**Legal review required** for all compliance statements in this report.
