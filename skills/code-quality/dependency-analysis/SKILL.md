---
name: dependency-analysis
description: >-
  Audits project dependencies: inventory generation per package manager, risk
  scoring by maintenance activity, CVE lookup, license checks, and transitive
  depth; unused-dependency detection, major-version upgrade laddering,
  lockfile hygiene, and replacing heavy dependencies with stdlib. Use when
  auditing the supply chain, reducing dependencies, or planning upgrades.
license: MIT
metadata:
  domain: code-quality
  version: "1.0.0"
  author: website-agent-skills
  tags: dependencies, supply-chain, cve, upgrades, lockfile
  related: technical-debt, software-architecture, refactoring, documentation-practices, qa-process
---

# Dependency Analysis

Keeps the dependency supply chain small, current, and safe: know exactly
what you depend on, score each dependency's risk, remove what you do not
use, upgrade deliberately, and let the standard library do more of the work.

## When to use

- A security/supply-chain audit is requested, or a CVE appeared in the
  tree.
- Before adopting a new dependency, or during dependency review in PRs.
- Build times, bundle sizes, or license exposure need reduction.
- Planning a major-version upgrade or lockfile cleanup.

## When not to use

- Running the vulnerability *response* process — that is security domain
  territory; this skill covers analysis and planning.
- Code-level refactoring after removing a dependency — use `refactoring`.
- Troubleshooting a broken local install — debug the build first, then
  audit.

## Prerequisites

- Lockfiles committed (`package-lock.json`, `poetry.lock`, `Cargo.lock`,
  `go.sum`, `uv.lock`, ...).
- A build + test run available to validate removals and upgrades.
- Standards: ../../../standards/engineering-standards.md.

## Procedure

1. **Generate the inventory.** Full tree, not just direct deps:
   ```bash
   npm ls --all            # or: pnpm ls --depth Infinity
   pip list && pipdeptree  # python
   cargo tree              # rust
   go mod graph            # go
   mvn dependency:tree     # maven
   ```
   Record direct count, transitive count, duplicate versions, and the
   date — the inventory is a snapshot for comparison.
2. **Score each direct dependency** — 0-2 per axis, sum 0-10, act at >= 4:
   - Score only measured figures (audit/OSV tool output, registry data);
     an axis you could not measure is recorded `unassessed` with the
     reason — never scored 0 by assumption [method adapted from
     trailofbits/skills supply-chain-risk-auditor, CC-BY-SA-4.0,
     re-expressed].
   - *Maintenance*: last release > 12 months with an open bug pile → 2;
     active monthly → 0.
   - *Known CVEs*: any unresolved high/critical in this version range → 2
     (check ecosystem advisories: `npm audit`, `pip-audit`, `cargo audit`,
     OSV scanner).
   - *Transitive weight*: > 50 transitive packages or 5+ duplicated
     versions → 2.
   - *License*: not in the allowlist (MIT / Apache-2.0 / BSD / ISC) → 2;
     unknown → 2.
   - *Usage depth*: imported in <= 1 module for a small utility → 1.
3. **Detect removal candidates.** Unused deps: `depcheck`/`knip` (npm),
   import-graph checks (python), `cargo udeps` (rust, nightly),
   `go mod tidy` (go). Verify each candidate by removing it and running
   build + tests before deleting the manifest entry.
4. **Check licenses.** Enforce the allowlist in CI (`license-checker`,
   `pip-licenses`, `cargo deny`). Copy-left in a linked library is a
   finding; in a dev-only tool it may be acceptable — record the call.
5. **Plan upgrades as a major-version ladder.** Never skip majors:
   v2 → v3 → v4, one major per PR, green before the next rung. Read the
   migration guide, update call sites, deprecate old paths via
   expand-contract (see `refactoring`). Batch minor/patch upgrades weekly;
   majors one at a time.
6. **Keep lockfiles healthy.** Lockfile updated in the same PR as the
   manifest; no `latest` or floating ranges in manifests; regenerate only
   deliberately (review the diff); bot PRs (renovate/dependabot) merged or
   dismissed within a week — a stale lockfile rots the whole audit.
7. **Replace heavy deps with stdlib when the fit is real.** Replace when
   the stdlib covers >= 80% of the used surface and usage is small. Keep
   when the dependency encodes hard domain logic, edge cases, or compliance
   behavior you would re-implement badly. Estimate honestly: write the
   15-line version first; most heavy deps earn their keep, some don't.
8. **Re-run the audit on triggers:** new major dependency, quarterly
   cadence, or any new high CVE in the tree.

### Risk scoring example

| Dependency        | Maint | CVE | Transitive | License | Usage | Total | Action                   |
|-------------------|-------|-----|------------|---------|-------|-------|--------------------------|
| `left-pad-clone`  | 2     | 0   | 0          | 0       | 1     | 3     | Replace with stdlib pad  |
| `old-db-driver`   | 2     | 2   | 1          | 0       | 0     | 5     | Upgrade now (>= 4)       |
| `http-framework`  | 0     | 0   | 2          | 0       | 0     | 2     | Keep; monitor            |

## Decision guidance

| Question                                      | Guidance                                           |
|-----------------------------------------------|----------------------------------------------------|
| New dependency proposed in a PR               | Score before merge; >= 4 needs written justification |
| High CVE in a transitive dependency           | Upgrade path first; pin/patch-fork only as last resort |
| Two dependencies solve the same problem       | Keep the smaller, better-maintained one; migrate   |
| Major upgrade risky but score forces it       | Ladder majors; contract tests green per rung       |
| Lockfile conflicts across branches            | Regenerate once, review the diff, document policy  |
| "It's just a tiny utility dependency"         | Score anyway; tiny deps caused famous breaks       |

## Verification

- Inventory snapshot stored with a date; counts compared to the previous
  audit.
- Every dependency scoring >= 4 has a ticket with action and owner.
- Audit tooling runs in CI and is green (or findings are ticketed).
- License allowlist check passes; exceptions documented.
- Removed candidates verified by a green build + test run — not just grep.

## Failure handling

- Critical CVE with no upstream fix: pin a patched transitive version
  (overrides/resolutions), open the upstream issue, set a removal date for
  the pin.
- Upgrade breaks the build at a rung: stop; fix or wrap via adapter (see
  `refactoring`) — do not skip ahead hoping the next major resolves it.
- Removal breaks a hidden consumer: restore, add an import-lint/test that
  catches the usage, then re-attempt removal.

## Limitations

- Scoring is heuristic; a quiet dependency can still be a single point of
  failure — check download metrics and bus factor for critical-path deps.
- Transitive trees regenerate; the inventory is a snapshot, not a contract.
- Stdlib replacement has its own cost (tests, maintenance) — apply
  judgment, not zealotry.

## Completion criteria

- Dated inventory produced; direct/transitive counts recorded.
- Risk scores computed for all direct dependencies; >= 4 items ticketed.
- License and audit checks green in CI.
- An upgrade ladder exists for every outdated critical dependency.
- Removal candidates verified, then removed or explicitly kept with reason.

## References

- ../../../standards/engineering-standards.md
