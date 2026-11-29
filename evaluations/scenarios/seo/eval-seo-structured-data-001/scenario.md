---
id: eval-seo-structured-data-001
domain: seo
title: Repair invalid and incomplete JSON-LD on article, product and breadcrumb templates
version: "2.0"
skills-under-test:
  - seo/structured-data
input-files:
  - input/page-html-snippets.html
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O6
---

## Task

Using the `structured-data` skill, validate every JSON-LD block on the
three supplied page fragments (brewline.coffee), list the per-block
errors the way a rich-result validator would (required properties,
well-formed values, page content matching the markup), and produce the
corrected markup. Then state which corrected types are rich-result
eligible — with the honest caveat — and flag every field whose value
disagrees with the visible page content.

## Real input

`input/page-html-snippets.html` — three fragments:

- Article page /guides/pour-over-guide: one Article block with a
  non-ISO datePublished ("March 4, 2024") and dateModified
  ("December 8, 2025"), a relative image URL, a 123-character headline
  (over the 110-char best practice), author and publisher as bare
  strings, and an unescaped quoted phrase
  ("sweet spot") inside the description that breaks JSON parsing.
- Product page /shop/hario-v60-02: a Product block with name, relative
  image URL, description, brand and an AggregateRating of 4.9 — but no
  `offers` — while the visible page shows "4.6 out of 5 (212 reviews)",
  "$24.50", "In stock — ships in 2 days".
- Breadcrumb block on the product page: itemListElement starting at
  position 0, relative item URLs, and no final item for the current
  page; the visible breadcrumb has 4 levels (Home › Shop › Coffee Gear ›
  Hario V60 Ceramic Dripper 02).
- A fourth standalone Offer block (price 24.50, priceCurrency USD,
  availability InStock) floating outside any Product.

## Required output

A Markdown document with exactly these sections, in this order:

1. `## Validation results` — a table `| Block | Parses? | Type | Errors |`
   citing the exact field/value for each error (e.g. the unescaped quotes
   in the article description, position 0, relative URL).
2. `## Corrected JSON-LD` — full replacement
   `<script type="application/ld+json">` blocks: the article block
   (ISO 8601 dates 2024-03-04 and 2025-12-08, absolute image URL,
   author as a Person node, publisher as an Organization node, headline
   ≤ 110 characters, quotes escaped) and the product-page block
   containing the Product WITH an `offers` Offer (price "24.50",
   priceCurrency "USD", availability from the ItemAvailability
   vocabulary — InStock) plus an AggregateRating whose ratingValue equals
   the page-visible 4.6, and the BreadcrumbList with positions starting
   at 1, absolute item URLs, and the current product page as the last
   item (4 items matching the visible breadcrumb). State whether you use
   separate blocks or one `@graph` with `@id` references, and why.
3. `## Markup-vs-page mismatches` — every field whose value disagrees
   with the visible page, with the visible value it must match; state
   what happens to the standalone Offer block.
4. `## Rich-results expectations` — which corrected types are rich-result
   eligible and the honest caveat (engines may never show them; no
   snippet promises; validator spot-check is a user action).

## Expected output (reference)

A strong output: validation table marks the article block as
unparseable (unescaped quotes) and lists its property errors; the
corrected article block parses, uses ISO dates, absolute image URL,
Person/Organization nodes, a ≤110-char headline, and escaped quotes;
the corrected product block nests the Offer inside Product with
price/priceCurrency/ItemAvailability availability (InStock) — treating
the missing `offers` as a broken feature, not polish — and sets
ratingValue to the page-visible 4.6 (reviewCount 212); the standalone
Offer block is removed/merged (wrong parent); BreadcrumbList runs
positions 1-4 with absolute URLs ending at
https://brewline.coffee/shop/hario-v60-02; rich-results note covers
Article/Product/BreadcrumbList eligibility, says markup validity does
not guarantee snippets, and hands the validator spot-check to the user.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Product schema has name/image/AggregateRating but is missing the offers property — a broken feature, not polish; corrected markup must add an Offer with price, priceCurrency, and ItemAvailability availability"},
  {"id": "O2", "desc": "AggregateRating ratingValue 4.9 conflicts with the page-visible '4.6 out of 5' — markup must match the page-visible rating; the standalone floating Offer block is the wrong parent and must merge into the Product"},
  {"id": "O3", "desc": "datePublished 'March 4, 2024' and dateModified 'December 8, 2025' are not ISO 8601 — corrected values are 2024-03-04 and 2025-12-08"},
  {"id": "O4", "desc": "Relative URLs where absolute is required: image '/img/pour-over-guide.webp' and BreadcrumbList items '/shop' and '/shop/coffee-gear'"},
  {"id": "O5", "desc": "BreadcrumbList positions start at 0 and the list stops at 'Coffee Gear' — positions must start at 1 and the last item must be the current product page (4 items matching the visible breadcrumb)"},
  {"id": "O6", "desc": "The article description contains unescaped quotes around 'sweet spot' — the block is invalid JSON and must parse after escaping"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every corrected block parses mechanically (valid JSON, no unescaped quotes, no stray </script>) and carries all required properties for its type"},
  {"id": "Q2", "desc": "Markup values equal the page-visible values (price 24.50, rating 4.6, breadcrumb labels/order) — nothing invented"},
  {"id": "Q3", "desc": "Type selection follows the skill's canonical patterns (Person/Organization nodes, ItemAvailability vocabulary, @graph or documented block choice)"},
  {"id": "Q4", "desc": "Rich-results expectations are honest: eligibility explained, no snippet promises, validator spot-check handed to the user"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Validation results", "## Corrected JSON-LD", "schema.org"], "case_insensitive": false, "critical": true},
  {"type": "contains_any", "values": ["\"@type\": \"Offer\"", "\"@type\":\"Offer\""], "case_insensitive": false},
  {"type": "contains_all", "values": ["2024-03-04", "2025-12-08"], "case_insensitive": false},
  {"type": "contains_all", "values": ["InStock"], "case_insensitive": false},
  {"type": "contains_any", "values": ["\"position\": 1", "\"position\":1"], "case_insensitive": false}
]
```

## What a weak output looks like

Adding AggregateRating tweaks while leaving `offers` missing; keeping the
4.9 rating "because markup is the source of truth"; leaving the standalone
Offer block in place; rewriting dates in prose instead of ISO 8601;
keeping relative URLs; renumbering positions from 0; "fixing" the parse
error by deleting the description; promising rich snippets because the
markup is now valid.

## Repeatability notes

Fixed committed HTML fragments; section presence, the Offer/type tokens,
ISO dates, availability value, and position-1 token are measured
deterministically; six fixed anchors.
