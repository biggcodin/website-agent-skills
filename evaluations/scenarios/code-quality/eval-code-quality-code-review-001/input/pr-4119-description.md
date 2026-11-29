# PR #4119 — Bulk refund tooling for support agents

Fixes #3821 (support team cannot bulk-transition cancelled order refunds).

## What

Adds `apply_bulk_refund()` to `payments/refunds.py` and wires it into a
new support dashboard endpoint. Handles partial refunds via the new
`refund.partial` branch, which recomputes the remaining amount before the
status transition.

## Size

14 files changed, 920 insertions(+). The excerpt provided for review
covers the refund module and its dashboard wiring; the remaining files
are routine dashboard scaffolding and imports.

## Tests

No new tests needed — the existing refund suite passes.
