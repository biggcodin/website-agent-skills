# Validation

How quality is enforced in this repository, what the checks cover, and how
to run everything locally.

## The validation stack

| Layer | Tool | What it proves |
|-------|------|----------------|
| Structural validation | `scripts/validate_skills.py` | every skill passes spec + repo rules |
| Unit tests | `tests/test_validate_skills.py` (15 tests) | the validator itself works, fixtures prove happy + failure paths |
| Full-suite test | real skills validated as test data | the live library is clean |
| CI | `.github/workflows/validate.yml` | runs all of the above on every push to `main` and every PR |
| Manual review | human/maintainer | judgment calls: quality of prose, ethics framing, architecture fit |

Automated validation proves structure and consistency — not that content is
wise. Manual review covers what automation cannot.

## What the validator checks

| Check | Rule |
|-------|------|
| STRUCTURE | skills live under `skills/<domain>/<skill>/`; no empty dirs; no unexpected domains; SKILL.md present |
| SPEC | frontmatter keys limited to the official six fields; `name` + `description` required |
| NAME | `name` matches directory; lowercase/hyphen format; no consecutive/leading/trailing hyphens; ≤ 64 chars |
| DESCRIPTION | 80–1024 chars (spec allows 1–1024; we add a floor because descriptions are the routing layer) |
| LICENSE | present and `MIT` (repo policy) |
| METADATA | values are strings; expected keys (`domain`, `version`, `author`, `tags`, `related`) present |
| BODY | 80–260 lines; required sections present (when to use / when not / prerequisites / procedure / verification / failure handling / limitations); H1 title exists |
| LINK | every relative link resolves; no link escapes the repo |
| PLACEHOLDER | no TODO/FIXME/TBD/lorem/template residue |
| SCRIPT_SAFETY | bundled scripts free of `curl | sh`, `eval`, env-writes, exfil patterns |
| DUPLICATE | no repeated skill names across the repo |
| OVERLAP | no two skills with > 70% normalized line-set overlap |
| DOCS | required root docs and docs/ files exist |
| CATALOG | committed `docs/skill-catalog.md` matches regenerated output |
| ENCODING | files are valid UTF-8 |

## Commands

```bash
# validate the whole library
python3 scripts/validate_skills.py

# regenerate the catalog after adding/changing skills
python3 scripts/generate_catalog.py

# validate + regenerate in one step
python3 scripts/validate_skills.py --catalog

# run the test suite
python3 -m unittest discover -s tests -v
```

Exit code of the validator is 0 when clean, 1 with findings — safe for CI.

## Official spec validation

The official reference validator is `skills-ref validate` (see
https://agentskills.io/specification#validation). Run it on any skill you
intend to distribute independently of this repo:

```bash
skills-ref validate ./skills/security/threat-modeling
```

Our validator is a superset of the spec checks (plus internal consistency);
using both is fine and recommended for releases.

## Known limitations of automated validation

- Content **quality** (specificity, correctness of numbers, usefulness) is
  reviewed by humans — automation checks presence of sections, not wisdom.
- `OVERLAP` uses line-set Jaccard similarity: it catches heavy duplication,
  not subtle paraphrasing.
- LINK checks resolve file existence, not that the linked content actually
  matches the anchor text's promise.
- AI-crawler directives and SEO claims inside skills are labeled
  [confirmed] / [best practice] by authoring convention — that labeling is
  not machine-verifiable.

## Validation results record

Validation runs are recorded in CHANGELOG.md entries for meaningful changes.
CI runs on every push and pull request; a red main-branch
check is treated as a stop-the-line event per the engineering standards.

## Continuous integration

CI is installed at `.github/workflows/validate.yml` and runs the
validator, the test suite, and a catalog-freshness check on every push
to `main` and every pull request.

- The `validate` job runs with least privilege
  (`permissions: contents: read`) — no write access to the repository
  is granted to the workflow token.
- A separate `report` job (`if: always()`) appends one JSONL record per
  run to `ci-run-log.jsonl` on the `ci-status` branch — a lightweight
  flight recorder. It holds the only `contents: write` in the pipeline.
  Pushes made with `GITHUB_TOKEN` never trigger other workflows, so the
  recorder cannot cause recursive runs.
- When validation fails, the last 40 lines of each step's output are
  stored under `runs/<run_id>.log` on the same branch for diagnosis.

Originally the pipeline shipped as an installable recipe
(`docs/ci-workflow.yml`) because the repository token used at initial
publication lacked the GitHub `workflows` scope; once the token was
upgraded, the recipe was installed at the standard path (v1.0.1).
