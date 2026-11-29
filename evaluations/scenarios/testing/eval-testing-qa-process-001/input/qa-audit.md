# QA process audit — ShopFast (May 2024)

Scope: whole product. Release cadence: weekly (Thursday 18:00 train).
Prepared after two "passed in staging, broke in production" incidents in
April.

## Current definition of done (9 gates, checked per PR)

1. Unit tests written for the whole release
2. All integration tests green
3. Full regression suite green (~3h)
4. Manual pass of all epics (~1h)
5. Code review approved
6. Product sign-off
7. No new blocker defects
8. Performance spot-check
9. Docs updated

Reality: 14 of 20 PRs merged with gates unchecked last month. Developers
report the gate consumes most of an afternoon and "someone always merges
anyway".

## Environments

| Environment | Owner | Data policy | Refresh |
|---|---|---|---|
| Local/CI | platform team | synthetic | every run |
| Staging | none | refreshed by hand from a production dump, including real customer emails | refreshed when someone remembers |
| Pre-prod | does not exist | — | — |

Staging drift is the suspected contributor in both April incidents.

## Defect backlog (sample for triage review)

| Ticket | Description | Label |
|---|---|---|
| BUG-1183 | Customer deleted a project via two concurrent browser sessions; data unrecoverable | medium |
| BUG-1207 | Footer typo "Refound policy" | medium |
| BUG-1211 | Checkout crashes for Safari 16 users on the payment step | high |
| BUG-1215 | GET /api/cart returns 500 for an empty cart | high |

Labels are chosen by whoever reports the ticket; nobody separates
technical impact from fix order. Median time from report to a label:
6 days.

## Metrics dashboard (what leadership sees)

- test cases executed: 4,812 this sprint
- tests written per sprint: 156
- defects found last release: 87 total, 22 of them in production
- smoke suite: 9 flaky failures across 300 runs last month

## Automation inventory

1,240 automated tests: 310 unit, 372 integration, 558 E2E.
The E2E suite runs 74 minutes and is the largest maintenance cost and
the top source of CI flake.

## Exploratory testing

No exploratory sessions; testers click around before a release.

## Team notes

- Staffing: 2 QA engineers, 11 developers.
- Leadership asks for "a number that tells us if quality is improving".
