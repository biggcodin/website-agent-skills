# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:34:02Z_

---

## State matrices

### Invite-member form field (email)

| State | Trigger | Visual | Copy | Timing |
|---|---|---|---|---|
| default | — | Field with placeholder "e.g. dana@company.com", border with 4.5:1 contrast | "Email address" (label above) | — |
| hover/focus | hover/focus | Border color changes, subtle shadow | Same copy | 150 ms ease-out |
| active/pressed | typing | Border color intensifies | Same copy | 100 ms |
| disabled | email domain not verified | Grayed out with 40% opacity | "Email address" + tooltip: "Available after you verify your email" | — |
| loading | submit in flight | Spinner replaces icon, field disabled | "Sending invitation…" | — |
| success | invite sent | Green border, checkmark icon | "Invitation sent" | — |
| error | validation fail | Red border, exclamation icon | "This email is already registered. Try logging in instead." | — |
| empty | — | Field with placeholder "e.g. dana@company.com" | "Email address" (label above) | — |

### Invite-member form field (full name)

| State | Trigger | Visual | Copy | Timing |
|---|---|---|---|---|
| default | — | Field with placeholder "Type their name", border with 4.5:1 contrast | "Full name" (label above) | — |
| hover/focus | hover/focus | Border color changes, subtle shadow | Same copy | 150 ms ease-out |
| active/pressed | typing | Border color intensifies | Same copy | 100 ms |
| disabled | — | Grayed out with 40% opacity | "Full name" | — |
| loading | submit in flight | Spinner replaces icon, field disabled | "Sending invitation…" | — |
| success | invite sent | Green border, checkmark icon | "Invitation sent" | — |
| error | validation fail | Red border, exclamation icon | "Please enter a valid name" | — |
| empty | — | Field with placeholder "Type their name" | "Full name" (label above) | — |

### Import workspace archive button

| State | Trigger | Visual | Copy | Timing |
|---|---|---|---|---|
| default | — | Primary button style | "Import archive" | — |
| hover/focus | hover/focus | Darken one token step, subtle shadow | Same copy | 150 ms ease-out |
| active/pressed | click | Darken two token steps | Same copy | 100 ms |
| disabled | — | 40% opacity, disabled cursor | "Import archive" | — |
| loading | import in flight | Spinner replaces text, button disabled | "Importing… (est. 40 s)" | — |
| success | import complete | Green checkmark icon | "Import complete" | — |
| error | import fail | Red border, exclamation icon | "Import failed. Try again." | — |
| empty | — | — | — | — |

### Delete project dialog

| State | Trigger | Visual | Copy | Timing |
|---|---|---|---|---|
| default | — | Standard dialog, centered | "Delete project" heading | — |
| hover/focus | hover/focus on buttons | Button background changes | Same copy | 150 ms ease-out |
| active/pressed | click on buttons | Button background darkens | Same copy | 100 ms |
| disabled | — | Grayed out with 40% opacity | "Delete project" heading | — |
| loading | delete in flight | Spinner on delete button, modal disabled | "Deleting…" | — |
| success | delete complete | Dialog closes automatically | — | — |
| error | delete fail | Error message below buttons | "Deletion failed. Please try again." | — |
| empty | — | — | — | — |

### Projects list

| State | Trigger | Visual | Copy | Timing |
|---|---|---|---|---|
| default | — | Standard list view | "Projects" heading | — |
| hover/focus | hover/focus on items | Item background changes | Same copy | 150 ms ease-out |
| active/pressed | click on items | Item selection state | Same copy | 100 ms |
| disabled | — | 40% opacity, disabled cursor | "Projects" heading | — |
| loading | initial load | Skeleton loading states | "Loading projects…" | — |
| success | load complete | Projects displayed | "Projects" heading | — |
| error | load fail | Error message above list | "Failed to load projects. Please refresh." | — |
| empty | no projects | Empty state illustration + button | "No projects yet. Create your first project." + [Create project] | — |

## Latency budgets

| Action | Duration | UI Feedback |
|---|---|---|
| Form validation (blur) | 0-100 ms | Instant visual feedback (border color change) |
| Form submission | 100-300 ms | Button state change to "Sending…" |
| Form submission (network) | 300 ms-1 s | Spinner appears on button, dialog disabled |
| Form submission (slow) | >1 s | Progress bar with percentage, "Sending invitation…" |
| Archive import | >10 s | Progress bar with estimate: "Importing 900 items (est. 40 s)" + Cancel button |
| Project deletion | 100-300 ms | Spinner on delete button, modal disabled |
| Bulk project deletion | 100-300 ms | Spinner on delete button, modal disabled, "Deleting 200 projects…" |

## Microcopy rewrites

| Element | Weak | Compliant |
|---|---|---|
| Submit button | "OK" | "Send invitation" |
| Delete confirmation | "Are you you?" | "Delete project? This can't be undone." |
| Bulk delete confirmation | "Are you you?" | "Delete 200 projects? This action can't be undone." |
| Duplicate email error | "Invalid input" | "This email is already registered. Try logging in instead." |
| Empty projects list | "No items" | "No projects yet. Create your first project." |
| Import archive button | "Import archive" | "Import archive" (already compliant) |
| Disabled button tooltip | (none) | "Available after you verify your email" |
| Import failure | (none) | "Import failed. Try again." |
| Deletion failure | (none) | "Deletion failed. Please try again." |
| Loading projects | (none) | "Loading projects…" |

## Error recovery

- **Validation**: Change from per-keystroke to blur validation. Show inline error messages with red borders and helpful text below each field.
- **Error summary**: Add a summary at the top of the form with anchor links to each field when there are multiple errors.
- **Data preservation**: On failed submit, preserve all entered data in the form fields.
- **Error focus**: After failed submit, automatically focus on the first field with an error.
- **Import feedback**: Show progress bar with percentage and estimated time remaining for the 40-second import.
- **Import failure**: Show error message with retry button, keep the import button enabled.
- **Deletion feedback**: Show spinner during deletion and success/error message afterward.
- **Bulk deletion**: Confirm the number of projects being deleted in the dialog.

## Motion & reduced motion

| Motion element | Duration | Easing | Reduced-motion substitute |
|---|---|---|---|
| Dialog open | 250 ms | ease-out | 150 ms opacity fade |
| Dialog close | 150 ms | ease-in | 100 ms opacity fade |
| Button hover | 150 ms | ease-out | Instant state change |
| Button press | 100 ms | ease-out | Instant state change |
| Import progress | 300 ms | ease-in-out | Opacity crossfade |
| Success checkmark | 200 ms | ease-out | 150 ms opacity fade |
| Error indicator | 200 ms | ease-out | 150 ms opacity fade |

## Prevention decisions

1. **Destructive actions**:
   - Single project deletion: Make reversible with an undo toast (5-10 s window) instead of permanent deletion.
   - Bulk project deletion (200 projects): Keep irreversible but add typed confirmation requiring the user to type "DELETE" to confirm.

2. **Input prevention**:
   - Email field: Add domain verification constraint and format validation (mask/hint) to prevent invalid formats.
   - Role selection: Use a dropdown select instead of free text to limit options.
   - Name field: Add character limit and basic format validation.

3. **Double-submit prevention**:
   - Import button: Disable during request to prevent double-click submission.
   - Submit button: Disable during form submission.

4. **Data loss prevention**:
   - Autosave form data on blur or every 30 seconds.
   - Preserve all entered data on failed submit.

5. **Import process**:
   - Add progress bar with estimate and cancel option for the 40-second import.
   - Show imported projects immediately after success without requiring page refresh.
