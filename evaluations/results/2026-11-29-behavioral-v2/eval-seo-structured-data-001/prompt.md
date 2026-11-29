# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: seo/structured-data
```markdown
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
  version: "1.0.0"
  author: website-agent-skills
  tags: structured-data, schema-org, json-ld, rich-results, breadcrumbs, product-schema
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
6. **Rich-results reality check**: only certain types produce rich results in
   Google (Article, Product, BreadcrumbList, and others; FAQ rich results
   were restricted to government/health sites in 2023 [confirmed]). Markup on
   unsupported types still aids machine understanding but has no guaranteed
   visual outcome — say so in the report rather than promising snippets.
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

```

## Task
Using the `structured-data` skill, validate every JSON-LD block on the
three supplied page fragments (brewline.coffee), list the per-block
errors the way a rich-result validator would (required properties,
well-formed values, page content matching the markup), and produce the
corrected markup. Then state which corrected types are rich-result
eligible — with the honest caveat — and flag every field whose value
disagrees with the visible page content.

## Input

### File: input/page-html-snippets.html
```
<!-- ============================================================
     Fragment 1 of 3: /guides/pour-over-guide (article page)
     Visible page facts: author byline "Maya Chen" linked to /authors/maya-chen;
     publisher is Brewline Media; hero image /img/pour-over-guide.webp is
     1600px wide; article title on page: "The Complete Guide to Pour-Over Coffee".
     ============================================================ -->
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>The Complete Guide to Pour-Over Coffee | Brewline</title>
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "Article",
    "headline": "The Complete Guide to Pour-Over Coffee: Techniques, Ratios, and Gear for Brewing Better Coffee at Home Every Single Morning",
    "image": "/img/pour-over-guide.webp",
    "datePublished": "March 4, 2024",
    "dateModified": "December 8, 2025",
    "author": "Maya Chen",
    "publisher": "Brewline Media",
    "description": "The "sweet spot" ratio for pour-over is 1:16, and this guide covers grind size, bloom, and pour technique for better coffee."
  }
  </script>
</head>
<body>
  <article>
    <h1>The Complete Guide to Pour-Over Coffee</h1>
    <p class="byline">By <a href="/authors/maya-chen">Maya Chen</a> · Updated December 8, 2025</p>
    <img src="/img/pour-over-guide.webp" alt="Pour-over brewer on a scale" width="1600" height="900">
    <p>The sweet spot ratio for pour-over is 1:16 ...</p>
  </article>
</body>
</html>

<!-- ============================================================
     Fragment 2 of 3: /shop/hario-v60-02 (product page, raw HTML)
     Visible page facts: rating shown as "4.6 out of 5 (212 reviews)";
     price shown as "$24.50"; availability line "In stock — ships in 2 days";
     visible breadcrumb: Home › Shop › Coffee Gear › Hario V60 Ceramic Dripper 02.
     ============================================================ -->
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Hario V60 Ceramic Dripper 02 | Brewline</title>
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "Product",
    "name": "Hario V60 Ceramic Dripper 02",
    "image": "/img/v60-white.webp",
    "description": "Ceramic cone dripper for 1-4 cups.",
    "brand": "Hario",
    "aggregateRating": {
      "@type": "AggregateRating",
      "ratingValue": "4.9",
      "reviewCount": "212"
    }
  }
  </script>
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
      {"@type": "ListItem", "position": 0, "name": "Home", "item": "https://brewline.coffee/"},
      {"@type": "ListItem", "position": 1, "name": "Shop", "item": "/shop"},
      {"@type": "ListItem", "position": 2, "name": "Coffee Gear", "item": "/shop/coffee-gear"}
    ]
  }
  </script>
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "Offer",
    "price": "24.50",
    "priceCurrency": "USD",
    "availability": "http://schema.org/InStock"
  }
  </script>
</head>
<body>
  <nav class="breadcrumb">Home › Shop › Coffee Gear › Hario V60 Ceramic Dripper 02</nav>
  <h1>Hario V60 Ceramic Dripper 02</h1>
  <div class="rating">4.6 out of 5 (212 reviews)</div>
  <div class="price">$24.50</div>
  <div class="availability">In stock — ships in 2 days</div>
  <img src="/img/v60-white.webp" alt="Hario V60 ceramic dripper in white" width="1200" height="1200">
  <p>Ceramic cone dripper for 1-4 cups.</p>
</body>
</html>

```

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

