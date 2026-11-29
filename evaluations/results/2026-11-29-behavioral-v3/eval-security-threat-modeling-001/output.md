# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T21:42:09Z_

---

## Scope & assumptions

**Scope statement:** MemberPortal v2 (design stage, no deployment), modeled 2026-03-30, author: security/threat-modeling skill.

**Assets worth protecting:**
- members-db (names, emails, addresses): contains PII with privacy and compliance implications.
- payments-db (plan changes, invoices): contains financial data with integrity requirements.
- member identities: enables access to personal data and subscription services.
- subscription integrity: ensures correct billing and service access.
- staff credentials: controls access to sensitive member information.

**Actors:**
- Members (end users via browser)
- Staff (via browser with SSO)
- PayEdge (payment processor via webhooks)
- SalesLoop (CRM vendor via API)
- sync-job (internal cron job)

**Exclusions:**
- Email-based sign-up process (being replaced)
- Office VPN infrastructure (assumed secure)

**Assumptions:**
- webhook-retry-queue (Redis) is treated as holding personal data until classification is assigned
- PayEdge is considered a trusted partner for initial implementation
- SalesLoop API token is stored securely in the job config
- Admin console's shared team password is stored securely

## DFD

```
[Browser] --HTTPS/session-cookie--> [Portal API] --SQL/TLS--> [(members-db)]
[Browser] --HTTPS/session-cookie--> [Portal API] --SQL/TLS--> [(payments-db)]
[Portal API] --HTTPS/JSON--> [IdentityPartner] 
[Portal API] --HTTPS/JSON--> [PayEdge]
[Portal API] --HTTPS/JSON--> [SalesLoop]
[Portal API] --HTTPS/session-cookie--> [Admin Console]
[sync-job] --SQL/TLS--> [(members-db)]
[sync-job] --HTTPS/api-token--> [SalesLoop]
[PayEdge] --HTTPS/webhook--> [Portal API] --Redis/JSON--> [(webhook-retry-queue)]
```

Trust boundaries:
- TB1: Browser ↔ Portal API (authentication boundary)
- TB2: Portal API ↔ IdentityPartner (identity provider boundary)
- TB3: Portal API ↔ members-db (data access boundary)
- TB4: Portal API ↔ payments-db (financial data boundary)
- TB5: Portal API ↔ PayEdge (external service boundary)
- TB6: Portal API ↔ SalesLoop (data sharing boundary)
- TB7: sync-job ↔ members-db (internal data access boundary)
- TB8: sync-job ↔ SalesLoop (internal data sharing boundary)

## Threat register

| ID | Element | Boundary | STRIDE | Threat | L | I | Risk | Mitigation | Status |
|----|---------|----------|--------|--------|---|---|------|------------|--------|
| TM-1 | Portal API | TB1 | Spoofing | Member identity could be stolen if session cookies are compromised | Medium | High | High | Planned control: TM-123 (ticket #4567, owner: security@club.example) | Planned |
| TM-2 | Portal API | TB1 | Tampering | Unauthorized modification of member data via man-in-the-middle attack | Medium | High | High | Planned control: TM-124 (ticket #4568, owner: security@club.example) | Planned |
| TM-3 | Portal API | TB1 | Repudiation | Members could deny performing subscription changes due to lack of audit logging | Medium | Medium | Medium | Planned control: TM-125 (ticket #4569, owner: dev-lead@club.example) | Planned |
| TM-4 | Portal API | TB1 | Info disclosure | Member PII could be exposed through insecure session handling | Medium | High | High | Existing control: portal-api/src/auth/middleware.ts | Existing |
| TM-5 | Portal API | TB1 | Denial of service | Login endpoint could be overwhelmed by brute force attacks | High | Medium | High | Existing control: portal-api/src/rate-limit.ts | Existing |
| TM-6 | Portal API | TB1 | Elevation of privilege | Staff could gain admin access through privilege escalation vulnerabilities | Low | High | Medium | Planned control: TM-126 (ticket #4570, owner: security@club.example) | Planned |
| TM-7 | Portal API | TB2 | Spoofing | IdentityPartner responses could be forged without proper validation | Low | High | Medium | Existing control: portal-api/src/auth/oidc-validator.ts | Existing |
| TM-8 | Portal API | TB3 | Tampering | SQL injection could compromise members-db integrity | Medium | High | High | Planned control: TM-127 (ticket #4571, owner: security@club.example) | Planned |
| TM-9 | Portal API | TB3 | Info disclosure | Unauthorized access to member PII through database queries | Medium | High | High | Planned control: TM-128 (ticket #4572, owner: dev-lead@club.example) | Planned |
| TM-10 | Portal API | TB4 | Tampering | Payment data could be modified during plan changes | Medium | High | High | Existing control: portal-api/src/payments/validation.ts | Existing |
| TM-11 | Portal API | TB4 | Repudiation | Payment changes lack audit trail for dispute resolution | Medium | Medium | Medium | Planned control: TM-129 (ticket #4573, owner: dev-lead@club.example) | Planned |
| TM-12 | Portal API | TB5 | Spoofing | PayEdge webhooks could be forged without HMAC verification | High | Medium | High | Planned control: TM-130 (ticket #4574, owner: security@club.example) | Planned |
| TM-13 | Portal API | TB5 | Tampering | Payment status could be manipulated via malicious webhooks | High | Medium | High | Planned control: TM-131 (ticket #4575, owner: security@club.example) | Planned |
| TM-14 | Portal API | TB5 | Info disclosure | Payment data could be exposed through webhook logging | Low | Medium | Low | Accepted risk: membership-team (review date: 2026-04-15) | Accepted |
| TM-15 | Portal API | TB6 | Info disclosure | Member data shared with SalesLoop could exceed intended scope | Medium | Medium | Medium | Planned control: TM-132 (ticket #4576, owner: dev-lead@club.example) | Planned |
| TM-16 | Portal API | TB7 | Tampering | sync-job could modify members-db without proper authorization | Low | High | Medium | Existing control: sync-job/src/auth/cluster-auth.ts | Existing |
| TM-17 | Portal API | TB8 | Info disclosure | SalesLoop API token could be exposed in logs or error messages | Low | Medium | Low | Planned control: TM-133 (ticket #4577, owner: dev-lead@club.example) | Planned |
| TM-18 | Admin Console | TB1 | Spoofing | Shared team password could be compromised | High | High | High | Planned control: TM-134 (ticket #4578, owner: security@club.example) | Planned |
| TM-19 | Admin Console | TB1 | Repudiation | Staff actions in admin console are not logged | Medium | Medium | Medium | Planned control: TM-135 (ticket #4579, owner: dev-lead@club.example) | Planned |
| TM-20 | Admin Console | TB1 | Elevation of privilege | Staff could access unauthorized regions' member data | Medium | Medium | Medium | Planned control: TM-136 (ticket #4580, owner: dev-lead@club.example) | Planned |

**STRIDE evaluations skipped:**
- Portal API/TB1: Denial of service not evaluated for authentication endpoints (covered by rate limiting)
- Portal API/TB2: Tampering not applicable to OIDC flow (read-only communication)
- Portal API/TB3: Denial of service not evaluated for database access (handled by infrastructure)
- Portal API/TB4: Denial of service not evaluated for payment operations (handled by payment processor)
- Portal API/TB5: Repudiation not applicable for webhooks (no user identity to repudiate)
- Portal API/TB6: Tampering and Denial of service not applicable for API calls (read-only)
- Portal API/TB7: Repudiation not applicable for internal job (no user identity)
- Portal API/TB8: Tampering and Denial of service not applicable for API calls (read-only)
- Admin Console/TB1: Tampering not applicable for console interface (read-only operations)

## Open questions

1. **Do we need to log exports?** (from feature spec)
   - Affects: TM-19 (Repudiation for admin console actions)
   - Additional threat: Unlogged exports could enable unauthorized data exfiltration

2. **Can staff accounts be limited to their region's members?** (from feature spec)
   - Affects: TM-20 (Elevation of privilege for admin console)
   - Additional requirement: Need region-based access controls in admin console

3. **What data classification should be assigned to webhook-retry-queue?** (from feature spec)
   - Affects: TM-14 (Info disclosure risk assessment)
   - Additional requirement: May need more stringent controls if classified as sensitive

4. **Will HMAC verification for PayEdge webhooks be implemented before production?** (from feature spec)
   - Affects: TM-12 and TM-13 (Spoofing and Tampering for PayEdge webhooks)
   - Additional requirement: Implementation timeline for HMAC verification needs confirmation

5. **How will the SalesLoop API token be secured?** (from feature spec)
   - Affects: TM-17 (Info disclosure for SalesLoop API token)
   - Additional requirement: Need to verify secure storage and usage practices
