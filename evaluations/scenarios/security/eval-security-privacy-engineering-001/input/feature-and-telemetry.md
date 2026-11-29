# Feature spec: WishlistShare + Marketing Sync (Q3 launch)

Owner: Growth Engineering · Privacy reviewer: (none assigned)
Jurisdictions served: EU, UK, California, Canada
Status: implementation-complete, privacy review pending before launch

## What the feature does

1. Shoppers can publish a wishlist and share it by link.
2. Shoppers can follow other shoppers' public wishlists.
3. Wishlist activity is synced to marketing platforms for campaign
   targeting and to the AdMetrics analytics pixel.

## Data we collect (profiles table + event pipeline)

| Field | Where | Why (as written by the team) |
|---|---|---|
| display_name | profiles | shown on shared wishlists |
| email | profiles | account identifier; also the marketing key |
| full_date_of_birth | profiles | collected at signup "for a birthday surprise"; the only downstream consumer sets an is_adult boolean |
| geo_lat, geo_lng | events | captured server-side on EVERY product page view "for the fraud-scoring model"; the model was never shipped |
| wishlist_notes | profiles | free-text "notes for yourself"; support reports users often type phone numbers and street addresses here |
| wishlist_items | wishlist_items | product ids + target dates; synced to MailSync for campaigns |

## Third parties

- MailSync (email platform): receives email + wishlist contents on every
  change. Contract note from procurement: "no deletion API; records age
  out after 24 months of inactivity". The weekly batch import re-adds any
  profile still present in the export file.
- AdMetrics (analytics pixel): receives email, geo_lat/geo_lng, product
  id, timestamp on every page view. Contract has no deletion clause.

## Consent UX (signup form)

- One checkbox, rendered PRE-CHECKED by default: "I agree to the Terms of
  Service and to receiving marketing offers and personalized
  recommendations." (A/B test: +18% opt-in when pre-checked.)
- Withdrawal: "email privacy@acme.example; we action requests manually."
  There is no propagation path to MailSync or AdMetrics; the weekly batch
  import re-adds withdrawn profiles until someone remembers to exclude
  them from the export query.

## Storage, retention, deletion

- Postgres `profiles` / `wishlist_items`: rows hard-deleted when an
  account deletion completes.
- `events_warehouse` (BigQuery): raw page-view events including email and
  lat/lng, kept indefinitely ("analytics may want them later").
- Nightly Postgres backups: retained 35 days. Restores do not consult the
  deletion list — a deleted account can reappear from a restored backup.
- Request logs (nginx access log + app JSON logs): full URL including the
  query string. Campaign links carry ?email=<address> when customers
  arrive from email campaigns. Log retention: 400 days.
- Search index (wishlist search): entries rebuilt by a weekly reindex
  job; a deleted item can remain searchable for up to 7 days.

## Export path

GET /v2/me/export returns the requester's profile and wishlists. For
shared wishlists it also includes every follower's display_name and email
("so you can see who followed you").

## Open questions the team logged (unresolved)

- Does the birthday field need the full date? ("legal wasn't consulted")
- Can we stop sending lat/lng to AdMetrics? ("the dashboard filters by
  city anyway")
- Who owns the marketing suppression list? (unknown)
- Is wishlist_notes covered by the privacy notice? (unknown)
