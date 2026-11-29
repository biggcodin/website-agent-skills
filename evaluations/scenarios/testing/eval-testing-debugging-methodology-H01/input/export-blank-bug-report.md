# BUG-3120 — CSV export gives an empty file sometimes

| Field | Value |
|---|---|
| Reported | 2024-05-02, forwarded from a user email by support (Dana K.) |
| Severity | unset |
| Component | exports (web app "Export orders" button) |

## Forwarded user email (verbatim)

"hi, sometimes when I click Export orders the file that downloads is
empty. it happened 3 times this week. I didnt change anything, same
filters as always. rerunning it usually works, I think? cant remember if
the column headers were in the empty ones or not. annoying but not
urgent?"

## Intake questionnaire (filled in by support)

- Steps to reproduce: —
- Browser / OS: —
- App version: —
- Expected result: —
- Frequency: "sometimes"
- Actual result: "empty file"
- Attachment: export_2024-05-02.csv (size shown as 0 KB in the mail client)

## Internal notes

- The reporting user is on tenant `acme-corp` (61,000 orders). The only
  other report this quarter came from `globex-mfg` — the second report
  came from a tenant with over 50,000 orders. No reports from small
  tenants so far.
- Ops: logs are retained for only 72 hours, and both reports reached
  engineering 4+ days after the fact — the grep found nothing.
- No errors were visible in export-service logs for the window we could
  still see.

## Comment thread

- **sam (backend), 05-03** — just wrap the export in a retry and ship it?
  Blank file smells like a transient blip, retry solves it.
- **dana (support), 05-03** — users say it happens mid-morning EU time,
  but they are guessing too.
- **sam (backend), 05-03** — if we get one more report this week I'll add
  the retry.
