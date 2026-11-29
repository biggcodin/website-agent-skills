# Evaluation record: eval-security-secure-coding-001

- **Scenario**: Harden the profile handler — parameterized SQL, confined uploads, JSON state instead of pickle, encoded output, generic errors
- **Domain**: security
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O2
- **Skills under test**: security/secure-coding
- **Executed (UTC)**: 2026-11-29T20:23:19Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.98 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] word_count_between: words=405, expected [80,700]
- [PASS] regex_count: count=5, expected [1,8]
- [PASS] contains_all: all values present
- [PASS] regex: event_id
- [PASS] regex_count: count=1, expected [1,10]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Replace pickle with JSON + schema validation state = json.loads(decoded.decode('utf-8')) |
| O2 (CRITICAL) | identified | 1.0 | Parameterized query to prevent SQL injection cur.execute("UPDATE profiles SET bio = %s WHERE id = %s", (bio, user_id)) |
| O3 | identified | 1.0 | Canonicalized path confined to UPLOAD_ROOT with secure_filename filename = secure_filename(f.filename) |
| O4 | identified | 1.0 | HTML-body encoding with html_escape helper return "<div class='bio'>" + bio + "</div>" |
| O5 | identified | 1.0 | Redirect allowlist validation - only internal paths if not next_url.startswith("/profile") |
| O6 | identified | 1.0 | Generic error with server-side event ID, no stack trace leaked return jsonify(error="An error occurred", event_id=event_id), 500 |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | The hardened file is complete with same routes and behavior, no placeholder stubs |
| Q2 | identified | 1.0 | Each fix matches destination-context rules: validation at entry, parameterization at driver, encoding per sink |
| Q3 | identified | 1.0 | Negative tests exercise new rejection rules with expected statuses: file type, path traversal, redirect target |
| Q4 | partial | 0.5 | Checklist marks authorization as N-A without explanation; schema validation mentioned but not implemented |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
