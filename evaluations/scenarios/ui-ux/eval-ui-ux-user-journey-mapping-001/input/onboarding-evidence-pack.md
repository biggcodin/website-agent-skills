# Evidence pack — Waveform first-run onboarding (current-state mapping)

Prepared for the onboarding working session on 2025-11-26.
Compiled by Priya N. (PM) from product analytics, Zendesk, and 3 interviews.

## Intended scope inputs (from the kickoff doc)

- Actor: marketing analyst at a 20–50 person company, first-time user.
- Scenario: from signup to first shared dashboard.
- Start trigger: submits the signup form.
- End trigger: first dashboard shared with a teammate OR abandoned >24 h.
- Constraint from the facilitator: the map must fit one page, and the
  flow diagram must fit one mermaid block.

## Funnel — last 30 days (n = 2,412 signups)

| Step | Reached | Notes |
|---|---|---|
| Signup submitted | 100% | |
| Email verified | 78% | 22% never verify; median gap 9 h for those who do |
| Workspace created | 71% | no exit-intent data exists for this step |
| Data source connected | 48% | largest single-step drop; median time on step: 14 minutes |
| First chart built | 41% | |
| Dashboard shared with teammate | 33% | |

Ticket volume (Zendesk, last 30 days): 12 tickets whose subject or body
matches "verification email" — all report "email not received". Emails
are sent from no-reply@waveform.io with the subject "Verify your
Waveform account".

## Interview verbatims (3 × 30 min, 2025-11-12…14)

- V1 — on the connect step (analyst, 35-person agency):
  "I clicked 'Connect data' and got a wall of 31 integration logos in no
  particular order — I couldn't tell which one was mine."
- V2 — on the sample-data path (analyst, retail brand):
  "The sample dataset loaded with one click and I had a chart to show my
  boss the same afternoon."
- V3 — on email verification (marketing manager, SaaS startup):
  "The verification email never arrived. I assumed the product was broken
  and went back to my spreadsheets."

## Observed sessions (2 remote recordings, 2025-11-18)

- OBS-S1: user hovered over four chart types before using "Copy link" to
  share the dashboard; shared successfully on the first try.
- OBS-S2: user found their integration by scrolling the full logo list
  and then locating the entry with browser Ctrl+F (the list has no
  search field).

## Known gaps in the evidence

- The Invite teammates step has NO verbatims, NO tickets, and NO session
  recordings tagged to it. Anything said about it must be labeled as
  inference, not observation.
- No exit-intent data exists for the Workspace created step (see funnel
  notes).

## Cost note (from the growth model)

The 71% → 48% drop at Data source connected is 23% of ALL signups —
about 555 people in 30 days. Each week of delay costs roughly 130
signups stuck at that step.
