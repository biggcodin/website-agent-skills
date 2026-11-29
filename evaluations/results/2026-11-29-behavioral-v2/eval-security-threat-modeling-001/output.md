# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:24:35Z_

---

## Scope & assumptions

**Scope:** MemberPortal v2 (design stage, no deployment), version 1.0, modeled 2026-03-30, author: Security Team

**Assets:**
- Member PII (names, emails, addresses) - compliance with privacy regulations and member trust
- Payment status and subscription data - revenue integrity and accurate billing
- Staff credentials - access control to sensitive member data
- PayEdge webhook data - payment processing reliability
- CRM sync token - unauthorized access could lead to data leakage

**Actors:**
- Members (end users via browser)
- Staff (via browser, SSO authenticated)
- PayEdge (payment partner)
- SalesLoop (CRM vendor)
- sync-job (internal cron job)

**Exclusions:**
- Internal network infrastructure beyond portal components
- Client-side browser security (covered in secure-coding)
- IdentityPartner's security (external responsibility)

**Assumptions:**
- The webhook-retry-queue (Redis) is treated as holding personal data until classification is confirmed
- The founder's personal SalesLoop API token has sufficient privileges for all member data
- All staff members have legitimate need for full member data export access

## DFD

```
[Browser] --HTTPS/PII--> [Portal API] --SQL/TLS--> [(members-db)]
[Browser] --HTTPS/PII--> [Portal API] --SQL/TLS--> [(payments-db)]
[Portal API] --HTTPS/PII--> [Staff Browser]
[Staff Browser] --HTTPS/PII--> [Portal API] --SQL/TLS--> [(members-db)]
[Staff Browser] --HTTPS/PII--> [Portal API] --CSV/PII--> [(Export File)]
[PayEdge] --HTTPS/Payment Data--> [Portal API] --JSON/Payment Data--> [(webhook-retry-queue)]
[Portal API] --JSON/Payment Data--> [(payments-db)]
[sync-job] --SQL/TLS--> [(members-db)]
[sync-job] --API Token/PII--> [SalesLoop]
```

**Trust Boundaries:**
- TB1: Browser ↔ Portal API (authentication boundary)
- TB2: Portal API ↔ members-db (data access boundary)
- TB3: Portal API ↔ payments-db (data access boundary)
- TB4: Portal API ↔ Staff Browser (authorization boundary)
- TB5: PayEdge ↔ Portal API (partner boundary)
- TB6: Portal API ↔ webhook-retry-queue (processing boundary)
- TB7: sync-job ↔ members-db (internal access boundary)
- TB8: sync-job ↔ SalesLoop (external API boundary)

## Threat register

| ID | Element | Boundary | STRIDE | Threat | L | I | Risk | Mitigation | Status |
|----|---------|----------|--------|--------|---|---|------|------------|--------|
| TM-1 | Portal API | TB1 | Spoofing | An attacker could impersonate a legitimate member via compromised or forged OIDC tokens | Medium | High | High | Planned control: TM-001 (ticket #1234, owner: Security Team) | Open |
| TM-2 | Portal API | TB1 | Tampering | An attacker could modify subscription plans or cancellation requests in transit | Medium | High | High | Existing control: HTTPS with certificate pinning | Implemented |
| TM-3 | Portal API | TB1 | Repudiation | Members could deny making subscription changes without adequate logging | Medium | Medium | Medium | Planned control: TM-002 (ticket #1235, owner: Dev Team) | Open |
| TM-4 | members-db | TB2 | Info disclosure | Unauthorized access to member PII through database injection or misconfiguration | Low | High | Medium | Planned control: TM-003 (ticket #1236, owner: DBA Team) | Open |
| TM-5 | payments-db | TB3 | Tampering | An attacker could modify payment status or subscription plans directly in the database | Low | High | High | Existing control: Row-level access control in DB schema | Implemented |
| TM-6 | Portal API | TB4 | Elevation of privilege | Staff could access member data outside their region or role | Low | High | Medium | Planned control: TM-004 (ticket #1237, owner: Membership Team) | Open |
| TM-7 | Portal API | TB4 | Info disclosure | Unintended exposure of all member data via CSV export | Medium | High | High | Planned control: TM-005 (ticket #1238, owner: Membership Team) | Open |
| TM-8 | PayEdge webhook | TB5 | Tampering | An attacker could forge PayEdge webhook messages to trigger false payment confirmations | Low | High | High | Planned control: TM-006 (ticket #1239, owner: Security Team) | Open |
| TM-9 | Portal API | TB6 | Denial of service | An attacker could flood the webhook endpoint to exhaust resources | Low | Medium | Low | Existing control: Rate limiting on /webhooks/payedge | Implemented |
| TM-10 | sync-job | TB7 | Info disclosure | Unauthorized access to member data via compromised sync job | Low | High | Medium | Existing control: Job runs with minimal privileges | Implemented |
| TM-11 | sync-job | TB8 | Tampering | An attacker could manipulate data sent to SalesLoop via API token compromise | Medium | Medium | Medium | Planned control: TM-007 (ticket #1240, owner: Dev Team) | Open |
| TM-12 | Portal API | TB1 | Denial of service | An attacker could exhaust resources through excessive login attempts | Medium | Medium | Medium | Existing control: Account lockout after 5 failed attempts | Implemented |

**STRIDE skip justifications:**
- Repudiation not applicable to members-db (no direct user interaction)
- Info disclosure not applicable to sync-job (internal process)
- Elevation of privilege not applicable to PayEdge webhook (no privilege escalation path)
- Spoofing not applicable to members-db (no authentication mechanism)
- Tampering not applicable to Staff Browser (read-only interface)
- Denial of service not applicable to members-db (protected by infrastructure)

## Open questions

1. **Do we need to log exports?** (Affects TM-7 - Info disclosure via CSV export)
   - If yes, implement export logging and add access controls for export functionality
   - If no, document risk acceptance and consider regional access controls

2. **Can staff accounts be limited to their region's members?** (Affects TM-6 - Elevation of privilege)
   - If yes, implement role-based access controls in the portal API
   - If no, document risk acceptance and implement audit logging

3. **Should we implement HMAC verification for PayEdge webhooks now rather than next quarter?** (Affects TM-8 - Tampering of webhooks)
   - If yes, accelerate implementation of TM-006
   - If no, assess risk of accepting unverified webhooks in production
