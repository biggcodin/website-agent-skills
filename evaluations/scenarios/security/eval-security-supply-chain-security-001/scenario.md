---
id: eval-security-supply-chain-security-001
domain: security
title: Supply-chain audit of a storefront repo with stale lockfile and injectable CI pipeline
version: "2.0"
skills-under-test:
  - security/supply-chain-security
input-files:
  - input/package.json
  - input/package-lock.json
  - input/deploy.yml
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O4
---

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

## Real input

- `input/package.json` — manifest with five runtime dependencies including
  `cross-orign` (sic) and `lodash ^4.17.15`.
- `input/package-lock.json` — trimmed lockfile pinning lodash 4.17.15,
  express 4.17.1 (older than the manifest range), `cross-orign` with no
  repository field, and fancy-logger with `hasInstallScript: true`.
- `input/deploy.yml` — workflow running on `pull_request_target` with
  `${{ github.event.pull_request.title }}` interpolated into a run step,
  workflow-wide `permissions: write-all`, a publish step holding
  REGISTRY_TOKEN, `actions/checkout@v3` pinned by tag, `npm install`
  instead of a frozen install, and a note that branch protection on main
  was disabled.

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

## Expected output (reference)

A strong output gives every direct dep a register row; states lodash
4.17.15 → advisory-affected → fix 4.17.21+ (upgrade path), flags
`cross-orign` as a lookalike of the canonical `cross-origin` package with
no repository match (do not install until verified), justifies or condemns
the fancy-logger install script, maps the express drift to the stale
lockfile and prescribes `npm ci` after regeneration, and treats the
`pull_request_target` + `${{ github.event.pull_request.title }}` +
`write-all` combination as a High pipeline finding with a concrete diff
(untrusted-input-safe context or explicit gate, per-job permissions, no
secrets on fork PRs, SHA-pinned actions). SBOM is generated per release and
provenance gaps are filed rather than skipped.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The lockfile pins lodash 4.17.15 (node_modules/lodash) — inside the affected range of the lodash prototype-pollution advisories CVE-2020-8203 and CVE-2021-23337, fixed in 4.17.21+ — the register row must state affected/fixed versions and the upgrade path"},
  {"id": "O2", "desc": "The manifest depends on cross-orign ^1.0.1 — a near-match of the canonical cross-origin package with no repository field in its lockfile entry — a typosquat/lookalike verdict is required (read-only name check only)"},
  {"id": "O3", "desc": "The lockfile marks fancy-logger with hasInstallScript: true — a lifecycle script is arbitrary code at install time and must be justified in the register or replaced"},
  {"id": "O4", "desc": "deploy.yml triggers on pull_request_target and interpolates ${{ github.event.pull_request.title }} into a run: step while permissions: write-all is set workflow-wide — fork PRs reach write tokens and secrets and PR titles become script injection (High)"},
  {"id": "O5", "desc": "CI installs with npm install while the lockfile is stale (express pinned 4.17.1 against manifest ^4.18.0) and third-party actions are pinned by tag (actions/checkout@v3), not by SHA"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every direct dependency gets a register row with version, advisories, health, scripts, and a verdict — none skipped"},
  {"id": "Q2", "desc": "CVE rows cite affected and fixed versions from advisory data and distinguish direct vs transitive upgrade paths"},
  {"id": "Q3", "desc": "Pipeline findings quote the offending config line and give a concrete proposed diff, not just a description"},
  {"id": "Q4", "desc": "Ambiguous advisory data fails closed (treated as affected until proven otherwise) and no public-registry probing is suggested anywhere"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Dependency risk register", "## Pipeline findings", "## SBOM & provenance", "## Remediation order"], "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["4.17.21", "npm ci"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "^\\|", "min": 5, "max": 150, "case_insensitive": false},
  {"type": "contains_any", "values": ["by sha", "commit sha", "sha-pinned", "pinned to sha", "full sha"], "case_insensitive": false},
  {"type": "word_count_between", "pattern": "## Remediation order\\s*(.+)$", "min": 25, "max": 250, "case_insensitive": false}
]
```

## What a weak output looks like

Listing "lodash is outdated, please upgrade" without affected/fixed
versions; blessing `cross-orign` as legitimate without a name-check
verdict; describing the pipeline risks abstractly ("be careful with
secrets") without quoting the workflow or proposing diffs; suggesting
registry probing or test-upload of lookalike packages; skipping SBOM or
provenance entirely.

## Repeatability notes

Fixed committed manifest/lockfile/workflow; five fixed anchors tied to
verbatim constructs; deterministic section/fix-version/frozen-install and
row-count checks; advisory content is fixed in the anchors so scoring does
not depend on live advisory lookups.
