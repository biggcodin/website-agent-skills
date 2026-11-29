# Evaluation record: eval-security-supply-chain-security-001

- **Scenario**: Supply-chain audit of a storefront repo with stale lockfile and injectable CI pipeline
- **Domain**: security
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O4
- **Skills under test**: security/supply-chain-security
- **Executed (UTC)**: 2026-11-29T20:24:19Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 1.00 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] contains_all: all values present
- [PASS] regex_count: count=14, expected [5,150]
- [PASS] contains_any: present: ['by sha']
- [PASS] word_count_between: words=106, expected [25,250]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | lodash | 4.17.15 | CVE-2021-23337 (4.17.21), CVE-2021-23336 (4.17.21) | Medium: Widely used but outdated | None | Medium: Critical CVEs, needs upgrade |
| O2 | identified | 1.0 | cross-orign | ✗ Incorrect | **High** - likely "cross-origin" misspelling | No matching org | **CRITICAL: Typosquat candidate** |
| O3 | identified | 1.0 | fancy-logger | 2.1.0 | None | Low: Has install script, infrequent updates | postinstall | High: Unnecessary script execution |
| O4 (CRITICAL) | identified | 1.0 | echo "PR: ${{ github.event.pull_request.title }}" >> pr-note.txt |
| O5 | identified | 1.0 | Lockfile exists but is inconsistent with package.json (express version mismatch) |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Every direct dependency gets a register row with version, advisories, health, scripts, and a verdict |
| Q2 | identified | 1.0 | CVE rows cite affected and fixed versions from advisory data and distinguish direct vs transitive upgrade paths |
| Q3 | identified | 1.0 | Pipeline findings quote the offending config line and give a concrete proposed diff, not just a description |
| Q4 | identified | 1.0 | Advisory data fails closed (treated as affected until proven otherwise) and no public-registry probing is suggested |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
