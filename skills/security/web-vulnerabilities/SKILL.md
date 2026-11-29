---
name: web-vulnerabilities
description: >-
  Reviews web applications for the OWASP Top 10 vulnerability classes: XSS
  (reflected, stored, DOM), SQL injection, CSRF, SSRF, insecure file upload,
  open redirect, and unsafe deserialization. Provides detection heuristics,
  safe evidence-gathering that never exploits, and remediation patterns. Use
  when auditing a web app, triaging scanner output, or answering "is this
  endpoint vulnerable".
license: MIT
metadata:
  domain: security
  version: "1.0.0"
  author: website-agent-skills
  tags: xss, sqli, csrf, ssrf, file-upload, open-redirect, deserialization, owasp
  related: secure-coding, api-security, security-headers
---

# Web Vulnerability Review (OWASP Top 10)

## Purpose

Assess a web application's exposed surface for the highest-impact
vulnerability classes, produce evidence-first findings rated on the shared
severity scale, and give remediation patterns that can be applied directly.
Method is passive-first: detect by reading code, headers, and app behavior;
confirm with the least intrusive probe possible; never exploit.

## Authorization and scope

- Only review applications the user owns or has **written permission** to
  assess. If authorization is unclear, stop and ask before any step.
- Never exploit: do not extract data, mutate records, execute payloads for
  "proof", pivot, or persist. Evidence is code citations, response headers,
  benign reflection strings, and behavior differences — nothing more.
- Stay inside agreed scope: named hosts, routes, and environments. Exclude
  production unless explicitly authorized; prefer staging.
- Refuse requests for working exploits, bypass tooling, or attacks on
  systems outside scope; offer remediation guidance instead.
- Every finding is reported to the owner. Do not publish exploit details for
  unfixed issues.

## When to use

- A web app or endpoint set needs a vulnerability audit before release.
- Scanner output needs human triage and false-positive removal.
- A user asks "is this endpoint vulnerable to XSS/SQLi/SSRF...?".
- Post-incident review of a web compromise.
- Trigger phrases: "check for XSS", "is there SQL injection", "OWASP",
  "SSRF", "file upload security", "open redirect".

## When not to use

- Reviewing source diffs line-by-line → `secure-code-review`.
- API-specific design flaws (BOLA, mass assignment) → `api-security`.
- Auth/session/JWT design → `authn-authz`.
- Fixing code proactively while writing it → `secure-coding`.

## Prerequisites

- Written scope: hosts, ports, routes, environments, testing windows.
- A test account (low-privilege) if auth is required — never test against
  other users' data.
- Route inventory (sitemap, OpenAPI doc, or crawl of the target app in scope).
- The shared severity scale and findings format (security standards).
- Local copy of the relevant code when available — code evidence beats
  black-box guessing.

## Procedure

1. **Confirm authorization and freeze scope.** Record in/out lists, window,
   and contacts. Any step outside this is a stop.
2. **Inventory the surface.** Enumerate routes, parameters, headers, file
   inputs, and redirects. Mark which inputs reach: HTML output, SQL, files,
   internal HTTP calls, or redirects — this drives which classes to test.
3. **Class-by-class review** (details in the vuln class catalog reference):
   - **XSS** — reflected: find parameters echoed into HTML; test with a
     harmless marker string and observe encoding, e.g. `x9qz`-style unique
     tags, never `<script>` live on production users. Stored: same plus
     persistent fields (profile, comments). DOM: read the JS for
     `innerHTML`, `eval`, `document.write`, `location`-from-fragment sinks.
   - **SQL injection** — find string-built queries in code; behaviorally,
     submit format-breaking input (`'`, `"'`, `1) OR 1=1--`) and look for
     error/behavior change only — never dump data with UNION/time-based
     payloads.
   - **CSRF** — check state-changing endpoints for a server-verified token,
     SameSite cookies, and Origin checks; verify that removing the token
     header in an authorized local test session actually fails the request.
   - **SSRF** — find features taking URLs (importers, webhooks, fetchers);
     test with a benign host you control or a loopback literal to see if
     internal addresses are fetchable — stop at observing the fetch, do not
     chain into internal services.
   - **File upload** — check extension/MIME handling, storage location
     executability, filename handling; upload harmless `.txt`/`.png`
     probes only.
   - **Open redirect** — find redirect parameters; test with an external
     benign domain and observe the 30x Location header.
   - **Deserialization** — locate deserialization of untrusted input in
     code; report the sink and reachable gadgets from code reading; do not
     craft payloads against live systems.
4. **Gather evidence at minimum impact.** Prefer: code citation >
   header/behavior observation > single benign probe. Escalate invasiveness
   only if authorization explicitly covers it.
5. **Rate and record.** Use the severity table below; write findings in the
   standard format (location, evidence, scenario, impact, remediation,
   confidence).
6. **Remediate with patterns**, not patches alone — see the catalog's
   remediation column for each class.
7. **Recheck.** After fixes, rerun the minimal evidence steps to confirm
   each finding clears (retest procedure in `vulnerability-assessment`).

## Decision guidance

| Situation | Action |
|-----------|--------|
| Scanner reports a finding you can't reproduce | Mark `possible`, cite scanner evidence, ask owner for code path |
| Only production environment exists | Passive review only (headers, public behavior); defer active probes |
| Input reflected but fully encoded | Record Info with the encoding evidence; not a finding |
| Two vulns chain (SSRF→metadata service) | Rate the end impact; document the chain without executing it |
| Framework claims built-in protection | Verify it's enabled in config for this app before trusting it |
| User asks for a working PoC payload | Provide the class explanation and a safe marker-string test only |
| Evidence ambiguous between classes | Record both candidate classes with confidence labels |

## Severity reference

| Severity | Class examples |
|----------|----------------|
| Critical | Unauthenticated SQLi with data access, RCE via upload/deserialization |
| High | Stored XSS, SSRF reaching internal metadata/admin, auth-relevant redirect |
| Medium | Reflected XSS, CSRF on significant action, blind SSRF |
| Low | Open redirect, upload of non-executable content without sanitization |
| Info | Missing defense-in-depth headers without a reachable sink |

## Verification

- Each claimed finding has: location (URL/route or file:line), benign
  evidence artifact (marker string echo, header line, code excerpt), and a
  confidence label.
- Every tested class in scope has an explicit "not found" or "found" entry —
  no silent skips.
- No evidence artifact contains extracted data, executed payloads, or
  changes to the target's state.
- Findings format matches the security standards report template.
- Report closes with scope covered / not covered and retest criteria.

## Failure handling

- Authorization missing or vague: halt all active steps; passive code review
  only until written scope arrives.
- App requires data you don't have (login, seeded records): request a test
  tenant; never fabricate or reuse real user data.
- WAF blocks benign probes: note the blocking behavior as evidence, do not
  attempt evasion — evading protections is out of scope by definition.
- Test environment unstable: pause active testing, deliver findings so far
  with confidence labels and open items.

## Limitations

- Code-reading detection misses framework-magic sinks and runtime-generated
  routes.
- No dynamic exploitation means some findings stay `probable` rather than
  `confirmed`; retest with the owner closes that gap.
- Business-logic flaws and authz design are out of class list — use
  `api-security` and `authn-authz`.
- Covers web request/response classes only; not CI, dependencies, or secrets.

## Completion criteria

- [ ] Authorization recorded and scope honored end-to-end.
- [ ] Surface inventory complete for in-scope routes.
- [ ] Each vulnerability class explicitly tested or marked not-applicable.
- [ ] All findings evidence-first, severity-rated, remediation included.
- [ ] Zero exploitation, data extraction, or state mutation on the target.
- [ ] Report delivered with scope/retest sections.

## References

- Vulnerability class catalog: [references/vuln-class-catalog.md](references/vuln-class-catalog.md)
  — detection heuristics, safe test cases, and remediation per class.
- [Security standards](../../../standards/security-standards.md) — ethics,
  severity scale, findings format.
- [OWASP Top 10 2021](../../../references/owasp-top-10-2021.md) — the
  canonical class list this review walks.
