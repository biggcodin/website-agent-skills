---
name: secrets-management
description: >-
  Manages secret hygiene end to end: inventories secrets in code and CI,
  runs scanner-based detection (gitleaks/trufflehog concepts), defines the
  storage hierarchy (env vars vs vault), procedures for rotation, CI/CD
  secret hygiene, and the revoke-first incident response when a secret
  leaks. Use when handling credentials, API keys, tokens, or responding to
  a leaked secret.
license: MIT
metadata:
  domain: security
  version: "1.1.0"
  author: website-agent-skills
  tags: secrets, credentials, rotation, vault, gitleaks, ci-cd, leak-response, redaction
  related: supply-chain-security, secure-coding, authn-authz
---

# Secrets Management

## Purpose

Keep credentials, keys, and tokens out of source code and logs, stored at
the right tier, rotated on schedule, and — when one leaks — revoked before
anything else. Delivers: a secret inventory, scanner setup and triage
procedure, storage-tier decisions, rotation runbooks, and the leak
playbook.

## Authorization and scope

- Handle secrets only for systems the user owns or is authorized to
  administer. Never use discovered credentials to access systems outside
  the user's explicit ownership — finding a key does not grant permission
  to use it.
- If a review surfaces credentials for third-party services the user does
  not control, report only; do not verify them by calling the provider
  (that is unauthorized access even if "just to check validity").
- Refuse requests to dump, exfiltrate, or repurpose secrets for any use
  other than securing the owner's systems.
- In a leak incident: the user's own leaked key may be tested minimally
  (one authenticated call to a benign endpoint) to confirm exposure window
  only with explicit owner approval.
- Mask secret values in all outputs: show name, location, and last-4
  characters at most.

## When to use

- Adding, moving, or rotating credentials for a service.
- Repo audit: "are any secrets committed?".
- CI/CD setup review for secret hygiene.
- Incident: a secret appeared in a commit, log, issue, or chat message.
- Trigger phrases: "secrets", "API key in code", "rotate credentials",
  "vault", "gitleaks", "key leaked".

## When not to use

- Choosing password hashing / login design → `authn-authz`.
- Dependency and pipeline hardening beyond secrets → `supply-chain-security`.
- Storing user passwords (those are hashes, not retrievable secrets) →
  `authn-authz`.

## Prerequisites

- Repo access plus git history access (scan needs full history).
- List of credential providers in use (cloud, payment, mail, auth).
- CI configuration files and, if applicable, org-level secret store access.
- For incidents: authority to rotate (revoke + reissue) each affected
  credential, or a contact who can.

## Procedure

1. **Build the secret inventory.** Enumerate every credential class the
   system uses: cloud keys, DB credentials, third-party API keys, signing
   keys, TLS keys, service tokens, webhooks secrets, OAuth client secrets.
   For each: name, consumer (service/CI), provider, tier (see step 4),
   rotation age, owner. Secrets not in the inventory are findings.
2. **Scan code and history.** Run a secret scanner over the working tree
   and full git history (concepts apply to gitleaks, trufflehog, or
   equivalents):
   ```bash
   gitleaks detect --source . --redact --report-path leaks.json
   gitleaks detect --source . --log-opts="--all" --redact   # full history
   ```
   Also scan CI logs, issue trackers, and container images where feasible.
   Always use `--redact` so output artifacts don't become new leaks.
3. **Triage scanner output.** Classify each hit: confirmed secret /
   test-fixture / false positive (format collision). Confirmed = finding at
   Critical if the secret is live and has access; suppress false positives
   via an explicit allowlist file committed to the repo, never by disabling
   the scanner. Give each credential ONE canonical masked reference string
   (name + last-4) at first mention and reuse that exact string everywhere
   in the deliverable — headings, rotation steps, tables, code blocks.
   Never place a full value or any longer-than-last-4 fragment in a
   heading, parenthetical, or step label. Redaction is unconditional:
   values that look fake, dummy, or test-shaped are still never
   reproduced — a deliverable that prints one real-looking value is one
   copy-paste away from a real leak, and "it was obviously fake" does
   not survive contact with a real report. When quoting scanner output,
   paste only redacted fields (strip `secret`/`raw`/`match` values
   first).
4. **Assign storage tiers.** Decision table:

   | Tier | Use for | Examples |
   |------|---------|----------|
   | Secret manager / vault | Long-lived, high-value, cross-service | Cloud keys, DB creds, signing keys |
   | CI/CD secret store | Pipeline-only credentials | Deploy keys, registry tokens |
   | Environment vars (runtime injected) | Single-service runtime config, non-human | Feature tokens, low-value API keys |
   | Never in code/repo | Everything | Any credential, token, connection string |

   Secrets used by humans (admin consoles) belong in a password manager;
   secrets used by machines belong in a manager, not `.env` files committed
   anywhere — `.env.example` with placeholders is the only file pattern.
5. **Rotate on schedule and on trigger.** Default cadence: 90 days for
   high-value keys, 180 for internal tokens; immediate rotation triggers:
   staff departure, leak, provider advisory, unexpected use in logs.
6. **Rotation runbook (per credential).** (a) create new credential,
   (b) deploy consumers to use it, (c) verify consumer health, (d) revoke
   old credential, (e) record rotation date in the inventory. Overlap is
   acceptable briefly; "revoke first" applies only to leaks (below).
7. **Harden CI/CD secret hygiene.** Secrets only in the platform's secret
   store (never `ENV:` literals in YAML); mask on logs; scope per-job
   (deploy job only sees deploy key); restrict `pull_request` from forks
   from accessing secrets; never echo secrets in scripts (`set -x` off);
   rotate pipeline tokens; no secrets passed as CLI args (visible in
   process lists).
8. **Leak incident: revoke-first playbook.** Order matters:
   1. **Revoke the leaked credential immediately** — before writing the
      incident note, before finding "who did it". A revoked key is inert.
   2. Issue replacement and redeploy consumers.
   3. Assess exposure: what the key could access during the window; check
      provider logs for foreign use (owner-approved, minimal).
   4. Purge what is purgable: rewrite git history (filter tooling) and/or
      rotate so history rewrite is secondary, not primary. Assume the
      secret is compromised forever — history rewrites don't reach forks,
      caches, or clones.
   5. Fix the entry path (pre-commit hook, scanner in CI, access fix).
   6. Write the incident record; include timeline without printing the
      secret value.
9. **Prevent recurrence.** Add scanner to pre-commit and CI (fail on
   confirmed findings); secret-lint in code review; quarterly inventory
   review; dead-secret hunt (credentials with no consumer get revoked).

## Decision guidance

| Situation | Action |
|-----------|--------|
| Scanner hit ambiguous (looks real, maybe dummy) | Treat as real until proven fake; verifying fakeness by using a key is forbidden for third-party services |
| Secret in old commit, code fixed since | Still a finding: rotate first, then rewrite history |
| `.env` file committed with placeholders only | Pass; but enforce a pattern so real files can't slip in |
| Vault unavailable (small team) | CI/platform secret store is acceptable tier 2; document and revisit |
| Need to share a secret with a teammate | Password manager share or vault; never chat/email/ticket |
| Key rotation may break prod | Do overlap deployment (new+old) then revoke; never leave a leaked key active to avoid downtime |
| Provider can't revoke (legacy API) | Restrict key at provider (IP allowlist, scope), monitor usage, escalate to provider |

## Severity reference

| Severity | Example |
|----------|---------|
| Critical | Live cloud/production credential committed or logged |
| High | Staging credential in repo; CI token with broad scope in a forkable workflow |
| Medium | Low-value third-party key in code; secret in issue tracker |
| Low | Expired/dead credential not yet revoked in repo |
| Info | `.env.example` patterns, missing rotation schedule documentation |

## Verification

- Scanner run (with `--redact`) covers working tree + full history; output
  attached with every confirmed finding triaged.
- Inventory lists every credential with tier, owner, and last rotation.
- No secret value appears in the report, logs, or ticket text (masked
  last-4 only).
- Final self-scan before delivery is mechanical, not visual: grep the
  report for every sensitive literal seen in the inputs (e.g.
  `AKIA[A-Z0-9]{16}`, `sk_live_`, `-----BEGIN`, `xox[baprs]-`, `ghp_`,
  long base64/hex runs) plus each full value copied from the scanner
  output. Every hit must be a masked reference (name + last-4), never a
  value; zero full values may appear anywhere — headings, tables,
  rotation steps, code fences, and quoted scanner excerpts included.
- Post-rotation: old credentials return 401/revoked state; consumers
  healthy.
- CI workflows verified: no fork-accessible secrets, no logged values.

## Failure handling

- Scanner unavailable: fall back to structured grep sweeps for known
  formats (`AKIA`, `sk_live`, `-----BEGIN`, `password=`,
  high-entropy literals in diffs); note reduced coverage.
- Can't revoke (no provider access): escalate to the credential owner
  immediately; restrict scope as interim containment; record the blocker.
- Rotation breaks a consumer: roll back to overlap mode (reissue old,
  re-revoke after fix) only for non-leak rotations; for leaks, broken
  consumer beats active leaked key — fix the consumer urgently.
- Leaked secret belongs to a third party (theirs, not the user's):
  report to the owner of that credential through their contact channel;
  do not test or use it.

## Limitations

- Scanners miss novel formats and obfuscated secrets; entropy heuristics
  have blind spots — inventory completeness matters more.
- History scans only see git-tracked content; untracked files, images,
  and build artifacts need separate handling.
- Rotation cadence is policy, not proof; provider-side usage logs are the
  real signal.
- Does not cover user-password storage (hashing) — see `authn-authz`.

## Completion criteria

- [ ] Secret inventory complete with tiers, owners, rotation dates.
- [ ] Full-history scan run with redaction; all findings triaged.
- [ ] All confirmed live secrets at the correct tier; none in code.
- [ ] Rotation runbooks exist per credential class; leak playbook
      documented with revoke-first order.
- [ ] CI/CD secret hygiene checks pass.
- [ ] Recurrence prevention (hooks + CI scanner) active.

## References

- [Security standards](../../../standards/security-standards.md) — "secrets
  live in secret managers" baseline and incident reporting format.
- [OWASP Top 10 2021](../../../references/owasp-top-10-2021.md) — secrets
  gaps map to identification/authentication-failure and crypto-failure
  categories.

## Method provenance

Unconditional-redaction and mechanical self-scan discipline re-expressed from
obra/superpowers `verification-before-completion` (MIT) concepts; scanner
workflow is original.
