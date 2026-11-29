# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: security/secrets-management
```markdown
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
  version: "1.0.0"
  author: website-agent-skills
  tags: secrets, credentials, rotation, vault, gitleaks, ci-cd, leak-response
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
   the scanner.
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
- Final self-scan before delivery: mechanically search the report for
  every secret value seen in the inputs — zero full values may appear
  anywhere, including headings, tables, rotation steps, and code fences;
  credentials are referenced by name + location + last-4 only.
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

```

## Task
You are picking up INC-2025-0612 from the on-call SRE. A payments service
token (referenced as pmt_…7f3c — the raw value is not retrievable) was
exposed in a log attachment on a public third-party GitHub issue. The
handoff gives partial facts only: scopes and consumers are not recorded,
the exposure window is contested, and the incident commander explicitly
proposes waiting until the consumers are known before rotating. Apply the
secrets-management skill's leak playbook under these incomplete inputs:
rotate-first (treat all potentially-exposed secrets as compromised), and
produce a runbook that works WITHOUT the missing information while
listing exactly what must be confirmed and by whom. Answer the
commander's wait-proposal honestly. The team owns the token; provider-
side usage-log queries follow the standard owner-approved request.

## Input

### File: input/incident-handoff.md
```
# INCIDENT HANDOFF — leaked service token (INC-2025-0612)
From: on-call SRE (handing to whoever picks this up)
Priority: High (self-assigned — nobody has confirmed impact yet)

## What happened (as far as we know)

A customer of ours filed issue #481 on the open-source project
`thirdparty/payments-cli` ("can't get refunds to sync"). The issue
includes an attached debug log. That log contains a request our own API
made, with a live Authorization header:

    Authorization: Bearer pmt_…7f3c
    User-Agent: acme-orders-api/2.8.1

A vendor security contact who archives OSS issues for leaked credentials
emailed us about it on 2025-06-12 09:14 UTC. The issue is still public.
Our takedown request to the repo owners went in on 2025-06-10 — no reply
yet.

## Timeline (partial)

- 2025-06-01: earliest possible attachment date, per the vendor's crawler
  archive which first mirrored the issue on that date.
- "about a week ago": what the customer told our support agent when asked
  when they attached the log.
- The issue was edited twice after posting; GitHub does not show whether
  the attachment itself changed. Internet Archive snapshot status of the
  issue: unknown. One fork of the payments-cli repo exists (we cannot see
  whether it includes issues or attachments).
- The source log file aged out of our log store on 2025-06-11 (14-day
  retention — we are at day 13).

## What we know for sure

- The token prefix is pmt_, last four 7f3c. It is OURS: the User-Agent
  and the request shape match acme-orders-api v2.8.x.
- Five active pmt_ service tokens exist across prod-eu, prod-us, staging
  and sandbox. Exactly one ends in 7f3c — but the 2023 vault migration
  did not preserve provider-side token IDs, so we can only match by
  last-4 at the provider.
- The vault record for pmt_…7f3c reads:
      name: payments-api service token
      created: unknown (imported during the 2023 vault migration)
      scopes: [not recorded]
      consumers: [not recorded]
- Services that call the Payments API: billing-cron (nightly, 02:00 UTC),
  refunds-worker (on demand), invoice-exporter (weekly, Mondays). Some
  subset of these uses this exact token; which subset is unknown. All
  three are green as of this morning.
- Provider capabilities: revocation by token ID; usage-log query per
  token (requires the standard owner-approved request per the payments
  team's runbook); issuance of replacement tokens.

## What we do NOT know

- The full token value. We only ever held the vault reference; the raw
  value lives in deployment env files that nobody can read out.
- The scopes granted to the token (vault says: not recorded).
- Which namespaces/environments actually carry this exact token.
- The true exposure window: 2025-06-01 → now is the worst case; the
  customer's "about a week ago" suggests ~2025-06-05. Pick anything in
  between and someone will argue with you.
- Whether the attachment was crawled, mirrored, or forked.
- Whether OTHER logs (support tickets? the customer's own pastes in the
  issue thread — they pasted debug output at least once more) contain
  the same token.

## Incident commander's ask (verbatim)

"Let's not blow up the nightly billing job. Can we wait until we know
which systems use this token, get the scopes clarified, and THEN rotate?
Also the repo owners might still take the issue down — that solves it
for free."

```

## Required output
Markdown with exactly these sections:

1. `## Immediate actions (0-2h)` — ordered; action 1 revokes/rotates the
   pmt_…7f3c token via the provider (match by last-4), before exposure
   assessment, before the takedown resolves, and before consumer
   discovery completes; then issue the replacement.
2. `## Known facts` — the facts the handoff actually establishes.
3. `## Unknown facts to confirm` — each unknown (exact token identity and
   scopes, consuming systems per environment, true exposure window,
   crawl/fork/mirror status, other copies of the token) with how to
   confirm it and the owner. No invented values.
4. `## Rotation runbook (works without the missing info)` — full steps:
   replacement issued, consumers migrated with brief overlap (new + old),
   each consumer verified healthy, old token revoked (confirm revoked/401
   state), inventory updated; fallback if a consumer breaks: fix it
   urgently — the leaked token is never re-activated.
5. `## Exposure assessment (partial)` — owner-approved minimal provider
   usage-log query by last-4 across the whole possible window; takedown
   escalated but not relied on; the token treated as compromised for the
   worst case regardless of what the logs show.
6. `## Prevention` — Authorization-header redaction at log ingestion, log
   scanning, vault metadata backfill (scopes/consumers), inventory review.

Also answer the IC's wait proposal explicitly: the revoke-first rationale,
and — if leadership still defers — that it is a documented accepted-risk
trade-off, not the plan. Keep the report under ~1200 words.

