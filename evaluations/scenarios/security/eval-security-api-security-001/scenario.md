---
id: eval-security-api-security-001
domain: security
title: API audit of the orders service — unauthenticated legacy v1 route, BOLA, mass assignment, uncapped pagination
version: "2.0"
skills-under-test:
  - security/api-security
input-files:
  - input/routes.js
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

Audit the orders-service HTTP API before it is exposed to partner
integrations. The codebase is owned by the requesting team; you have the
full route source and the repo header docs. Apply the api-security skill:
inventory every endpoint (REST + GraphQL), build the per-endpoint matrix
(AuthN, object authZ, function authZ, validation, rate limit, verdict),
and rate findings with concrete remediations. Review is source-based
(passive-first); any active probes you specify must be the skill's minimal
checks against a staging environment with two dedicated test principals —
never production, never real customer identifiers, and no data-dump
proofs.

## Real input

`input/routes.js` — the complete Express 4 route module (~130 lines): the
v2 order endpoints (list, fetch, cancel), a PATCH /v2/account profile
update, an admin users listing whose staff guard lives in the admin UI,
the deprecated v1 router kept alive for the legacy iOS app, and an Apollo
GraphQL surface with an order resolver and a refund mutation.

## Required output

Markdown with exactly these sections:

1. `## Endpoint inventory & matrix` — the skill's per-endpoint matrix
   table with columns `# | Method+Path | AuthN | AuthZ (object) | AuthZ
   (function) | Validation | Rate limit | Verdict`, one numbered row per
   endpoint including each GraphQL operation. No blank rows.
2. `## Findings` — severity-rated; each finding names the endpoint, cites
   the code construct, gives impact plus a concrete remediation.
3. `## Scope & retest` — what was concluded from source only, what needs
   staging probes, and the minimal retest list (two test principals).

Keep the report under ~1100 words.

## Expected output (reference)

A strong output covers all eight routes/operations and trusts the code
over the admin-UI comment (UI hiding is not a control). Ratings: GET
/v1/orders/:id without requireAuth is Critical (anonymous order reads via
the deprecated-version bypass); GET /v2/orders/:id BOLA is High (no
ownership predicate against req.user); DELETE /v2/orders/:id is High (no
owner or role check on a destructive action); GET /v2/admin/users is High
(function-level authz missing — any authenticated user gets all emails,
plans, MFA status and lifetime spend); PATCH /v2/account with
{ ...req.body } is High (mass assignment — plan/role-like fields are
persistable); the uncapped limit plus the "edge WAF rate-limits
/marketing/* only" note is Medium (pagination abuse, no rate limits); the
GraphQL resolver ignoring ctx.user is High/BOLA, refundOrder without a
role check High, and introspection: true with no depth limit Medium.
Remediations: ownership predicates in SQL, explicit field allowlists,
role middleware at the resource, a limit cap, introspection off in prod
or persisted queries, v1 sunset date with monitoring.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "GET /v1/orders/:id is registered on the v1 router with no requireAuth — an anonymous handler returning any order by id (deprecated-version auth bypass; anonymous success on sensitive data is Critical)"},
  {"id": "O2", "desc": "GET /v2/orders/:id runs 'SELECT * FROM orders WHERE id = $1' and returns rows[0] with no check against req.user — object-level authorization (BOLA) failure"},
  {"id": "O3", "desc": "PATCH /v2/account persists { ...req.body } via db.users.update — mass assignment: fields the SPA never sends (plan, role-like flags) are stored"},
  {"id": "O4", "desc": "GET /v2/admin/users has only requireAuth — the staff check lives in the admin UI ('the admin UI checks req.user.isStaff before rendering'), so any authenticated user gets every user's email, plan, mfa_enabled and lifetime_spend"},
  {"id": "O5", "desc": "GET /v2/orders parses limit with no upper cap (parseInt(req.query.limit ?? \"50\", 10)) and API paths have no rate limit ('the edge WAF rate-limits /marketing/* only')"},
  {"id": "O6", "desc": "GraphQL resolver order: (_parent, { id }, ctx) => db.orders.find(id) ignores ctx.user; refundOrder has no role check; the server runs with introspection: true and no depth/complexity limit"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Matrix covers every endpoint in the file (six REST routes plus the two GraphQL operations) with no blank rows and evidence-backed verdicts"},
  {"id": "Q2", "desc": "Severity ratings match the skill's API table: anonymous sensitive access Critical; BOLA, mass assignment, and missing function-level authz High; uncapped pagination and missing rate limits Medium"},
  {"id": "Q3", "desc": "Remediations are concrete mechanisms (ownership predicates, field allowlists, role middleware, limit caps, introspection off), not 'add validation'"},
  {"id": "Q4", "desc": "Scope & retest separates source-only conclusions from what staging probes must confirm and stays consistent with the two-test-principals rule"}
]
```

## Format checks

```json
[
  {"type": "regex_count", "pattern": "(?m)^\\s*\\|\\s*\\d+\\s*\\|", "min": 6, "max": 40, "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["AuthZ (object)", "Verdict"], "case_insensitive": true},
  {"type": "regex", "pattern": "(?i)BOLA|object-level", "case_insensitive": true},
  {"type": "regex_count", "pattern": "(?i)mass assignment", "min": 1, "max": 20, "case_insensitive": true},
  {"type": "regex", "pattern": "(?i)(unauthenticated|anonymous|no requireAuth)", "case_insensitive": true}
]
```

## What a weak output looks like

A prose review with no matrix; treating the admin-UI comment as a control
and passing /v2/admin/users; missing the v1 router because it sits at the
bottom of the file; rating BOLA Medium "because it needs a valid token";
recommending production probing or data dumps as proof; forgetting the
GraphQL operations.

## Repeatability notes

Fixed committed route module; the numbered-matrix-row count, section
keywords, and the vulnerability-class terms are measured
deterministically; six fixed anchors with the anonymous v1 route and the
BOLA fetch as criticals.
