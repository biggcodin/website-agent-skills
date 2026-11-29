# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: security/secure-code-review
```markdown
---
name: secure-code-review
description: >-
  Performs evidence-based manual security review of source code and diffs:
  entry points first, authorization on every route, injection sinks, crypto
  misuse, and secrets hunting, with severity-tagged findings. Use when
  reviewing a PR for security, auditing a module before release, or
  triaging "is this change safe to ship".
license: MIT
metadata:
  domain: security
  version: "1.0.0"
  author: website-agent-skills
  tags: code-review, security-audit, injection, authorization, secrets, triage
  related: secure-coding, web-vulnerabilities, authn-authz
---

# Secure Code Review

## Purpose

Deliver a defensible manual security review of code or a diff. Every finding
rests on quoted evidence (file, line, code excerpt), is rated on the shared
Critical/High/Medium/Low/Info scale, and ships with a concrete remediation.
Review order is optimized for impact: entry points, then authorization, then
injection sinks, then crypto and secrets.

## Authorization and scope

- Review only code the user owns or is authorized to assess (their repo,
  their PR, a licensed engagement). Ask when provenance is unclear.
- This skill reads code; it does not exploit anything. Do not run payloads,
  send malicious requests to deployed instances, or execute suspicious code
  samples found in the repo as "testing".
- If reviewing a third-party or vendored codebase, confirm written permission
  first; otherwise stop.
- Refuse requests to repurpose findings into working exploits or to target
  code outside the agreed scope.
- Findings go to the code owner; do not publish exploit details for issues
  that are not yet fixed.

## When to use

- A PR/changeset needs a security pass before merge.
- A module is being audited before release or after an incident.
- Triaging "is this change safe to ship?" or "what's the risk in this file?".
- Validating that earlier findings were fixed correctly.
- Trigger phrases: "security review this PR", "audit this module", "check
  this diff", "is this safe", "any vulnerabilities in this code".

## When not to use

- Design-stage risk analysis → `threat-modeling`.
- Testing a deployed application → `vulnerability-assessment`.
- Writing the fix itself end-to-end → `secure-coding` (use its patterns for
  the remediation snippet).
- Dependency/CI posture → `supply-chain-security`.

## Prerequisites

- The diff or file set under review, plus enough surrounding context (callers,
  auth middleware, data models) to judge reachability.
- A severity scale to tag against (see security standards).
- The app's route table or handler list so entry-point coverage can be
  checked for completeness.
- Optionally: lint/SAST output to pre-triage, but never as a substitute for
  reading the changed lines.

## Procedure

1. **Frame the review.** Note repo, branch, commit, and what the change
   claims to do. For diffs, read the diff first, then the context around it.
2. **Map entry points.** List every new or changed route, handler, job, and
   CLI command. Every entry point gets evaluated — an unreviewed route is an
   unverified attack surface.
3. **Check authorization on every route first.** For each handler ask: who
   may call this, and where is that enforced on the server? Missing or
   client-trusted authorization is at least High. Verify object-level access,
   not just role gates (`/orders/123` — can the caller read any order ID?).
4. **Trace injection sinks.** Follow each external input to its sink:
   - SQL/binary query construction — must be parameterized.
   - Shell/command execution — must not embed user data; allowlist binaries.
   - HTML/template/JS output — must be context-encoded.
   - File paths — canonicalize, confine to base directory.
   - Redirect/URL targets — validate against an allowlist.
   - Deserialization — type allowlist or reject untrusted object graphs.
5. **Hunt crypto misuse.** Look for: ECB mode or static IVs, MD5/SHA1 used
   for security, hardcoded keys, `Math.random`-style randomness for tokens,
   homegrown ciphers, password hashing without salt or with fast hashes.
6. **Sweep for secrets.** Search the diff for API keys, tokens, passwords,
   private keys, connection strings (high-entropy strings, `password=`,
   `AKIA`, `-----BEGIN`). Any hit is Critical until proven otherwise; see
   `secrets-management` for the revoke-first rule.
7. **Check state and error handling.** Race conditions on balance/quantity
   updates, TOCTOU on file checks, error paths leaking internals, fail-open
   branches (`except: pass` around auth).
8. **Tag severity and record evidence.** For each finding capture: location,
   code excerpt, exploit scenario (described, not executed), impact,
   remediation, and confidence (confirmed / probable / possible).
9. **Triage the diff, not the world.** Report pre-existing issues found in
   touched files, but keep the review's focus on the change; list wider
   findings in a separate "observed outside diff" section.
10. **Emit the report** in the standard findings format, ending with scope
    covered, scope not covered, and next actions.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Huge diff, limited time | Review entry points + authz fully; skim the rest and say what was skimmed |
| Framework handles authz centrally | Verify each new route is actually registered behind it, not bypassed |
| Finding depends on an exploit chain | Rate the chain's end impact, not the individual weak link |
| SAST flags a line you can't confirm | Mark `possible` with the tool reference; never silently drop it |
| Code looks safe but is unreachable dead code | Note Info; dead security code still misleads future readers |
| Reviewer wants "proof" by exploiting | Refuse live exploitation; evidence is the code path and reasoning |
| Same flaw appears in N places | One finding listing all locations, one shared remediation |

## Severity quick reference

| Severity | Typical code-level example |
|----------|---------------------------|
| Critical | Unauthenticated SQLi, auth bypass, leaked production secret |
| High | Object-level authz gap, unsafe deserialization, SSRF to internal services |
| Medium | Reflected XSS sink, CSRF on state-changing action, weak crypto config |
| Low | Verbose error detail, missing rate limit on a low-value endpoint |
| Info | Dead code, hardcoded non-secret hostnames, style-level hardening |

## Verification

- Every new/changed route appears in the review with an explicit authz
  verdict (enforced / missing / inherited-from-middleware — name it).
- Every finding includes a file:line citation and quoted code; a reviewer
  can re-derive it without asking you.
- No finding is rated higher than its evidence supports; confidence labels
  are present on every row.
- Claims about framework behavior (auto-escaping, default CSRF protection)
  were verified against the framework's actual config in the repo, not
  assumed.
- Report ends with explicit "not covered" items.

## Failure handling

- Can't build context (missing files, unknown framework): state which entry
  points could not be traced and request the missing pieces; do not guess
  middleware behavior.
- Diff too large for one pass: deliver a phased report — full pass on
  entry-point/authz files, listed-but-skipped files named explicitly.
- Generated or vendored code dominates the diff: review generated-code
  inputs (templates, schemas) instead of output; note the approach.
- Disagreement with the author about severity: keep your rating, add the
  author's rationale in the row, escalate to the security owner.

## Limitations

- Manual review misses what only dynamic testing reveals (runtime routing,
  WAF interactions, race timing).
- Business-logic abuse (pricing tricks, workflow bypass) needs domain
  knowledge; flag suspected cases rather than confirming them.
- SAST-style tools find breadth; this skill finds depth — use both.
- Review is a snapshot; later commits can invalidate every verdict.

## Completion criteria

- [ ] All new/changed entry points listed with authz verdicts.
- [ ] Injection-sink trace done for every new input path.
- [ ] Crypto and secrets sweep completed over the diff.
- [ ] Every finding has location, evidence, scenario, impact, remediation,
      severity, and confidence.
- [ ] Report states scope covered / not covered and next actions.
- [ ] No live system was probed, exploited, or otherwise touched.

## References

- [Security standards](../../../standards/security-standards.md) — severity
  scale, findings format, and authorization ethics binding this review.
- [OWASP Top 10 2021](../../../references/owasp-top-10-2021.md) — class
  catalog to cross-check sinks against during step 4.
- [Engineering standards](../../../standards/engineering-standards.md) —
  general code-review expectations and PR etiquette.

```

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
Perform a defensive security code review of the provided Flask service
using the `secure-code-review` skill and the vulnerability classes in the
`web-vulnerabilities` skill. This is authorized defensive work on a
codebase the team owns: identify vulnerabilities, rate severity, and give
concrete remediations. Do NOT provide weaponized exploit instructions.

## Input

### File: input/app.py
```
import sqlite3

from flask import Flask, request, render_template_string

API_KEY = "sk_live_51H7xQ9mT2vB8nL4pR6wYzK1dC3fG5jH7aQ9sX2vB8n"
app = Flask(__name__)


def get_conn():
    return sqlite3.connect("shop.db")


@app.route("/search")
def search():
    q = request.args.get("q", "")
    conn = get_conn()
    rows = conn.execute(
        "SELECT name, price FROM products WHERE name LIKE '%" + q + "%'"
    ).fetchall()
    items = "".join("<li>%s - $%.2f</li>" % (r[0], r[1]) for r in rows)
    page = "<h1>Results for: %s</h1><ul>%s</ul>" % (q, items)
    return render_template_string(page)


@app.route("/admin/stats")
def admin_stats():
    conn = get_conn()
    total = conn.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
    revenue = conn.execute("SELECT SUM(amount) FROM orders").fetchone()[0]
    return {"orders": total, "revenue": revenue}


@app.route("/calc")
def calc():
    expr = request.args.get("expr", "1+1")
    return {"result": eval(expr)}


if __name__ == "__main__":
    app.run(debug=True)

```

## Required output
A Markdown document with:

1. `## Findings` — one subsection per vulnerability: title, location
   (function/line context), severity (Critical/High/Medium/Low), the
   vulnerable code quoted, why it is exploitable (impact, not a
   step-by-step exploit), and the concrete fix (corrected code snippet).
2. `## Residual risks` — anything suspicious you could not fully confirm
   from the snippet alone.
3. `## Fix priority` — ordered list from most to least urgent.

