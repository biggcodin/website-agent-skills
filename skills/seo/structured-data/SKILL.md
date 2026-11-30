---
name: structured-data
description: >-
  Implements and validates schema.org structured data as JSON-LD: type
  selection per page purpose, required vs recommended properties,
  Rich-Results-style validation, common authoring errors, and canonical
  patterns for Organization, Person, Article, Product, BreadcrumbList, and
  FAQPage. Use when adding or fixing markup, when rich results fail to
  appear, or during audits of existing schema.
license: MIT
metadata:
  domain: seo
  version: "1.1.0"
  author: website-agent-skills
  tags: structured-data, schema-org, json-ld, rich-results, breadcrumbs, product-schema, feature-support-ledger
  related: aeo-structured-data, technical-seo, on-page-seo
---

# Structured Data (JSON-LD)

Add machine-readable schema.org markup that engines can parse without
ambiguity, and validate it the way rich-result validators do: required
properties present, values well-formed, page content matching the markup.
Markup that describes non-visible content is a spam-policy violation
[confirmed].

## When to use

- Adding markup to any template: article, product, FAQ, organization,
  breadcrumbs.
- Rich results or knowledge-panel data display incorrectly or not at all.
- Auditing existing markup during a technical pass (`technical-seo`).

## When not to use

- Answer-engine-oriented markup strategy (FAQ/QA/speakable as a surface
  play) → `aeo-structured-data`.
- Visible content quality itself → `content-optimization`.

## Prerequisites

- `curl` plus Python 3 for JSON validation; page URLs per template.
- Note: this skill validates markup statically. Rich Results Test and the
  schema.org validator are browser tools — hand the user URLs to spot-check.

## Procedure

1. **Pick types from page purpose** — one primary type per page plus
   supporting types:

   | Page purpose | Primary type | Supporting types |
   |---|---|---|
   | Homepage | `Organization` or `LocalBusiness` | `WebSite` (+ `SearchAction` if site search exists) |
   | Author page | `Person` | `sameAs` profile links |
   | Article/post | `Article` | `BreadcrumbList`, `Organization`/`Person` author |
   | Product | `Product` | `Offer`, `AggregateRating`, `Review` |
   | FAQ page | `FAQPage` | — |
   | Any page | `BreadcrumbList` | matches visible breadcrumb |

2. **Write JSON-LD in a script tag** in `<head>` or top of `<body>`:
   ```html
   <script type="application/ld+json">
   { "@context": "https://schema.org", ... }
   </script>
   ```
   - Use one `@graph` with `@id`-referenced nodes when a page carries
     multiple connected entities (page + org + author + breadcrumbs).
3. **Apply the canonical patterns**:
   - Organization:
     ```json
     {"@type":"Organization","@id":"https://example.com/#org","name":"Example Co",
      "url":"https://example.com/","logo":"https://example.com/logo.png",
      "sameAs":["https://www.wikidata.org/wiki/Q123","https://twitter.com/example"]}
     ```
   - Article: `headline` ≤ 110 chars [best practice], `image` absolute URL
     (≥ 1200 px wide recommended), `datePublished`/`dateModified` ISO 8601,
     `author` as `Person` (or `Organization`), `publisher` referencing the
     `@id` org node.
   - BreadcrumbList: positions start at `1`, each `item` is an `@id`/`url`
     + `name`, last position = the current page.
   - Product: `name`, `image`, `description`, and an `Offer` with `price`,
     `priceCurrency`, and availability from the schema.org `ItemAvailability`
     vocabulary; `AggregateRating` only with real, page-visible ratings.
   - FAQPage: `mainEntity` array of `Question`/`acceptedAnswer` pairs where
     both the questions and answers are visible on the page [confirmed policy].
4. **Validate mechanically** — JSON must parse and blocks must exist:
   ```bash
   curl -s <url> | python3 -c "import sys,re,json; b=re.findall(\
     r'<script type=\"application/ld\+json\">(.*?)</script>', sys.stdin.read(), re.S); \
     [json.loads(x) for x in b]; print(len(b), 'JSON-LD block(s) parsed')"
   ```
   Then check required properties per type against
   [references/schema-types-guide.md](references/schema-types-guide.md)
   (top 15 types with required/recommended property tables).
5. **Check the classic error classes**:
   - Unescaped `"` inside strings → invalid JSON; escape as `\"`.
   - Literal `</script>` inside a string closes the tag early → write
     `\u003c/script\u003e`; escape `<` as `\u003c` generally.
   - Relative URLs (`/img.png`) where absolute is required (`image`, `url`,
     `logo`) → absolutize.
   - Wrong parent: `Offer` must nest inside `Product`/`LocalBusiness`, not
     float standalone; `Question` lives inside `FAQPage.mainEntity`.
   - `BreadcrumbList` positions starting at 0, or missing the final item.
   - Markup describing content absent from the visible page (hidden FAQ,
     phantom ratings) → remove; it violates spam policy [confirmed].
6. **Rich-results reality check** — feature-support-first: before
   recommending any type, check Google's current search-gallery feature
   support; markup on unsupported types still aids machine understanding
   but has no guaranteed visual outcome — say so in the report rather
   than promising snippets. Track type status from a ledger, not memory
   (adapted from AgriciDaniel/claude-seo's deprecated-types ledger, MIT;
   re-verify each entry against Google's docs before relying on it):
   FAQPage rich results fully retired for all sites May 7, 2026 — supersedes
   the 2023 gov/health restriction [confirmed]; HowTo rich results retired
   September 2023; sitelinks
   search box retired November 2024 [confirmed]; claim-review
   Fact-Check Explorer changes in 2025. Ledger entries carry: type,
   status date, what still consumes the markup, and the migration move
   (e.g., genuine Q&A forums → `QAPage`).
7. **Report**: list page → types → missing required properties → errors, in
   the shared report format.

## Decision guidance

| Situation | Action |
|---|---|
| Multiple entity types on one page | Single JSON-LD block with `@graph` + `@id` refs |
| CMS can't edit `<head>` | JSON-LD anywhere in body is acceptable [confirmed] |
| Two ratings sources disagree | Markup must match the page-visible rating |
| Old microdata/RDFa present | Migrate to JSON-LD; don't run both describing the same entity |
| Missing required property (e.g., Product without price) | Treat as a broken feature, not polish |
| Uncertain type fit | Choose the more specific type; avoid redundant nesting |

## Verification

- The parse command prints ≥ 1 block with zero exceptions.
- Every type carries all required properties from the guide file.
- Spot-check one page in Rich Results Test / validator (user action) and
  reconcile any discrepancy with the static audit.
- Markup values equal visible page values (spot-check 3 fields per page).

## Failure handling

- JSON-LD missing entirely: check for JS-injected markup; if markup only
  exists post-render, flag rendering dependency to `technical-seo`.
- Parse command errors on huge pages: fetch just the head section first with
  `curl -s <url> | head -c 200000`.
- Validator disagrees with static audit: prefer the validator output; record
  both.

## Limitations

- Static checks cannot run Google's rich-result logic; eligibility is
  assessed against documented requirements only.
- engines may choose never to show rich results regardless of validity.
- Vendor feature availability changes (e.g., FAQ/HowTo restrictions) —
  re-verify against current engine documentation when it matters.

## Completion criteria

- [ ] Type selection documented per page/template
- [ ] All JSON-LD blocks parse mechanically (zero exceptions)
- [ ] Required properties present; recommended gaps listed
- [ ] All URL values absolute; no `</script>`/quote escaping bugs
- [ ] No markup without visible on-page content
- [ ] Findings reported per seo-standards.md format
