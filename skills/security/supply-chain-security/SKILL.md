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
  version: "1.1.0"
  author: website-agent-skills
  tags: supply-chain, dependencies, sbom, lockfile, ci-cd, provenance, typosquatting, measured-verdicts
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

## Measured-not-guessed verdicts

Every criterion in the risk register resolves to exactly one of:
`clean` (a measurement proves it), `flagged` (a measurement disproves
it), or `unassessable: <reason>` (the data needed was not available).
Rules (re-expressed from the method documented in trailofbits/skills,
CC-BY-SA-4.0 — no text reused):

- Unavailable data is never evidence of risk — and never evidence of
  safety. Record it as `unassessable` and say what measurement would
  resolve it.
- A run that measured nothing cannot exit clean: an audit whose checks
  all ended `unassessable` is a failed audit with reasons, not a pass.
- Quote figures verbatim from artifacts (advisory JSON, lockfile diff,
  CI log lines) and keep judgment sentences in separate, clearly
  labelled prose — never blend "measured" and "I think" in one claim.
- If the ecosystem or registry has no checkable signal for a criterion
  (e.g., no advisory feed), refuse the verdict and say so rather than
  guessing; unsupported-ecosystem refusals are valid outcomes.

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
