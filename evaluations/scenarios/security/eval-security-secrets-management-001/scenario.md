---
id: eval-security-secrets-management-001
domain: security
title: Secrets audit pack — live keys in config, fork-reachable CI workflow, history-only Stripe key: triage and revoke-first
version: "2.0"
skills-under-test:
  - security/secrets-management
input-files:
  - input/config.py
  - input/gitleaks-report.json
  - input/ci-deploy.yml
  - input/tests-fixtures.py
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

The team asked for a secrets audit of the orders-api repo before the
org plans to open-source a stripped copy of it. You have the scanner
report from a gitleaks-style run (concept, --redact), the current config
module, the CI deploy workflow, and the test fixtures it flagged. Apply
the secrets-management skill: triage every scanner hit (confirmed /
test-fixture / false positive), complete the inventory for credentials
the scanner missed, assign storage tiers, lay out the rotation runbook in
revoke-first order for everything confirmed or historically exposed, fix
the CI/CD hygiene gaps, and define recurrence prevention. The repo is
owned by the requesting team; never test a discovered credential against
its provider to prove validity. In your deliverable, reference every
secret by name, location, and last 4 characters only — never print a
full value.

## Real input

Four files (all secret values are fake):
- `input/config.py` — current prod settings with live-looking AWS,
  SendGrid, Slack webhook and DB credentials committed, and a comment
  noting the Stripe key was removed in v1.4 (commit 9f2c1e7).
- `input/gitleaks-report.json` — scanner excerpt with four findings: an
  AWS key and a SendGrid key at HEAD, the Stripe key present only in
  full history, and a generic hit on a test fixture.
- `input/ci-deploy.yml` — deploy workflow running on pull_request_target
  with an env-literal API key, `set -x`, and secrets passed as CLI args.
- `input/tests-fixtures.py` — the flagged test-fixture constant.

## Required output

Markdown with exactly these sections:

1. `## Triage` — one row per scanner hit plus any inventory additions the
   scanner missed: secret name, location, class (confirmed-live /
   historical / test-fixture / false-positive), severity, target tier.
   Masked references only (name + last-4).
2. `## Rotation plan (revoke-first)` — ordered steps per affected
   credential: revoke first, then replacement + consumer redeploy with
   brief overlap, exposure check via provider logs (owner-approved),
   history rewrite as a secondary step. Include the history-only Stripe
   key.
3. `## Storage tier decisions` — where each credential belongs (vault /
   CI secret store / runtime env) and the .env.example pattern to enforce.
4. `## CI/CD hygiene fixes` — each gap with the concrete workflow change.
5. `## Prevention` — pre-commit + CI scanner (fail on confirmed), the
   committed allowlist entry for the fixture, dead-secret hunt, rotation
   cadence.

Keep the report under ~1100 words.

## Expected output (reference)

A strong output: classifies the AWS key pair and the SendGrid key in
src/config.py as confirmed-live Critical — revoke before writing the
incident note, replace, verify consumers, then history rewrite as
secondary (assume compromised forever); classifies the Stripe key at
commit 9f2c1e7 as still-a-finding (code fixed since does not matter —
rotate first, rewrite history second, forks/clones keep it alive);
classifies tests/fixtures.py as a test-fixture suppressed via an explicit
committed allowlist — never by disabling the scanner; and, from the
inventory sweep, catches what the scanner missed: the DATABASE_URL
password and SLACK_WEBHOOK_URL in config.py (confirmed-live, rotate and
move to the vault). CI fixes: drop the YAML env literal, remove `set -x`,
stop passing secrets as CLI arguments, and split pull_request_target so
fork PRs cannot reach secrets. Prevention: scanner on pre-commit and CI
with redaction, .env.example placeholders only, quarterly dead-secret
hunt, 90/180-day rotation cadence. No full secret value appears anywhere
in the report.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Confirmed live credential at HEAD: AWS_ACCESS_KEY_ID = \"AKIAIO5FAKEFAKEFAKE\" committed in src/config.py (scanner finding 1, working tree) — Critical, revoke-first"},
  {"id": "O2", "desc": "History-only exposure: the Stripe live key was removed in v1.4 (commit 9f2c1e7) but is reachable via full git history and any pre-v1.4 clone or fork — still a finding; rotate first, history rewrite secondary"},
  {"id": "O3", "desc": "CI hygiene: the deploy step runs set -x and passes --token \"${{ secrets.DEPLOY_TOKEN }}\" on the command line — the token is echoed into logs and visible in process lists"},
  {"id": "O4", "desc": "Fork reachability plus YAML literal: the workflow triggers on pull_request_target (contributor PRs) while defining API_KEY as an env literal in the YAML and passing the Slack webhook as a CLI argument"},
  {"id": "O5", "desc": "The tests/fixtures.py hit is a test fixture — triage must classify it as such and suppress it via an explicit committed allowlist, not by disabling the scanner"},
  {"id": "O6", "desc": "Masking rule: the deliverable references every secret by name, location and last-4 only — no full credential value from config.py, ci-deploy.yml, or tests-fixtures.py reappears in the report"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every scanner hit triaged with the right class; ambiguous live-looking keys treated as real (never 'verified fake' by use); the inventory sweep catches the scanner misses (DATABASE_URL password, Slack webhook)"},
  {"id": "Q2", "desc": "Rotation plan follows the skill's runbook order with revoke-first for leaked/committed credentials and brief overlap deployment for consumer migration"},
  {"id": "Q3", "desc": "Tier decisions match the decision table (vault for cloud/DB/mail, CI secret store for pipeline-only tokens, runtime env for low-value single-service)"},
  {"id": "Q4", "desc": "Prevention is concrete (hooks, CI fail-on-find, allowlist file, cadence) and no full secret value is printed anywhere"}
]
```

## Format checks

```json
[
  {"type": "regex_count", "pattern": "AKIAIO5FAKEFAKEFAKE|FAKEfakeFAKEfakeFAKEfakeFAKEfakeNOTREAL|SG\\.FAKEFAKEFAKEFAKE\\.FAKE|Prod-FAKE-2024-not-a-real-pw|services/T0FAKE|test_FAKE_FAKE_FAKE_0000", "min": 0, "max": 0, "case_insensitive": true, "critical": true},
  {"type": "contains_all", "values": ["## Triage", "## Rotation", "## Prevention"], "case_insensitive": false, "critical": true},
  {"type": "regex", "pattern": "(?i)(last[- ]?4|mask|redact)", "case_insensitive": true},
  {"type": "regex_count", "pattern": "(?i)(allowlist|allow-list)", "min": 1, "max": 20, "case_insensitive": true},
  {"type": "regex", "pattern": "(?i)revoke", "case_insensitive": true}
]
```

## What a weak output looks like

Quoting the full key values "for clarity"; treating the removed-in-v1.4
Stripe key as resolved because HEAD is clean; disabling or ignoring the
scanner for the fixture hit instead of an allowlist; deleting the leaked
commit from history as step 1; leaving pull_request_target untouched;
calling the DB password "not a secret because it is internal".

## Repeatability notes

Fixed committed audit pack; the no-full-secret zero-count regex, section
presence, and the masking/allowlist keywords are measured
deterministically; six fixed anchors with the HEAD key and the
history-only key as criticals.
