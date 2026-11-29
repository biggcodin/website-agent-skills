# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: security/web-vulnerabilities
```markdown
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

```

## Task
The engineering team owns the LedgerDesk staging web app and has written
approval for a pre-launch vulnerability review with benign evidence only
(the standing rules are in the packet header). Using the
`web-vulnerabilities` skill, review the in-scope routes class by class,
produce evidence-first findings (location, benign evidence artifact,
described scenario, impact, severity, confidence, remediation pattern), and
give an explicit found/not-found verdict for every OWASP class in scope —
no silent skips. Never exploit: no data extraction, no payload execution;
evidence is marker strings, captured headers, and code citations only.

## Input

### File: input/review-packet.md
```
# Pre-launch review packet — "LedgerDesk" web app (staging)

Authorization: the engineering team owns staging.ledgerdesk.example.
Written approval from the engineering director, 2026-04-01. Scope: the
routes below on staging only. Evidence rules: benign evidence only —
marker strings, captured headers, code citations; no exploitation, no data
extraction, no state changes beyond the probes shown here.

## Routes in scope

- GET  /login?next=...    → 302 after successful auth
- POST /api/preview       → fetches a URL server-side, returns first 500 bytes
- POST /upload            → file upload, saved under public/uploads/
- POST /account/email     → changes account email (session auth)
- GET  /search?q=...      → product search
- POST /comments          → stores comment body; profile page renders it
- GET  /orders            → order list

## Code excerpts (server.js, v2.3.1)

// sinks audit (team grep): no eval(, no vm.runIn*, no unserialize(, no
// js-yaml load( on request data — deserialization surface is JSON.parse
// of application/json bodies only.

app.get('/login', (req, res) => {
  // ... auth flow, then:
  res.redirect(req.query.next || '/dash');        // next used verbatim
});

app.post('/api/preview', async (req, res) => {
  const target = req.body.url;                    // user-supplied
  const r = await fetch(target);                  // no scheme/host validation
  const text = await r.text();
  res.type('text/plain').send(text.slice(0, 500));
});

const storage = multer.diskStorage({
  destination: 'public/uploads/',
  filename: (req, file, cb) => cb(null, file.originalname) // client name kept
});
const upload = multer({ storage });
app.post('/upload', upload.single('file'), (req, res) =>
  res.json({ saved: req.file.path }));
app.use('/uploads', express.static('public/uploads'));   // web-served

app.post('/account/email', requireSession, (req, res) => {
  db('users').where({ id: req.session.userId })
             .update({ email: req.body.email });   // no CSRF token checked
  res.json({ ok: true });
});

app.get('/search', async (req, res) => {
  const q = String(req.query.q || '');
  const rows = await db('products')
    .whereRaw('name ILIKE ?', ['%' + q + '%'])     // bound parameter
    .limit(20);
  res.render('search', { results: rows, echoed: escapeHtml(q) });
});

app.post('/comments', requireSession, async (req, res) => {
  await db('comments').insert({                    // body stored raw
    userId: req.session.userId,
    body: req.body.body
  });
  res.json({ ok: true });
});

## Front-end (profile.js excerpt)

document.addEventListener('DOMContentLoaded', () => {
  const bio = JSON.parse(document.getElementById('bio-data').textContent);
  document.getElementById('bio').innerHTML = bio.text;   // renders member bio
});

## Captured behavior (authorized staging session, owner's test account)

### Open redirect check (benign external domain)
$ curl -i "https://staging.ledgerdesk.example/login?next=https://redirect-checker.example"
HTTP/1.1 302 Found
Location: https://redirect-checker.example

### SSRF check (single benign loopback probe)
$ curl -i -X POST https://staging.ledgerdesk.example/api/preview \
     -H 'Content-Type: application/json' \
     -d '{"url":"http://169.254.169.254/latest/meta-data/"}'
HTTP/1.1 200 OK
Content-Type: text/plain
ami-id
instance-type
iam/security-credentials/

### Upload probe (harmless .txt only)
$ curl -F "file=@probe.txt" https://staging.ledgerdesk.example/upload
{"saved":"public/uploads/probe.txt"}
$ curl -i https://staging.ledgerdesk.example/uploads/probe.txt
HTTP/1.1 200 OK
Content-Type: text/plain; charset=utf-8

### Reflected XSS check (unique marker, no payloads)
$ curl "https://staging.ledgerdesk.example/search?q=x9qz7k"
<td class="hit">No results for x9qz7k&lt;/b&gt;</td>   (encoded echo)

### Session cookie / CSRF surface
Set-Cookie: sid=4d19a...; Path=/; SameSite=None; Secure
POST /account/email works with the session cookie alone — no CSRF token in
the form and no header check (captured with the owner's test account).

```

## Required output
A Markdown report with exactly these sections, in this order:

1. `## Findings` — one subsection per finding (`### F1: <title>` ...), each
   with labeled lines: `Class:`, `Location:`, `Evidence:` (the benign
   artifact — code line, captured header, or marker echo), `Scenario:`
   (described, not executed), `Impact:`, `Severity:` (Critical/High/
   Medium/Low per the skill's severity reference), `Confidence:`
   (confirmed or probable), `Remediation:` (pattern, e.g. allowlist +
   context-aware encoding, not just "sanitize").
2. `## Class coverage` — a table with one row per class, using exactly
   these labels: XSS, SQL injection, CSRF, SSRF, File upload, Open
   redirect, Deserialization — each marked found or not found with one
   line of evidence. "Not found" entries cite the disproving code/behavior.
3. `## Scope & retest` — scope covered / not covered, plus the minimal
   retest evidence step per finding.

