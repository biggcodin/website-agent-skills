# Quarterly content-refresh pipeline — working spec v0.3 (draft)

Owner: Content platform team
Status: proposed, not yet reviewed
Scope: refresh the 140 pages of product documentation each quarter —
find outdated sections, rewrite them, review, publish.

## Phases (as currently sketched)

### Phase 1 — Research
Three researcher agents run in parallel over the docs corpus.
Brief for each researcher: "look at the docs and tell us what is outdated."
Each researcher writes its findings directly into shared file `findings.md` (append mode).
We give all three the same one-line brief and assume they will figure out
the output format themselves.

### Phase 2 — Draft
Phase 2 picks up what Phase 1 found and drafts updates.
One drafter agent; it reads `findings.md` and edits the page files.
No artifact or format is specified for the research-to-draft handoff; the
drafter "just reads what is there".

### Gate (after drafting)
After drafting: if quality seems fine, continue to review.

### Phase 3 — Review
Reviewer agent checks the drafted pages.
The reviewer receives the full Slack thread history for context (about
3,000 lines) so it "knows the discussion". No other inputs are listed.

### Checkpoint
A human approves the temporary folder name before Phase 3.

### Phase 4 — Staging build
Build the staging site from the reviewed pages.

### Phase 5 — Publish
Phase 5 publishes all refreshed pages to production.
No approval step is planned before this; the pipeline "just runs through".

## Notes

- Merging: after Phase 1 we combine the three researchers' outputs; if two researchers disagree, include both versions so readers can choose.
- Acceptance checks: none written for any phase output. The reviewers
  "know good docs when they see it".
- Testing the design: We will fix issues when they appear in the first
  real run.
- Why shared findings.md: "simpler than three files, and the drafter
  reads one file instead of three".
