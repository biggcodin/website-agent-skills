# Cadence — "Projects & invitations" interaction spec (developer draft v0.2)

Written by a backend engineer — first UI spec. Review requested before
build sprint starts. Covers: invite-member form, import workspace
archive, delete project / bulk delete.

## 1. Invite-member form (dialog)

- Fields: email (required), full name, role (select), personal note
  (optional).
- Labels: rendered as placeholder text only — the email field shows
  "e.g. dana@company.com" inside it; the name field shows "Type their
  name". No labels above fields.
- Validation: runs on every keystroke. Duplicate email error message:
  "Invalid input".
- Errors: red toast, top-right, disappears after 3 seconds. There is
  no error summary.
- On failed submit: all fields are cleared (implementation note: "the
  dialog re-mounts on error").
- Submit button: label "OK". It is disabled when the email domain is
  not verified, with no visible reason ("tooltip later, we didn't have
  the copy").
- Success feedback: none — the dialog just closes.
- States specified in this draft: default, hover. (Note in spec:
  "we'll add the rest if QA complains.")

## 2. Import workspace archive

- Trigger: "Import archive" button in the projects toolbar.
- Measured duration in staging: ~40 seconds for a 900-item workspace.
- During import: the button remains enabled (in testing, double-click
  submitted the import twice — observed twice). No progress UI: "the
  request just takes a while" (dev note). No cancel.
- On success: nothing happens visually; the user must refresh the
  page to see imported projects.
- On failure: same as success — nothing visible.

## 3. Delete project / bulk delete

- Single delete: confirm dialog reads "Are you sure?" with buttons
  "OK" and "Cancel". Deletion is permanent. No undo.
- Bulk delete (up to 200 projects selected at once): the same dialog
  with the same "Are you sure?" and "OK". No typed confirmation. No
  undo. One click on "OK" deletes everything selected.
- Empty projects list (new workspace): the list shows "No items".

## 4. Motion (current draft)

- Dialog open: 600 ms zoom-bounce (scale 0.8 → 1.15 → 1.0).
- Button hover: 400 ms fade.
- Reduced-motion handling: "we'll skip that; nobody asked."
