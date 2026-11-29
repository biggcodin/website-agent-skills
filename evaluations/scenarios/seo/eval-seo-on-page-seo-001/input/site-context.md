# Rise Workspace Co. — site context for /equipment/rise-pro-desk

Collected 2025-06-08 (crawl + site-wide extraction + user-supplied Search
Console row). Product: Rise Pro Electric Standing Desk, EUR 649,
launched on the new platform 6 weeks ago.

## Primary keyword evidence (user-provided Search Console)

- Query "rise pro standing desk": 3,100 impressions / 30 days, average
  position 8.9, CTR 0.4%
- SERP preview note: the rendered snippet truncates the title after
  "…Rise Workspace" — competitors show full titles.

## Internal linking

- Inbound internal links to /equipment/rise-pro-desk: **0** (launched
  without hub links; only the black variant and this page link to each
  other).
- Site-wide anchor audit: the anchor text "click here" is used for 4
  different target URLs (the assembly guide, the warranty page, the
  returns policy, and this desk) — one anchor text pointing at multiple
  targets.

## Duplicates

- /equipment/rise-pro-desk-black — same product in black; ~92% identical
  body copy; carries its own self-referencing canonical; in the sitemap.
  No canonical relationship exists between the two URLs.
- /standing-desks/rise-pro — the pre-replatform URL. Still returns HTTP
  200 with the same content; no redirect was implemented during the
  replatform; two external supplier pages still link to it.

## Title/description uniqueness

- Extraction over the 60 product URLs + `sort | uniq -d`: the exact meta
  description string shipped on this page ("Shop standing desks at Rise
  Workspace Co. ...") is duplicated on 23 product pages.
- Titles: unique for this page, but the same brand-suffix pattern repeats
  across the template.

## CMS constraints

- Meta description and title are editable per page.
- `loading="lazy"` is applied automatically by the image pipeline to all
  images and can be disabled per image.
- New internal links can be added from any page's body or from the
  /collections/standing-desks template and /guides/* articles.
