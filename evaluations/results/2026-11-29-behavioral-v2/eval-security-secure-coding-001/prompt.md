# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: security/secure-coding
```markdown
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

```

## Task
EPIC-204 hardening: the profile handler below must be fixed before the
2025-10 release. The code is owned by the requesting team. Apply the
secure-coding skill's patterns while rewriting the file: identify the
trust boundaries and sinks, validate at the boundary, parameterize every
query, encode output for its destination context, treat deserialization
as untrusted, fail without leaking, confine file paths, allowlist
redirect targets, and keep PII out of logs. Deliver the hardened file,
the mapping of each fix to its pattern, negative tests for the new
validation rules, and the review-hook checklist walk.

## Input

### File: input/profile_handler.py
```
"""profile_handler.py — profile service MVP (bio editor + avatar upload).

Routes are mounted under /profile by the app factory. The `state` cookie
is a base64 pickle produced by the legacy SPA. Hardening target: release
2025-10 (EPIC-204). The bio length limit (500 chars) is currently
enforced by the SPA only.
"""
import base64
import os
import pickle
import traceback

from flask import jsonify, redirect, request

UPLOAD_ROOT = "/var/uploads/avatars"
MAX_BIO_CHARS = 500
ALLOWED_IMAGE_TYPES = ("image/png", "image/jpeg")

_db = None  # injected by the app factory


def get_db():
    return _db


def register_routes(app):
    @app.post("/profile/<int:user_id>/bio")
    def update_bio(user_id):
        """Save the user's bio (the SPA caps it at 500 chars)."""
        bio = request.form["bio"]
        cur = get_db().cursor()
        cur.execute(
            "UPDATE profiles SET bio = '%s' WHERE id = %d" % (bio, user_id)
        )
        get_db().commit()
        app.logger.info(
            "bio updated user_id=%s email=%s state=%s",
            user_id,
            request.form.get("email"),
            request.cookies.get("state"),
        )
        return jsonify(ok=True)

    @app.post("/profile/avatar")
    def upload_avatar():
        f = request.files["file"]
        filename = f.filename  # name exactly as sent by the browser
        path = UPLOAD_ROOT + "/" + filename
        f.save(path)
        return jsonify(path=path)

    @app.get("/profile/page/<int:user_id>")
    def profile_page(user_id):
        cur = get_db().cursor()
        cur.execute("SELECT bio FROM profiles WHERE id = %s", (user_id,))
        row = cur.fetchone()
        bio = row["bio"] if row else ""
        return "<div class='bio'>" + bio + "</div>"

    @app.get("/profile/state")
    def read_state():
        state = pickle.loads(base64.b64decode(request.cookies["state"]))
        return jsonify(state)

    @app.post("/profile/done")
    def after_update():
        """Send the user back where they started (SPA passes next=...)."""
        return redirect(request.form["next"])

    @app.errorhandler(Exception)
    def on_error(e):
        return jsonify(error=str(e), trace=traceback.format_exc()), 500

```

## Required output
Markdown with exactly these sections:

1. `## Hardened code` — the complete replacement file in one Python code
   block (same routes and behavior, hardened; keep the module docstring).
2. `## Pattern mapping` — one row per fixed construct: the original
   construct (short quote) and the pattern applied (boundary validation,
   parameterized query, canonicalized path confined to UPLOAD_ROOT,
   enforced upload-type allowlist, HTML-body encoding, JSON + schema
   replacing pickle, redirect allowlist, generic error with server-side
   event ID, no PII in logs).
3. `## Negative tests` — at least five named rejection tests, each with
   the expected behavior (e.g., traversal filename returns 400).
4. `## Review hook checklist` — every checklist item marked fixed or N-A
   with a one-line justification.

Keep the code block and the report together under ~1500 tokens.

