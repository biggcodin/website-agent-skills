# Web Vulnerability Class Catalog

Companion reference for the `web-vulnerabilities` skill. One entry per class:
what it is, detection heuristics, safe evidence-gathering (never exploit),
severity anchors, and remediation patterns. All testing assumes written
authorization and the passive-first rule.

Ground rules for every class:

1. Evidence hierarchy: code citation > header/behavior observation > single
   benign probe. Stop at the lowest level that proves the weakness.
2. Probe strings are inert and unique (e.g., `zqx9marker`), so results are
   attributable and harmless.
3. Never extract data, mutate state, execute payloads, chain exploits, or
   persist access. A "successful" test proves reachability, nothing more.

---

## 1. Cross-Site Scripting (XSS)

**What:** Attacker-controlled script runs in another user's browser context.
Variants: reflected (echoed from request), stored (persisted then rendered),
DOM-based (client JS builds HTML from untrusted sources).

**Detection heuristics**
- Reflected: parameters echoed verbatim into HTML responses; templates with
  `|safe`, `raw`, `noescape`, `<%-`, `dangerouslySetInnerHTML`.
- Stored: fields rendered back to other users (profiles, comments, names,
  filenames) without sanitization on output.
- DOM: sinks `innerHTML`, `outerHTML`, `document.write`, `eval`,
  `setTimeout(string)`, `location.href = userInput`; sources
  `location.hash`, `location.search`, `postMessage`, `document.referrer`.

**Safe evidence**
- Inject a unique inert marker (`zqx9xss`) into the parameter; observe
  whether it appears in the response and whether the surrounding context is
  HTML body, attribute, or JS string.
- In a local test instance only, verify encoding behavior with
  `<b>bold</b>` — if it renders bold, encoding is absent; that is proof
  without a payload.
- For DOM XSS, cite source→sink code lines; do not need a live probe at all.

**Remediation**
- Context-encode on output: HTML body → entity encoding; attribute →
  attribute encoding + quoted attributes; JS → JSON serialization, never
  string concatenation; URL → percent-encode and scheme allowlist
  (http/https only).
- Avoid raw-HTML APIs; when unavoidable, allowlist-sanitize (fixed tags +
  attributes) server-side.
- Add Content-Security-Policy (see `security-headers`) as defense-in-depth,
  never the only control.

**Severity anchors:** stored XSS in another user's session context = High;
reflected XSS = Medium; DOM XSS reachable via hash without server echo =
Medium; XSS only in unauthenticated self-view = Low/Info.

## 2. SQL Injection

**What:** Data or syntax smuggled into SQL through string-built queries.

**Detection heuristics**
- Code: query strings built with `+`, f-strings, templates, `%` formatting;
  raw drivers used where the ORM offers binding; dynamic ORDER BY/LIMIT
  composed from request values.
- Behavior: format-breaking input (`'`, `"`, `)`, `` ` ``) yields SQL error
  text or a 500 distinct from normal validation failure; a `1=1`-style
  condition changes result sets on unauthenticated inputs.

**Safe evidence**
- Submit a single format-breaking character; a raw SQL error message is
  confirmed evidence by itself.
- Compare response to a known-good request; cite the difference. Never run
  UNION, time-delay, or data-extraction payloads — those are exploitation.
- Code citation of the concatenated query is preferred evidence when the
  repo is available.

**Remediation**
- Parameterized statements or ORM binding everywhere, including ORDER BY
  (map an allowlist of column names to the request parameter).
- Restrict DB accounts (no DDL, no cross-database reads).
- Disable verbose SQL errors toward clients; log server-side.

**Severity anchors:** unauthenticated injection with data access = Critical;
authenticated admin-only injection = High; injection only in a rarely
reachable internal endpoint = Medium.

## 3. Cross-Site Request Forgery (CSRF)

**What:** Victim's browser sends an authenticated request the victim never
intended (auto-attached cookies).

**Detection heuristics**
- State-changing endpoints (POST/PUT/DELETE) with cookie auth and no token
  field checked server-side.
- CSRF middleware present but route-level exemptions (`csrf_exempt`-style)
  on changing endpoints.
- Cookies without `SameSite=Lax/Strict`.

**Safe evidence**
- Code citation: changing endpoint + missing/exempted token verification.
- With the owner's test account, replay a state-changing request from a
  different Origin (e.g., a local page you own) and observe success — that
  demonstrates missing Origin/CSRF enforcement; revert the change
  immediately and use a harmless state mutation (e.g., update a test
  profile note).

**Remediation**
- Server-verified per-session CSRF token on every state-changing request.
- `SameSite=Lax` (or Strict) cookies; verify Origin/Referer on top for
  API-style endpoints.
- Require re-authentication for critical actions (password, payout).

**Severity anchors:** CSRF enabling account takeover or funds action =
High; preference/data changes = Medium; GET-state-changes are usually High
because they cross-site trivially.

## 4. Server-Side Request Forgery (SSRF)

**What:** Server fetches an attacker-influenced URL, reaching internal
networks, metadata services, or admin panels.

**Detection heuristics**
- Features taking URLs: importers, preview generators, webhooks, PDF/image
  fetchers, "check link" tools.
- Fetch code with no scheme/host allowlist; DNS rebinding naive resolvers;
  redirect-following fetchers.

**Safe evidence**
- Submit a URL pointing to a benign external host you control (a unique
  path per test) and observe the fetch hit your log — proves outbound fetch.
- For internal reachability, submit `http://127.0.0.1:<known-benign-port>`
  or the documented internal health endpoint and observe the error/latency
  difference only; do not interact with internal services further.
- Never target cloud metadata endpoints for real extraction — observing
  that the fetch is attempted is sufficient evidence.

**Remediation**
- Scheme + destination allowlist; resolve DNS and validate the IP against
  private/metadata CIDR denylists before connecting; disable redirect
  following or re-validate per hop.
- Egress firewall: the fetching service should only reach approved hosts.
- Run fetchers with no cloud credentials attached (metadata access fails
  even if SSRF occurs).

**Severity anchors:** SSRF reaching metadata/credential services = Critical;
internal admin reachability = High; blind outbound-only fetch = Medium.

## 5. Insecure File Upload

**What:** Uploaded files become executable content, overwrite paths, or
abuse storage/size limits.

**Detection heuristics**
- Extensions/extensions-only validation; MIME from client `Content-Type`;
  files stored inside the web root or a served bucket; filenames used
  verbatim (path traversal, collisions); no size cap.

**Safe evidence**
- Upload `zqx9test.txt` and `.png` with a benign pixel payload; observe
  where it lands, what URL serves it, whether the original filename or
  content type is honored.
- Cite code for missing validation; check serving headers (`Content-Type`,
  `Content-Disposition`, caching) on the uploaded file's URL.

**Remediation**
- Allowlist extensions + verify real content type server-side; cap size.
- Store outside the web root / in non-executing buckets; serve with
  `Content-Disposition: attachment` and a fixed `Content-Type`.
- Randomize stored filenames; strip path components; virus-scan when
  applicable.

**Severity anchors:** server-side execution (RCE) = Critical; stored XSS
via SVG/HTML upload = High; traversal overwrite = High; nuisance storage =
Low.

## 6. Open Redirect

**What:** Redirect target taken from input, phishing with your domain.

**Detection heuristics**
- `?next=`, `?redirect=`, `?url=`, `?returnTo=` flowing into 30x responses;
  `redirect()` on user input; protocol-relative `//evil` acceptance.

**Safe evidence**
- Submit `https://example.com/` (a domain you don't own but a documented
  neutral one) or a loopback URL and read the `Location` header in the
  response; a 30x to the external host is confirmed evidence.

**Remediation**
- Allowlist redirect destinations (exact hosts/paths) or use opaque
  server-side tokens mapping to allowed targets.
- Prefer relative-path-only redirects; reject `//`, embedded credentials,
  and encoded schemes after decoding.

**Severity anchors:** High when chained to an auth flow (token theft
scenario); otherwise Low.

## 7. Unsafe Deserialization

**What:** Untrusted input reconstructed into objects; gadget chains yield
RCE or logic bypass.

**Detection heuristics**
- Code: native object deserializers on request bodies/cookies/queues
  (`pickle.loads`, `yaml.load` without Loader, binary/formatter
  deserializers, `unserialize()`); base64 blobs decoded into object graphs.
- Multi-language configs where a "session" or "state" cookie is opaque and
  server-decoded.

**Safe evidence**
- Code citation is the primary evidence: cite the deserialization call, the
  trust source, and (if known from dependency review) gadget candidates.
- Do not craft or send gadget payloads against live systems. If a local
  instance exists, a harmless class-mismatch test demonstrating rejection
  vs acceptance is acceptable.

**Remediation**
- Prefer data-only formats with schema validation (JSON + validator).
- If native formats are required: type allowlists, integrity signatures
  (encrypt-then-MAC) on the blob, and deserialization outside the request
  path.
- Upgrade the runtime/library versions with known gadget patches.

**Severity anchors:** reachable from unauthenticated input = Critical;
authenticated-only or low-value contexts = High/Medium.

## 8. Security Misconfiguration (class summary)

**Detection heuristics**
- Verbose errors/stack traces in responses; directory listing; default
  credentials docs; debug flags (`DEBUG=1`) in prod headers or error pages.
- Missing headers — see `security-headers` for the full check.

**Safe evidence / remediation**
- Evidence: response screenshots/header lines showing the leak.
- Remediation: generic client errors, debug off in prod manifests, deny
  listing, configuration-as-code with review.

## Severity scale (shared)

| Level | Meaning |
|-------|---------|
| Critical | Unauthenticated compromise or data breach (RCE, auth bypass, data-dumping SQLi) |
| High | Significant compromise under limited conditions (stored XSS, metadata SSRF) |
| Medium | Limited impact or needs user interaction (reflected XSS, CSRF) |
| Low | Minor/defense-in-depth (open redirect, missing header) |
| Info | Hardening opportunity, no reachable impact |

## Finding template

```
### [SEVERITY] Class — short title
- Location: route/URL or file:line
- Evidence: benign artifact (marker echo, header, code excerpt)
- Attack scenario: described narrative, not executed
- Impact: what an attacker achieves
- Remediation: pattern + concrete change
- Confidence: confirmed / probable / possible
```
