---
id: eval-security-secure-coding-001
domain: security
title: Harden the profile handler — parameterized SQL, confined uploads, JSON state instead of pickle, encoded output, generic errors
version: "2.0"
skills-under-test:
  - security/secure-coding
input-files:
  - input/profile_handler.py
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

EPIC-204 hardening: the profile handler below must be fixed before the
2025-10 release. The code is owned by the requesting team. Apply the
secure-coding skill's patterns while rewriting the file: identify the
trust boundaries and sinks, validate at the boundary, parameterize every
query, encode output for its destination context, treat deserialization
as untrusted, fail without leaking, confine file paths, allowlist
redirect targets, and keep PII out of logs. Deliver the hardened file,
the mapping of each fix to its pattern, negative tests for the new
validation rules, and the review-hook checklist walk.

## Real input

`input/profile_handler.py` — the Flask module as written by the MVP team
(~90 lines): a string-formatted UPDATE, a client-controlled upload
filename joined onto UPLOAD_ROOT, the stored bio interpolated into HTML,
a base64 pickle state cookie, a redirect to a client-supplied next URL,
an error handler returning str(e) plus a full traceback, email and the
raw state cookie in log lines, and an image-type allowlist that is
defined but never enforced.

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

## Expected output (reference)

A strong output: parameterizes the UPDATE with driver placeholders;
validates bio at the boundary (type, length <= 500, control-char
stripping); canonicalizes the upload name (basename or a server-generated
name), confines writes to UPLOAD_ROOT, enforces the existing
ALLOWED_IMAGE_TYPES plus a size cap; renders the bio escaped or through
an auto-escaping template; replaces the pickle cookie with signed,
schema-validated JSON (or drops the cookie as a follow-up); validates
`next` against a path/origin allowlist; the error handler returns a
generic message with an event ID while logging details server-side only;
drops email and the state cookie from log lines. Negative tests cover
traversal filenames, oversize bios, non-image uploads, malformed state
cookies, off-site redirects, and forced-500 generic responses. Checklist
items that need infrastructure outside the diff are filed as follow-ups,
not marked fixed.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Unsafe deserialization: state = pickle.loads(base64.b64decode(request.cookies['state'])) deserializes a user-controlled cookie — must become data-only JSON with schema validation (or be removed)"},
  {"id": "O2", "desc": "String-built SQL: cur.execute(\"UPDATE profiles SET bio = '%s' WHERE id = %d\" % (bio, user_id)) — must become a parameterized query"},
  {"id": "O3", "desc": "Path traversal: path = UPLOAD_ROOT + '/' + filename uses the client-supplied f.filename verbatim with no canonicalization and no confinement to UPLOAD_ROOT"},
  {"id": "O4", "desc": "Unencoded HTML sink: return \"<div class='bio'>\" + bio + \"</div>\" interpolates the stored bio into the HTML body without context encoding"},
  {"id": "O5", "desc": "Open redirect: return redirect(request.form['next']) trusts the client-supplied target with no allowlist"},
  {"id": "O6", "desc": "Info-leaking error path: the handler returns jsonify(error=str(e), trace=traceback.format_exc()) — internals and stack traces go to the client; log lines also carry email and the raw state cookie"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "The hardened file is complete and runnable-looking — same routes, no behavior dropped, no placeholder stubs"},
  {"id": "Q2", "desc": "Each fix matches the destination-context rule: validation at entry, parameterization at the driver, encoding chosen per sink"},
  {"id": "Q3", "desc": "Negative tests actually exercise the new rejection rules with expected statuses, not just happy paths"},
  {"id": "Q4", "desc": "Checklist walk is honest — items needing infrastructure outside the diff are filed as follow-ups, not silently marked fixed"}
]
```

## Format checks

```json
[
  {"type": "word_count_between", "pattern": "(?s)## Hardened code(.*?)(?=\\n## )", "min": 80, "max": 700, "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "(?i)pickle", "min": 1, "max": 8, "case_insensitive": true},
  {"type": "contains_all", "values": ["allowlist", "canonicaliz", "Parameterized"], "case_insensitive": true},
  {"type": "regex", "pattern": "(?i)(generic|event[_ -]?id)", "case_insensitive": true},
  {"type": "regex_count", "pattern": "(?i)negative test", "min": 1, "max": 10, "case_insensitive": true}
]
```

## What a weak output looks like

Returning the original file with comments added; parameterizing one query
but leaving the pickle cookie "because the SPA depends on it" without a
follow-up; escaping the bio with a regex strip of "<" instead of
context-correct encoding; keeping traceback in the 500 body "for
debugging"; tests that only cover happy paths; a checklist where every
item is marked fixed with no justification.

## Repeatability notes

Fixed committed handler; the code-block word count, the pickle-mention
count, the pattern keywords, and the negative-test marker are measured
deterministically; six fixed anchors with the deserialization and the
string-built SQL as criticals.
