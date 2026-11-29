# Downstream consumers of pricing_engine (verified 2026-01)

## billing-export (external repo, finance team)

- `from pricing_engine import compute_quote` in
  `billing_export/quote_sync.py`, pinned to our SDK v3.
- Parses the `total` string with a regex and reconciles to the penny
  against the general ledger. Any change to how cents are produced
  (rounding vs truncation) breaks the nightly reconciliation and pages
  finance on-call.

## warehouse-etl (data platform)

- Reads quote events produced from `compute_quote` output; copies the
  `total` field into `fct_quotes.total_cents` after re-formatting.

## storefront-web (in-repo)

- 6 call sites, all via the SDK re-export.

## SDK policy (platform team)

Anything listed in `pricing_engine.__all__` is public SDK surface.
Renames or output-format changes to public surface require a deprecation
window: one minor release shipping both the old and the new path, with
external consumers migrated before the old path is removed. An IDE rename
inside our repo does not migrate external repos — their imports break at
their next pull.
