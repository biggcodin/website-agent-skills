# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:42:08Z_

---

# Draftline UI/UX Critique Report

Scope: sign up, invite teammate, create doc, share doc  
Date: 2025-11-20  
Reviewer: Dana Kimura (design lead)  
Method: free exploration → heuristic evaluation → consistency inspection  
Build version: staging 2025-11-14.3 (web, desktop 1366×768)  
Out of scope: billing admin console, iOS app

## Executive summary
- The Draftline staging build shows a critical data loss bug in document creation with special characters that needs immediate attention.
- Multiple UI inconsistencies exist across screens, particularly in button labels and date formats.
- Error handling lacks sufficient feedback in several key user flows.
- The build performs well in terms of system responsiveness and keyboard navigation.
- Overall usability is acceptable but requires addressing the top 5 priority fixes before launch.

## Findings

| ID | Screen | Heuristic(s) | Severity | Description with evidence | Recommendation |
|---|---|---|---|---|---|
| F01 | Create doc | H1, H9 | 4 | Data loss bug: When creating a doc with special characters in the title (e.g., "Q4 retro 🎉"), autosave completes silently but the document body becomes empty after reload. Reproduced 3/3 attempts. Zendesk ticket #4455 reports similar issue with "café ☕" title. [S3] | Implement robust autosave with explicit success/failure indicators; add validation for special characters in titles with clear error messages; add recovery option for unsaved content. |
| F02 | Invite teammate | H5 | 4 | Double-clicking "Send invite" button sends TWO invites to the same address (reproduced 2/2 attempts). Button does not disable during request, causing duplicate emails and confusion. [S4] | Disable button during request submission; implement idempotency to prevent duplicate requests; add visual confirmation of successful sending. |
| F03 | Sign up | H9 | 3 | Password error shows only "Invalid password" without specific requirements. Requirements (12+ characters, one number) only appear in marketing site footer, not next to the field. [S2] | Display specific password requirements next to the field; show real-time password strength indicator; highlight which requirement is not met. |
| F04 | Share doc | H9 | 3 | No feedback after clicking "Copy link" in share dialog. Users cannot confirm if action succeeded. Zendesk ticket #4812 reports same issue. [S5] | Add visual feedback (toast notification) when link is copied; temporarily change button text to "Copied!" to confirm action. |
| F05 | Create doc | H1 | 3 | No "Saving... / Saved" indicator in editor, making users uncertain if autosave is working. [S3] | Add visible autosave status indicator in editor corner; show timestamp of last save. |
| F06 | Invite modal | H4 | 2 | Inconsistent commit button labeling: "OK" in invite modal vs. "Save" in editor and "Submit" in settings. [S4] | Standardize button labels to match primary action; use "Send" for invite modal for clarity. |
| F07 | Multiple screens | H4 | 2 | Three date formats across screens: "2025-03-12" in share dialog, "12 Mar 2025" in settings, "03/12/25" in doc list (ambiguous interpretation). [S5, S7] | Implement consistent date format across all screens; use "12 Mar 2025" format for clarity and international readability. |
| F08 | Settings | H4 | 2 | Button corner radius inconsistent: 6px in editor/invite/share vs. 4px in settings. | Standardize button corner radius to 6px across all screens. |
| F09 | "Shared with me" | H7 | 2 | Empty state for "Shared with me" tab is blank white panel with no guidance, unlike "Recent docs" which has proper empty state with CTA. [S8] | Design informative empty state with illustration and clear CTA ("Invite teammates to see shared docs here"). |
| F10 | Invite teammate | H6 | 1 | No keyboard shortcut shown in invite modal for quick submission, though other modals show shortcuts. | Add keyboard shortcut hint (e.g., "Enter to send") in invite modal. |

## Consistency inventory

| Element | Editor | Settings | Invite modal | Share dialog | Doc list | Finding |
|---|---|---|---|---|---|---|
| Commit button label | "Save" | "Submit" | "OK" | "Copy link" | — | Inconsistent (F06) |
| Date format | — | "12 Mar 2025" | — | "2025-03-12" | "03/12/25" | Inconsistent (F07) |
| Button corner radius | 6 px | 4 px | 6 px | 6 px | 6 px | Inconsistent (F08) |
| Empty state | n/a | n/a | n/a | n/a | helpful CTA panel | Inconsistent (F09) |
| Keyboard shortcuts | shown | shown | not shown | shown | shown | Inconsistent (F10) |
| Error messaging | inline | inline | modal | inline | — | Consistent |

## Top-5 priority fixes

1. **F01 - Data loss bug in document creation** (Severity 4)  
   Effort: M (1-2 days)  
   Fix: Implement robust autosave with explicit feedback and validation for special characters in titles.

2. **F02 - Double-invite bug** (Severity 4)  
   Effort: S (<2 hours)  
   Fix: Disable button during request submission and add idempotency.

3. **F03 - Password error messaging** (Severity 3)  
   Effort: S (<2 hours)  
   Fix: Display specific password requirements next to field and real-time strength indicator.

4. **F04 - No feedback on copy link** (Severity 3)  
   Effort: S (<2 hours)  
   Fix: Add toast notification and button text change to confirm action.

5. **F05 - Missing autosave status** (Severity 3)  
   Effort: S (<2 hours)  
   Fix: Add visible autosave indicator with timestamp in editor.

## Appendix

**Severity justifications:**
- F01: Frequency (common), Impact (blocks task), Persistence (recurring) - Rating: 4 (blocking defect)
- F02: Frequency (common), Impact (blocks task), Persistence (recurring) - Rating: 4 (blocking defect)
- F03: Frequency (common), Impact (slows task), Persistence (recurring) - Rating: 3 (repeated confusion)
- F04: Frequency (common), Impact (slows task), Persistence (recurring) - Rating: 3 (repeated confusion)
- F05: Frequency (common), Impact (slows task), Persistence (recurring) - Rating: 3 (repeated confusion)
- F06: Frequency (common), Impact (slows task), Persistence (recurring) - Rating: 2 (inconsistency)
- F07: Frequency (common), Impact (slows task), Persistence (recurring) - Rating: 2 (inconsistency)
- F08: Frequency (rare), Impact (cosmetic), Persistence (one-off) - Rating: 2 (inconsistency)
- F09: Frequency (rare), Impact (slows task), Persistence (one-off) - Rating: 2 (inconsistency)
- F10: Frequency (rare), Impact (cosmetic), Persistence (one-off) - Rating: 1 (cosmetic issue)

**Excluded observations:**
- Billing admin console misalignment (out of scope)
- Invoice PDF missing tax disclaimer (out of scope)
- Command palette performance (strength observation)
- Keyboard shortcut hint chips (strength observation)
- Search latency (strength observation)
- Invite modal focus trap (strength observation)
