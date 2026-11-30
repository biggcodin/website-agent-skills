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
  version: "1.1.0"
  author: website-agent-skills
  tags: code-review, security-audit, injection, authorization, secrets, triage, false-positive-verification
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
   Before finalizing, restate every finding's claim in one sentence —
   the flaw, the trigger condition, and who can reach it. If you cannot
   state the trigger and the reachability path from evidence in the
   code, downgrade to `possible` and name exactly what evidence would
   confirm it; a severity you cannot trace to a reachable trigger is a
   guess, and guesses erode the review's credibility.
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
- [Finding schema](../../../schemas/security-finding.schema.json) —
  machine-readable finding contract for structured export and tracker
  handoff.

## Method provenance

Claim-restatement-before-severity method re-expressed (no text reused) from
trailofbits/skills `plugins/fp-check` (CC-BY-SA-4.0, commit 149d7b21); see
docs/upstream-traceability.md.
