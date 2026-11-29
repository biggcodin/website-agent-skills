# Draft plan — CRM migration (previous attempt, marked "needs work")

## Request being planned

Migrate the customer records from the old CRM export (customers-2023.csv,
48,113 rows) into the new CRM staging API, produce a reconciliation
report, and get ops sign-off. Deadline: end of sprint (10 working days).

## Inventory of what already exists (verified by the requester)

- scripts/validate_rows.py — row-validation utility, used in the last
  migration, checks row counts, required fields, and duplicate IDs.
  Confirmed still working.
- docs/crm-field-map.md — field mapping old-CRM → new-CRM, updated last
  month, confirmed current by the CRM team.
- Staging API sandbox access: token path secrets/staging-token, rate
  limit 50 requests/minute.
- customers-2023.csv — the source export, checksum verified.

## Draft plan from the previous attempt (verbatim)

Outcome: (not written yet — we will know done when we see it)

Subtasks:
- T1 | Build the importer, run it, and check the results look right | Depends on: — | parallel-safe: no
- T2 | Write the reconciliation report | Depends on: — | parallel-safe: yes
      (the report pulls the migrated counts from T1's output)
- T3 | Spot-check 10 random customers in the staging UI | Depends on: — | parallel-safe: yes
      (T3 can run anytime, even before T1.)
      Success criteria: spot checks pass.
- T4 | Draft the ops sign-off summary | Depends on: — | parallel-safe: yes
- T5 | Add the risk appendix to the sign-off summary | Depends on: — | parallel-safe: yes
      (T4 and T5 both write signoff.md)
- T6 | Write a new row-validation script for the migrated rows | Depends on: — | parallel-safe: yes

Execution order: "Do T1 through T6 in order; verify everything at the end."

Known gaps flagged by the previous planner: "success criteria are fuzzy
in places and the outcome sentence is missing, but the sequence is right
and we can start T1 immediately."
