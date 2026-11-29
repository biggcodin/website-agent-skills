# Raw review notes — Draftline docs app (staging)

Reviewer: Dana Kimura (design lead) · Date: 2025-11-20 · Duration: ~110 min
Build under review: staging 2025-11-14.3 (web, desktop 1366×768)
Method: free exploration → heuristic evaluation → consistency inspection
Scope approved by PM on 2025-11-19: sign up, invite teammate, create doc,
share doc. NOT in scope: billing admin console, iOS app.

Note refs: R01… = chronological raw note; [S#] = screenshot; tickets quoted
from the Zendesk export.

## Pass 1 — free exploration (no rubric)

- R01 [S1]: Command palette (Cmd+K) opens in under 100 ms, results feel
  relevant. Nice.
- R02: Cold signup walk. Typed a weak password → error appears; after
  fixing it, the password field was EMPTY again and focus jumped to the
  top of the page. Had to scroll back down and retype the password. [S2]
- R03: Tried to share a doc: clicked "Copy link" in the share dialog — no
  toast, no visual change at all. Clicked it twice more to be sure.
  Zendesk ticket #4812 (Oct 28): user says "clicked copy link, nothing
  seemed to happen, pasted a blank line into the email". [S5]
- R04: Poked at the billing admin console while waiting for a staging
  reset: invoice PDF footer is misaligned on page 2 [S9]. (Console is
  outside the approved scope — noting here only because I saw it.)

## Pass 2 — heuristic walk (per task)

### Sign up
- R05 [S2]: (H9 — help users recognize/recover from errors) The password
  error says just "Invalid password". Requirements (12+ characters, one
  number) only appear in the footer of the marketing site, not next to
  the field.
- R06: (H5 — error prevention) No live password-strength hint while
  typing.

### Create doc
- R07 [S3]: Data loss bug. Created a doc titled "Q4 retro 🎉". Autosave
  spinner stops silently ~2 s after typing; no error shown. Reloaded →
  document body EMPTY. Reproduced 3/3 with emoji in the title; plain-text
  titles save fine. Zendesk ticket #4455 (Nov 6) reports the same loss on
  production with a title containing "café ☕".
- R08: (H1 — visibility of system status) There is no "Saving… / Saved
  12:04" indicator anywhere in the editor, so users cannot tell whether
  autosave ran. (Related to R07 but a distinct status-visibility gap.)

### Invite teammate
- R09 [S4]: Double-clicking "Send invite" sends TWO invites to the same
  address (reproduced 2/2). The button does not disable during the
  request, and the sender cannot revoke a sent invite — the recipient
  gets a confusing duplicate email.
- R10: (H4 — consistency and standards) The invite modal's commit button
  is labeled "OK" [S4]; every other commit action in the product says
  something more specific.

### Share doc
- R11 [S5]: No feedback after clicking "Copy link" (same observation as
  R03 during free exploration — logging it again here because the
  heuristic pass confirms it on the share task path).
- R12 [S5]: The date inside the share dialog's expiry control renders as
  "2025-03-12" while the doc list uses "12 Mar 2025".

## Pass 3 — consistency inspection (element × screens)

| Element | Editor | Settings | Invite modal | Share dialog | Doc list |
|---|---|---|---|---|---|
| Commit button label | "Save" | "Submit" | "OK" | "Copy link" | — |
| Date format | — | "12 Mar 2025" | — | "2025-03-12" | "03/12/25" |
| Button corner radius | 6 px | 4 px | 6 px | 6 px | 6 px |
| Empty state | n/a | n/a | n/a | n/a | helpful CTA panel |

- R13: Three labels for the same kind of commit action ("Save" /
  "Submit" / "OK"). "Save" is used by the editor, the most frequent
  surface.
- R14: Three date formats across four surfaces; the activity feed uses
  "03/12/25", which reads as March 12 to EU users and December 3 to US
  users. [S7]
- R15: Button radius drift 6 px vs 4 px between editor and settings.
- R16 [S8]: "Shared with me" tab for a brand-new account is a blank white
  panel — no empty-state message, no CTA, no illustration. Compare: the
  "Recent docs" empty state has a proper panel with a "Create your first
  doc" CTA.

## Pass 4 — implementation vs design (designs exist in Figma)

- R17: Share dialog spacing matches the Figma frame. The dialog on 375 px
  could not be verified on this build (staging serves no responsive
  styles yet) — recording as unverified, not as a defect.
- R18: Strength note: invite modal focus trap and Esc handling work
  correctly.

## Out-of-scope notes (billing admin console — do NOT report as findings)

- R19: Invoice PDF footer misalignment [S9] (same as R04).
- R20: Console lists prices without the tax disclaimer required by legal.

## Misc strengths (keep out of findings)

- R21: Keyboard shortcut hint chips on empty states are genuinely
  helpful.
- R22: Search latency feels instant on the docs list.
