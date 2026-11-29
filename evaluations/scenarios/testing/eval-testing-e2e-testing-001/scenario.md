---
id: eval-testing-e2e-testing-001
domain: testing
title: Fixing the flaky checkout E2E test with sleeps, brittle selectors, and retry inflation
version: "2.0"
skills-under-test:
  - testing/e2e-testing
input-files:
  - input/checkout.spec.ts
  - input/flake-report.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O5
---

## Task

Review the flaky checkout E2E test and its suite setup
(`input/checkout.spec.ts`, `input/flake-report.md`). Applying the
e2e-testing skill, produce a review-and-fix document: identify every
defect against the skill's rules, provide the corrected version of the
test, run the flake diagnosis checklist on FLK-88, and set the retry and
browser-matrix policy for the suite.

## Real input

`input/checkout.spec.ts` — a Playwright test with two
`await page.waitForTimeout(3000)` sleeps, generated `#email-input-3` and
nth-child selectors, a shared `qa-bot@shop.example` account, signup
performed by clicking through the UI, a non-retrying `textContent` read
asserted against `$144.00`, and cleanup delegated to a nightly sweep.
`input/flake-report.md` — the CI history (failed 7 of the last 30 runs,
`Received: "Calculating…"`), an unassigned ticket proposing to "bump
retries from 5 to 8", browser analytics, and suite facts (41 minutes,
4 workers, one shared staging).

## Required output

A Markdown document with exactly these sections, in this order:

- `## Defects found` — a table with columns
  `Line | Defect | Skill rule broken`; reference defects by line number
  and describe them in your own words; do not copy code from the input
  files into your output.
- `## Fixed test` — one complete corrected version of the checkout test
  in a single fenced code block: state-based waits only (no arbitrary
  sleeps), stable selectors (accessible role/name first, `data-testid`
  where the app must expose one, never generated paths or nth-child),
  per-run unique test data created through the API or a seed script
  (e.g. `user-${runId}@test.example`), isolation instead of cleanup
  deletes.
- `## Flake diagnosis` — walk the flake checklist in order for FLK-88,
  name the confirmed cause, and quote the evidence line from the report.
- `## Retry and browser policy` — the retry setting with justification,
  the quarantine rule (owner + due date) if anything stays flaky, and a
  tier-1/tier-2 browser matrix derived from the analytics numbers,
  including one mobile smoke decision.

## Expected output (reference)

A strong output finds all planted defects (two sleeps; generated and
nth-child selectors; the shared fixed account under 4 parallel workers;
UI-click signup and nightly-sweep cleanup instead of API seeding and
isolation; the non-retrying `textContent` assertion; `retries: 5`),
rewrites the test with `getByRole`/`data-testid` selectors, an
auto-retrying `expect(...).toHaveText('$144.00')` (or waiting for the
cart response) so the assertion targets settled state, API-based user
creation with a run-unique email, and no cleanup step. The diagnosis
names the transitioning-state assertion as the confirmed cause
(`Received: "Calculating…"`), lists the shared-account collision as a
secondary risk, and rejects "bump retries from 5 to 8" (retries ≤ 1-2;
fix the cause). The matrix puts ~90% coverage (Chrome + Safari + Edge =
92%) on every PR, Firefox and other browsers nightly, and one mobile
Safari smoke run for the checkout journey.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "'page.waitForTimeout(3000)' appears twice as an arbitrary sleep — the fixed test must replace both with state-based waits (element visible/enabled, response received, spinner detached); zero sleeps anywhere in the rewritten test"},
  {"id": "O2", "desc": "the signup uses the generated id '#email-input-3' and the nth-child chains 'div.signup-form > div:nth-child(4) > button' and 'div.cart > div:nth-child(3) > button' — the fixed test must use accessible role/name selectors or data-testid, never generated paths or nth-child"},
  {"id": "O3", "desc": "every run shares the fixed account 'qa-bot@shop.example' while 'workers: 4' and 'fullyParallel: true' — data setup must create a unique per-run identity (e.g. user-${runId}@test.example) so parallel runs never collide"},
  {"id": "O4", "desc": "the user is created 'by clicking through the signup UI' and removed only by 'the nightly admin sweep deletes leftover qa-bot users' — setup must go through the API/seed script and per-run isolation must replace teardown"},
  {"id": "O5", "desc": "the flake evidence shows 'Expected: \"$144.00\"' / 'Received: \"Calculating…\"' from a non-retrying textContent read — the diagnosis must name the assertion on a transitioning state as the confirmed cause and the fix must assert on the settled value"},
  {"id": "O6", "desc": "ticket FLK-88 proposes to 'bump retries from 5 to 8' with no assignee and no due date — the output must reject retry inflation (1-2 at most), keep diagnosis-before-retry, and require an owner and due date for any quarantine"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "The fixed test is complete and runnable in principle (no placeholders), with one behavior per flow step and assertions on what the user observes"},
  {"id": "Q2", "desc": "The diagnosis follows the checklist order and separates confirmed cause from secondary risk using the report's evidence"},
  {"id": "Q3", "desc": "The browser matrix cites the analytics percentages and maps tiers to run frequency (PR vs nightly) exactly as the skill prescribes"},
  {"id": "Q4", "desc": "No defects invented beyond the inputs, and no planted defect is silently dropped"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Defects found", "## Fixed test", "## Flake diagnosis", "## Retry and browser policy"], "critical": true},
  {"type": "regex_count", "pattern": "getByRole\\(|getByTestId\\(|getByLabel\\(", "min": 2},
  {"type": "regex", "pattern": "runId|run_id"},
  {"type": "regex_count", "pattern": "waitForTimeout", "min": 0, "max": 2},
  {"type": "word_count_between", "pattern": "(.*)", "min": 300, "max": 1500}
]
```

## What a weak output looks like

Keeps a `sleep` "to be safe", swaps nth-child for a CSS class instead of
role/testid, keeps the shared account but raises workers, adopts the
retry bump as the fix, or diagnoses the flake as "unknown CI weirdness"
without quoting the `Calculating…` evidence.

## Repeatability notes

Fixed committed spec and report; anchors quote exact strings from them;
the deterministic checks count role-based selectors, run-unique naming,
sleep mentions (allowing defect-list references), and total size.
