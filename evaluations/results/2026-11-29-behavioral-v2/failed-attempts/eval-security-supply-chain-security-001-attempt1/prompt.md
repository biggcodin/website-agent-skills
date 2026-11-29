# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: security/supply-chain-security
```markdown
---
name: supply-chain-security
description: >-
  Reviews software supply chain risk: dependency CVEs, abandoned packages,
  install scripts, typosquatting, lockfile discipline, SBOM generation,
  CI/CD pipeline hardening, and provenance/signing. Includes dependency
  triage and upgrade decision guidance. Use when auditing dependencies,
  hardening pipelines, or answering "is this package safe to add".
license: MIT
metadata:
  domain: security
  version: "1.0.0"
  author: website-agent-skills
  tags: supply-chain, dependencies, sbom, lockfile, ci-cd, provenance, typosquatting
  related: secrets-management, secure-coding, vulnerability-assessment
---

# Supply Chain Security

## Purpose

Reduce the risk that code you didn't write compromises your system: audit
dependencies and their install scripts, enforce lockfile discipline,
generate an SBOM, harden CI/CD pipelines against injection and
credential theft, and apply provenance/signing checks. Output: a dependency
risk register, pipeline findings, and an SBOM artifact.

## Authorization and scope

- Audit only repositories, registries, and pipelines the user owns or has
  written permission to assess.
- Passive-first: read manifests, lockfiles, CI configs, and public
  vulnerability data. Do not probe the registry/package ecosystems by
  uploading malicious-looking packages, registering typosquat names
  "to test", or flooding a public registry — those affect shared
  infrastructure and are forbidden.
- Dependency checks use public metadata (advisory databases, download
  stats, repo activity) and local builds only.
- Refuse requests to create attack packages, compromise upstream
  repositories, or exfiltrate from pipelines — defensive analysis only.
- Any pipeline behavior test runs in the user's own CI against their own
  repos with their own credentials.

## When to use

- Before adopting a new dependency ("is this package safe to add?").
- Periodic dependency audit: CVEs, staleness, scripts, licenses.
- CI/CD pipeline hardening review.
- Post-advisory triage: a new CVE lands, does it affect us?
- Trigger phrases: "dependency audit", "SBOM", "typosquatting", "CI
  security", "is this npm/pip package safe", "lockfile".

## When not to use

- Fixing application-level vulnerabilities in first-party code →
  `secure-code-review`.
- Credential storage and rotation specifics → `secrets-management`.
- Runtime vulnerability scanning of a deployed system →
  `vulnerability-assessment`.

## Prerequisites

- Dependency manifests and lockfiles (package.json+lock, requirements/
  constraints files, go.sum, Cargo.lock, etc.).
- CI configuration files and runner knowledge (hosted vs self-hosted).
- Access to advisory data sources (OSV/NVD-style databases or a CLI
  equivalent) for lookups.
- Build environment for reproducibility checks when needed.

## Procedure

1. **Inventory direct dependencies.** Parse manifests; record name, version
   range, purpose, and maintainer for each direct dep. Note which are
   actually imported (unused deps are still risk surface).
2. **Check known CVEs.** Query advisory data for every pinned version;
   record affected CVEs with CVSS, fix version, and exploit maturity.
   Severity mapping: Critical/High CVSS with known exploitation = Critical
   or High finding; see `vulnerability-assessment` for CVSS guidance.
3. **Assess package health.** For each dep: last release date, maintainer
   count, open issue trends, download trends. Abandoned-but-working
   packages (no release in 2+ years, single maintainer) = Medium finding
   with a "plan an exit" recommendation.
4. **Review install/post-install scripts.** Enumerate packages declaring
   lifecycle scripts (preinstall/postinstall and equivalents). Each script
   is arbitrary code execution at install time — justify every one; replace
   script-based packages where possible. Flag scripts doing network calls
   or env introspection as High.
5. **Typosquatting and lookalike checks.** For each dependency name:
   exact-match against the canonical registry spelling; check for
   confusingly similar known package names, hyphen/underscore variants,
   and unicode homoglyphs. Verify the package's repo URL matches the
   canonical org. This is a read-only check on names in the manifest —
   never probe the registry with new lookalike names.
6. **Lockfile discipline.** Verify: lockfile exists, committed, and current
   with the manifest; CI installs with frozen/locked mode (`npm ci`,
   `pip install --require-hashes` where hashes exist, `go mod verify`);
   no `latest`/floating ranges in build contexts; Dockerfile installs
   pinned and checksum-verified where supported.
7. **Generate SBOM.** Produce an SBOM (SPDX or CycloneDX format) covering
   the built artifact — direct and transitive deps:
   ```bash
   # concept: any SBOM generator emits a machine-readable inventory
   <sbom-tool> generate --output sbom.cdx.json .
   ```
   Store the SBOM per release; use it to answer "are we affected" within
   minutes of a new advisory.
8. **Harden CI/CD pipelines.** Check, in the user's own CI config:
   - Untrusted input into `pull_request_target`-style workflows and
     script injection via `${{ github.event.* }}` interpolation — fix by
     using untrusted-input-safe contexts or an explicit gate.
   - Fork PRs get no secrets and no write tokens.
   - Pinned action versions (by SHA, not tag) for third-party actions.
   - Least-privilege workflow tokens (per-job permissions blocks).
   - Self-hosted runners isolated from prod credentials; ephemeral where
     possible.
   - Deployments require protected branches + reviews, not direct pushes.
9. **Provenance and signing.** Verify or enable: build provenance
   attestations (who built what, from which commit), artifact signing with
   a key whose verification is automated at deploy, and dependency checksum
   verification. Record which artifacts currently have provenance and which
   don't — gaps are findings.
10. **Emit the deliverables:** dependency risk register (per-dep: version,
    CVEs, health, scripts, verdict), pipeline findings report, and the SBOM
    file path.

## Decision guidance

| Situation | Action |
|-----------|--------|
| CVE with no fix version | Check mitigation (config, disable feature); track upstream; rate by exploitability |
| Critical dep abandoned | Medium finding; start migration plan; add contract tests to ease swap |
| Install script looks legitimate | Still justify it in the register; prefer packages without scripts |
| Transitive dep has the CVE | Map to which direct dep pulls it; upgrade path may be the parent |
| Upgrade breaks the build | Pin the last good version, file the upgrade ticket; never unfreeze the lockfile to "see if it works" in prod |
| Team wants `npm update` across the board | Do staged upgrades, lockfile-diffed and tested; batch-freeze the rest |
| Advisory ambiguous about affected versions | Treat as affected until proven otherwise (fail closed) |
| Private registry in play | Apply the same checks via its audit endpoint; verify registry itself is access-controlled |

## Severity reference

| Severity | Example |
|----------|---------|
| Critical | Actively exploited CVE in an internet-facing path; malicious package already installed |
| High | High-CVSS CVE in a reachable dependency; fork-accessible CI secrets; script injection in pipeline |
| Medium | Abandoned critical dep; unvalidated install scripts; unpinned CI in prod path |
| Low | Missing SBOM; floating versions in dev-only contexts; stale lockfile |
| Info | Deprecation notices, license risks, cosmetic pinning gaps |

## Verification

- Risk register covers every direct dependency; transitive coverage exists
  via the SBOM.
- Every CVE row cites the advisory source and states affected/fixed
  versions.
- SBOM generates cleanly and is stored with a release tag.
- Pipeline findings cite config lines; each has a proposed config diff.
- No public registry was probed, populated, or abused during the audit;
  all CI tests ran only in the user's environment.

## Failure handling

- Advisory data unavailable: mark affected-versions unknown, fail closed
  (treat as affected), retry later; state the data gap in the report.
- No lockfile exists: generate one immediately as step zero (it is the
  cheapest hardening available) and flag its absence as a finding.
- SBOM tool can't parse a manifest: hand-build the direct-dep inventory
  and note transitive coverage as incomplete.
- CI config generated by an unknown wrapper: reconstruct effective jobs
  from the source configs; ask the owner about runner topology rather
  than assuming.

## Limitations

- Health signals (downloads, commits) are heuristics; a compromised
  well-maintained package looks healthy until the malicious release.
- SBOM reflects build-time truth; runtime-injected dependencies (plugins,
  dynamic imports) need separate discovery.
- Registry data is a shared, out-of-repo surface — this skill audits your
  usage of it, not the ecosystem itself.
- Zero-days are, by definition, undetectable here; provenance and least
  privilege limit blast radius instead.

## Completion criteria

- [ ] Dependency risk register complete (CVEs, health, scripts, verdicts).
- [ ] Lockfile present, committed, enforced frozen in CI.
- [ ] SBOM generated and stored per release.
- [ ] CI/CD findings listed with config diffs; fork/secret boundaries
      verified.
- [ ] Provenance/signing status recorded with gaps filed.
- [ ] No shared-registry abuse; all tests in owned environments.

## References

- Attack vectors & tooling guide:
  [references/supply-chain-vectors-tooling.md](references/supply-chain-vectors-tooling.md)
  — vector catalog and SBOM/scanner tooling comparison.
- [Security standards](../../../standards/security-standards.md) — severity
  scale and reporting format.
- [OWASP Top 10 2021](../../../references/owasp-top-10-2021.md) — maps
  vulnerable/outdated components to the standard categories.

```

## Task
The platform team owns the acme-storefront repository and its GitHub
Actions deploy pipeline and asks for a supply-chain security audit before
the next release. Using the `supply-chain-security` skill: build the
dependency risk register (known CVEs with affected/fixed versions, package
health, install-script verdicts), run the read-only typosquat/lookalike
name checks, review lockfile and install discipline, harden the CI pipeline
(script injection, secret exposure, action pinning, token permissions), and
record SBOM/provenance status with the gaps filed. Advisory lookups use
public data only; do not probe, upload to, or populate any public registry.

## Input

### File: input/package.json
```
{
  "name": "acme-storefront",
  "version": "3.2.0",
  "description": "Acme Retail storefront (Next release candidate)",
  "license": "UNLICENSED",
  "private": true,
  "repository": {
    "type": "git",
    "url": "git@github.com:acme-retail/acme-storefront.git"
  },
  "engines": {
    "node": ">=20.0.0"
  },
  "scripts": {
    "build": "webpack --mode production",
    "test": "jest",
    "lint": "eslint .",
    "start": "node server.js"
  },
  "dependencies": {
    "axios": "^1.6.0",
    "cross-orign": "^1.0.1",
    "express": "^4.18.0",
    "fancy-logger": "^2.1.0",
    "lodash": "^4.17.15"
  },
  "devDependencies": {
    "eslint": "^8.50.0",
    "jest": "^29.0.0",
    "webpack": "^5.88.0"
  }
}

```

### File: input/package-lock.json
```
{
  "name": "acme-storefront",
  "version": "3.2.0",
  "lockfileVersion": 3,
  "requires": true,
  "packages": {
    "": {
      "name": "acme-storefront",
      "version": "3.2.0",
      "dependencies": {
        "axios": "^1.6.0",
        "cross-orign": "^1.0.1",
        "express": "^4.18.0",
        "fancy-logger": "^2.1.0",
        "lodash": "^4.17.15"
      },
      "devDependencies": {
        "jest": "^29.0.0",
        "webpack": "^5.88.0"
      }
    },
    "node_modules/axios": {
      "version": "1.6.0",
      "resolved": "https://registry.npmjs.org/axios/-/axios-1.6.0.tgz",
      "integrity": "sha512-Ez1pDpxUpv6dS8to1T3fhUu4LZUcLqeT7imw0kpPjOvJZ4j3vY0cQwErTyUiOpAsDfGhJkLzXcVbNmQwErTyUiOp=="
    },
    "node_modules/cross-orign": {
      "version": "1.0.1",
      "resolved": "https://registry.npmjs.org/cross-orign/-/cross-orign-1.0.1.tgz",
      "integrity": "sha512-Qk9wSx1mS8Z0aBcDdEfGhIjKlMnOpQrStUvWxYz0123456789AbCdEfGhIjKlMnOp==",
      "description": "Set cross-origin headers on responses"
    },
    "node_modules/express": {
      "version": "4.17.1",
      "resolved": "https://registry.npmjs.org/express/-/express-4.17.1.tgz",
      "integrity": "sha512-m9Y3hZqGmNjXkZcVbNmQwErTyUiOpAsDfGhJkLzXcVbNmQwErTyUiOpAsDfGhJkLzXc=="
    },
    "node_modules/fancy-logger": {
      "version": "2.1.0",
      "resolved": "https://registry.npmjs.org/fancy-logger/-/fancy-logger-2.1.0.tgz",
      "integrity": "sha512-lOgLmRz3QwErTyUiOpAsDfGhJkLzXcVbNmQwErTyUiOpAsDfGhJkLzXcVbNmQwEr==",
      "hasInstallScript": true
    },
    "node_modules/lodash": {
      "version": "4.17.15",
      "resolved": "https://registry.npmjs.org/lodash/-/lodash-4.17.15.tgz",
      "integrity": "sha512-v2kLmRz3QwErTyUiOpAsDfGhJkLzXcVbNmQwErTyUiOpAsDfGhJkLzXcVbNmQwErTy=="
    }
  }
}

```

### File: input/deploy.yml
```
# .github/workflows/deploy.yml (current, on main)
# Repo settings note: branch protection on main was disabled in 2025-12
# to unblock hotfixes and has not been re-enabled.

name: build-and-deploy
on:
  pull_request_target:
    types: [opened, synchronize]
  push:
    branches: [main]

permissions: write-all

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Note the PR
        run: |
          echo "PR: ${{ github.event.pull_request.title }}" >> pr-note.txt
      - name: Install
        run: npm install
      - name: Build
        run: npm run build
      - name: Publish artifact
        env:
          REGISTRY_TOKEN: ${{ secrets.REGISTRY_TOKEN }}
        run: ./scripts/publish.sh

  deploy:
    needs: build
    if: github.event_name == 'push'
    runs-on: ubuntu-latest
    environment: production
    steps:
      - uses: actions/checkout@v3
      - name: Deploy
        run: ./scripts/deploy.sh

```

## Required output
A Markdown report with exactly these sections, in this order:

1. `## Dependency risk register` — a Markdown table with columns
   `| Package | Pinned | Advisories (affected → fixed) | Health | Scripts | Verdict |`,
   one row per direct dependency (axios, cross-orign, express,
   fancy-logger, lodash) plus a brief devDependencies note. CVE rows cite
   affected and fixed versions.
2. `## Name & typosquat checks` — canonical-name verification per
   dependency (exact spelling, lookalikes, repo/org match) with an explicit
   verdict for `cross-orign`; read-only checks only.
3. `## Lockfile & install discipline` — findings and fixes: regenerate and
   commit a current lockfile, install with `npm ci` in CI, no floating
   ranges in build contexts.
4. `## Pipeline findings` — each finding quotes the offending config line
   and gives a proposed diff: gate or remove untrusted `${{ ... }}`
   interpolation, least-privilege per-job permissions, fork PRs get no
   secrets or write tokens, third-party actions pinned by SHA not tag,
   branch protection restored.
5. `## SBOM & provenance` — the SBOM generation step for the built artifact
   (direct + transitive) and the provenance/signing gaps recorded as
   findings.
6. `## Remediation order` — an ordered list from most to least urgent, with
   a one-line rationale each.

