# Supply Chain Attack Vectors and Tooling Guide

Companion reference for the `supply-chain-security` skill. Part one catalogs
supply chain attack vectors with detection signals and defenses. Part two is
a tooling guide for SBOM generation, dependency scanning, and provenance.
All analysis is defensive and passive-first; never populate public
registries, register lookalike names, or craft attack packages.

---

## Part 1: Attack vector catalog

### 1. Typosquatting

**Vector:** Package named to be mistyped (`reqeusts`, `cross-env2`,
`python-dateutil2`); installs run scripts or code on import.

**Detection signals (on your manifests):**
- Name differs from the canonical spelling by one character, hyphen,
  underscore, or homoglyph.
- Package repo URL doesn't match the ecosystem's canonical org.
- Very recent creation date but claims wide compatibility.

**Defense:** Exact-name pinning in manifests; a dependency allowlist for
new packages (one human approves each new name); regular-expression lint
on manifests; automated name-verification against the canonical registry.

### 2. Dependency confusion

**Vector:** Internal package name not present publicly; attacker publishes
the same name publicly; installer picks the higher-version public one.

**Detection signals:**
- Lockfile entries for internal names appearing with public registry
  source URLs.
- Install logs resolving internal names from public sources.

**Defense:** Register internal names in the public registry (defensive
reservation) or scope them (`@company/pkg`); configure the resolver so
private registries take precedence and never fall back for internal
scopes; verify lockfile sources in CI.

### 3. Malicious lifecycle scripts

**Vector:** `preinstall`/`postinstall`-style hooks execute arbitrary code
at install time (curl download, env sniffing, credential theft from CI).

**Detection signals:**
- Packages declaring lifecycle scripts without documented need.
- Scripts containing network calls, base64 blobs, or CI/env enumeration.

**Defense:** Prefer script-free packages; disable lifecycle scripts in CI
installs where the tooling supports it; audit script bodies of remaining
script-bearing packages (kept in the dependency register).

### 4. Compromised maintainer account

**Vector:** Legitimate package, attacker publishes a malicious version
after phishing/stealing maintainer credentials.

**Detection signals:**
- Sudden version jump with unusual changelog; new maintainer; release
  behavior inconsistent with history.

**Defense:** Pin exact versions in lockfiles (never auto-float); staged
upgrades; verify provenance attestations when available; keep a burn-down
on upgrades so pins don't rot forever.

### 5. Build pipeline compromise

**Vector:** CI runner or build step exfiltrates secrets, injects code into
artifacts, or tampers with manifests during build.

**Detection signals:**
- Workflow interpolation of untrusted event data into shell commands.
- Fork PRs with access to secrets; long-lived runner tokens;
  artifact hashes not verified at deploy.

**Defense:** Untrusted-input-safe CI contexts; per-job least-privilege
tokens; ephemeral runners; provenance attestation of builds; verify
artifact digests at deployment; protected-branch deployment paths.

### 6. Hijacked update/distribution channel

**Vector:** Update server, CDN, or mirror serves trojanized binaries
(classic cross-build-infrastructure attack pattern).

**Defense:** Signature verification of downloaded artifacts before
execution; TLS + certificate pinning for update channels where feasible;
reproducible builds to enable byte-level verification.

### 7. Malicious IDE/tool plugins

**Vector:** Editor extensions or codegen tools with build access inject
code or exfiltrate tokens.

**Defense:** Vet plugins before org-wide adoption; restrict plugin
network access; treat generated code with the same review rigor as
written code.

### Vector → control mapping summary

| Vector | Primary control | Secondary control |
|--------|-----------------|-------------------|
| Typosquatting | Name allowlist + review | Exact pinning, manifest lint |
| Dependency confusion | Scoped/private-first resolution | Defensive public reservation |
| Lifecycle scripts | Script-free preference | CI script disablement + audit |
| Maintainer compromise | Exact-version pinning | Provenance verification |
| Pipeline compromise | Least-privilege CI tokens | Provenance + digest verification |
| Update channel | Signature verification | Reproducible builds |
| Tool plugins | Vetting gate | Network restriction |

## Part 2: Tooling guide

Categories below describe tool *capabilities* (concepts), naming the
well-known representatives so the right class of tool gets chosen. Choose
by capability, integrate behind CI, and keep configuration in-repo.

### A. SBOM generation

| Capability | Known tools | Output |
|------------|-------------|--------|
| Container/image SBOM | Syft | SPDX / CycloneDX |
| Project-manifest SBOM | CycloneDX generators (per ecosystem) | CycloneDX |
| Locked dependency list | `npm ls` / `pip freeze` equivalents (fallback) | text → convert |

Practice:
- Generate per release artifact (image or archive), not per repo.
- Store SBOM with the release tag; keep both formats if consumers differ.
- Diff SBOMs between releases — unexpected additions are triage items.
- Feed SBOM to vulnerability matching continuously.

### B. Vulnerability scanning

| Capability | Known tools | Notes |
|------------|-------------|-------|
| Manifest + lockfile scan | OSV-Scanner, Dependabot-class updaters, `npm audit`-class | Fast, per-commit |
| Image scan | Grype, Trivy-class | Runs on built artifacts |
| Continuous advisory watch | SBOM + advisory feed matching | Minutes-to-answers on new CVEs |

Practice:
- Fail CI on Critical/High with a reachable fix; warn otherwise.
- Route "no fix available" to a tracked register entry with mitigation.
- Suppress findings only via committed, commented allowlist entries.

### C. Secret scanning in dependencies/CI context

- Scan CI logs and build artifacts for leaked credentials (class of
  gitleaks/trufflehog) — see `secrets-management` for the revoke-first
  playbook when hits occur.

### D. Provenance and signing

| Capability | Known tools | Practice |
|------------|-------------|----------|
| Build provenance attestations | SLSA-style attestation generators | Attach to artifacts, verify at deploy |
| Artifact signing | Sigstore-style keyless signing, GPG | Automate verification; fail deploys without valid signature |
| Checksum verification | Ecosystem lockfile hashes, `pip --require-hashes` | Enforce in install commands |

Practice:
- Verification must be automated in the deploy path — a signature no one
  checks is theater.
- Key management for signing keys follows `secrets-management` tiers.

### E. CI hardening checks (config-level, per platform)

- Pin third-party actions by commit SHA.
- Per-job `permissions:` blocks (read-all default, write only where needed).
- Untrusted input (PR titles, branch names, commit messages) never
  interpolated into shell commands.
- Fork PRs: no secrets, no persistent runners, artifact upload review.
- Environments with required reviewers for production deploys.
- OIDC federation to clouds instead of long-lived cloud keys where
  supported.

## Triage quick flow (new advisory lands)

1. Match advisory against latest SBOM → affected or not (fail closed).
2. If affected: find reachable path (imported? internet-facing?).
3. Map severity: exploited-in-the-wild + reachable = Critical; reachable =
   High; present but unreachable = Medium; dev-only = Low.
4. Upgrade path: bump in lockfile, staged test, deploy; mitigation note if
   no fix exists.
5. Update the register and, if relevant, customer-facing disclosure per
   the owner's policy.

## Finding template

```
### [SEVERITY] Supply chain — short title
- Subject: package@version | pipeline job | artifact
- Evidence: advisory ID, config line, SBOM diff, script body summary
- Reachability: imported where / invoked when
- Impact: what compromise yields
- Remediation: pin/upgrade/remove/config change
- Confidence: confirmed / probable / possible
```
