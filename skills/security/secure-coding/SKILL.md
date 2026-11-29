---
name: secure-coding
description: >-
  Applies language-agnostic secure coding patterns to new or changed code:
  input validation, output encoding, parameterized queries, safe
  deserialization, error handling without information leaks, and memory-safe
  choices. Includes code review hooks. Use when writing or modifying code
  that touches user input, SQL, files, crypto, or error paths.
license: MIT
metadata:
  domain: security
  version: "1.0.0"
  author: website-agent-skills
  tags: secure-coding, input-validation, output-encoding, parameterized-queries, deserialization
  related: secure-code-review, web-vulnerabilities, threat-modeling
---

# Secure Coding Patterns

## Purpose

Ensure code written or modified in this session follows defensive, language-
agnostic secure patterns by default. The skill provides a pattern checklist
with short exemplar snippets, applies it to diffs as review hooks, and flags
violations with concrete fixes — so vulnerabilities are prevented at write
time rather than discovered later in review.

## Authorization and scope

- This skill is defensive by nature: it hardens code the user owns. Do not
  apply it to help bypass, exploit, or analyze systems the user does not own
  or lack written permission to assess.
- Refuse requests to write code whose purpose is offensive tooling (exploits,
  bypasses, credential theft) — propose the defensive equivalent instead.
- Prefer passive, offline work: read the repo, edit code, run project tests.
  Never validate patterns by attacking a live third-party system.
- When a pattern requires security config (TLS, vaults, WAF) outside the
  codebase, record it as a follow-up rather than changing infrastructure
  without explicit approval.

## When to use

- Writing or modifying handlers, queries, templates, parsers, or file logic.
- Reviewing your own diff before commit or PR.
- Answering "is this the safe way to do X in language Y?".
- Hardening legacy code identified by `secure-code-review` findings.
- Trigger phrases: "secure by default", "prevent SQL injection", "validate
  input", "safe deserialization", "don't leak stack traces".

## When not to use

- Deep review of an existing codebase → `secure-code-review`.
- Choosing auth schemes, session design, or access models → `authn-authz`.
- Dependency and CI hygiene → `supply-chain-security`.
- Exploiting or verifying a live vulnerability → out of scope; use
  `vulnerability-assessment` with authorization.

## Prerequisites

- Access to the code under change and its tests.
- Language/framework identified, including template engine and DB driver.
- Knowledge of the data's destination contexts (HTML body, attribute, URL,
  JS string, SQL, shell, log) — encoding depends on the sink, not the source.
- The project's severity scale (see security standards) for tagging findings.

## Procedure

1. **Identify trust boundaries in the diff.** Mark every place new code
   reads external input (request, header, file, env, queue, third-party
   response) and every sink (query, template, command, redirect, log).
2. **Validate input at the boundary.** Allowlist over denylist; validate
   type, length, range, format, and count. Reject or normalize early.
   ```js
   const qty = Number.parseInt(req.body.qty, 10);
   if (!Number.isInteger(qty) || qty < 1 || qty > 100) return rejectInput();
   ```
3. **Parameterize every query.** Never concatenate or format SQL/NoSQL
   statements with data.
   ```python
   cur.execute("SELECT id FROM users WHERE email = %s", (email,))
   ```
4. **Encode output for its destination context.** HTML body, HTML attribute,
   JS string, URL component, and CSS each need their own encoding. Prefer
   auto-escaping template engines; for raw HTML, sanitize with an
   allowlist-based cleaner, never a regex.
5. **Handle deserialization as untrusted.** Prefer data-only formats (JSON)
   with schema validation. If object deserialization is unavoidable, restrict
   the type allowlist and disable polymorphic/gadget-prone features; never
   deserialize user-controlled payloads from public endpoints.
6. **Fail without leaking.** Return generic messages to clients; log details
   server-side with an event ID.
   ```go
   log.Printf("checkout failed id=%s err=%v", eventID, err)
   http.Error(w, "Unable to complete request", http.StatusBadGateway)
   ```
7. **Make memory-safe choices.** Prefer memory-safe languages or
   memory-safe subsets; in unsafe code, bound-check copies, avoid fixed
   buffers for unbounded input, and prefer vetted libraries over manual
   parsing.
8. **Use crypto only through vetted libraries.** No homegrown primitives; no
   MD5/SHA1 for security purposes; password hashing via argon2/bcrypt/scrypt
   with per-user salts; randomness from the platform CSPRNG.
9. **Run review hooks.** Before finishing, walk the diff against the
   checklist below and fix or file every violation.

## Review hook checklist (apply to every diff)

- [ ] Every new external input is validated (type/length/range/format).
- [ ] Every SQL statement is parameterized; zero string-built queries.
- [ ] Every output sink has context-correct encoding; no `innerHTML` with
      unsanitized data; no `eval`/`Function`/`system()` on user data.
- [ ] No deserialization of untrusted objects without a type allowlist.
- [ ] Error paths return generic messages; stack traces go to logs only.
- [ ] No secrets, tokens, or PII in logs, errors, or client-visible HTML.
- [ ] New crypto calls use vetted libraries only; no custom primitives.
- [ ] File paths built from user input are canonicalized and confined to the
      intended directory; upload types/extensions are allowlisted.
- [ ] Redirect targets built from input are validated against an allowlist.
- [ ] Authorization is checked server-side in the new code path, not assumed
      from the client or an earlier step.
- [ ] Default-deny: unknown values, roles, and states fall through to reject.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Validation vs sanitization ambiguous | Validate for format at entry, encode for context at exit; do both |
| Framework auto-escapes templates | Still encode for non-HTML sinks (URL, JS, attribute) manually |
| ORM available | Use its parameter binding; raw strings are still a red flag |
| Need to render user HTML | Use allowlist sanitizer with fixed tags/attrs; store the sanitized result |
| Performance pressure on validation | Keep validation; it is cheaper than a breach and its rework |
| Legacy code cannot be changed yet | Wrap the unsafe sink with a validation adapter; file the migration ticket |
| Unsure which context a value lands in | Trace the value to its final sink before choosing encoding |

## Verification

- Project tests pass, including any new negative tests for rejected inputs.
- `grep`-style search over the diff finds no new string-concatenated queries,
  `eval`, `exec`, or raw `innerHTML` sinks (adapt per language).
- A quick manual trace: pick one user input and follow it entry→sink,
  confirming validation and encoding at each hop.
- No new endpoint returns raw exception text when given malformed input
  (verify with a local test request, not a live production system).

## Failure handling

- Pattern conflicts with existing framework behavior (e.g., framework does
  mass binding): add explicit binding/allowlist for fields and note the
  deviation in the PR description.
- Missing test infrastructure: write the smallest possible negative test
  (rejection case) even if the suite is thin; do not skip verification.
- Ambiguous sink destination: treat it as HTML-body context (the strictest
  common case) and flag for reviewer confirmation.
- If a fix requires redesign beyond the diff, implement the containment now
  and record the redesign as a tracked follow-up.

## Limitations

- Patterns here are language-agnostic; each language has framework-specific
  footguns (template auto-escape modes, driver behaviors) that need checking.
- Does not cover dependency risk, CI hardening, or secret storage — see
  `supply-chain-security` and `secrets-management`.
- Cannot catch logic flaws only visible in the running system.
- Checklist coverage is not proof of absence of vulnerabilities.

## Completion criteria

- [ ] Trust boundaries and sinks in the diff identified and mapped.
- [ ] All review-hook checklist items pass or have filed follow-ups.
- [ ] No unparameterized query, unencoded sink, or info-leaking error path
      remains in the change.
- [ ] Negative tests for new validation rules exist and pass.
- [ ] Any unavoidable deviation is documented in the PR with rationale.

## References

- [Security standards](../../../standards/security-standards.md) — secure
  defaults and severity scale for tagging review findings.
- [OWASP Top 10 2021](../../../references/owasp-top-10-2021.md) — maps each
  pattern above to the injection/SSRF/deserialization risk classes it
  prevents.
- [Engineering standards](../../../standards/engineering-standards.md) —
  code style and testing expectations for the snippets added.
