# Schema Types Guide

Deep supporting material for the `structured-data` skill: the 15 most-used
schema.org types with required vs recommended properties. "Required" means
the markup is broken or ineligible for rich results without it; "Recommended"
means validators flag warnings and quality drops. Requirements derive from
schema.org definitions and engine rich-result documentation — re-verify
against current docs when eligibility matters.

Conventions used below: all `url`/`image`/`logo` values absolute; dates in
ISO 8601 (`2025-03-14` or full timestamp); every `@id` stable and unique.

## 1. Organization

| Required | Recommended |
|---|---|
| `name`, `url` | `logo`, `sameAs` (Wikidata, official socials), `contactPoint`, `description`, `foundingDate`, `address` |

Notes: place on homepage; connect other nodes via `@id` reference (e.g.,
`"publisher": {"@id": "https://example.com/#org"}`).

## 2. Person (author)

| Required | Recommended |
|---|---|
| `name` | `url` (author bio page), `sameAs`, `jobTitle`, `worksFor`, `image`, `description` |

Notes: use as `Article.author`; the bio page should visibly back the claims
(credentials, role) — markup cannot fabricate authority.

## 3. WebSite

| Required | Recommended |
|---|---|
| `name`, `url` | `potentialAction` (`SearchAction` with `query-input`), `description`, `publisher` |

Notes: `SearchAction` only when a real on-site search exists.

## 4. WebPage

| Required | Recommended |
|---|---|
| `name`, `url` | `description`, `isPartOf` (`@id` of WebSite), `breadcrumb` (`@id` of BreadcrumbList), `dateModified`, `speakable` (experimental — see `aeo-structured-data`) |

## 5. BreadcrumbList

| Required | Recommended |
|---|---|
| `itemListElement[]` each with `position` (starts at 1), `name`, `item` (absolute URL, last item = current page) | Mirror the visible breadcrumb exactly |

## 6. Article (incl. BlogPosting/NewsArticle subtypes)

| Required | Recommended |
|---|---|
| `headline`, `author` (Person/Organization), `datePublished` | `image` (≥ 1200 px wide; multiple aspect ratios), `dateModified`, `publisher` (`@id` ref with logo), `description`, `mainEntityOfPage`, `articleBody` |

Notes: `headline` ideally ≤ 110 characters; `dateModified` updated on real
edits only.

## 7. Product

| Required | Recommended |
|---|---|
| `name`, `image`, `description`, `offers` (see Offer) | `sku`, `brand`, `gtin`, `mpn`, `aggregateRating` (only if page-visible), `review[]` |

## 8. Offer (nested in Product/LocalBusiness)

| Required | Recommended |
|---|---|
| `price` or `lowPrice`/`highPrice` (AggregateOffer), `priceCurrency` | `availability` (schema.org `ItemAvailability`, e.g. `https://schema.org/InStock`), `url`, `itemCondition`, `priceValidUntil`, `shippingDetails` |

## 9. FAQPage

| Required | Recommended |
|---|---|
| `mainEntity[]`: each `Question` with `name` and `acceptedAnswer` (`Answer.text`) | Both questions and answers visible on the page [confirmed policy]; `suggestedAnswer` when alternates exist |

Notes: Google restricted FAQ rich-result display to authoritative
government/health sites (2023) [confirmed] — markup still aids machine
comprehension.

## 10. HowTo

| Required | Recommended |
|---|---|
| `name`, `step[]` (each `HowToStep` with `text`; ordered steps use `HowToSection`) | `image`, `totalTime` (ISO 8601 duration), `tool`, `supply`, `estimatedCost` |

Notes: Google retired HowTo rich results (2023) [confirmed]; keep markup for
machine readability and other consumers.

## 11. QAPage

| Required | Recommended |
|---|---|
| `mainEntity` (one `Question`) with `text`, `answerCount`, and `acceptedAnswer` or `suggestedAnswer` | `upvoteCount`, `author`, `dateCreated` on question and answers |

Notes: for forum/Q&A-format pages (one question, multiple answers) — not for
editorial FAQ pages (use FAQPage).

## 12. LocalBusiness

| Required | Recommended |
|---|---|
| `name`, `address` (PostalAddress: streetAddress, addressLocality, addressRegion, postalCode, addressCountry), `telephone` | `geo` (latitude/longitude), `openingHoursSpecification`, `priceRange`, `image`, `url`, `sameAs` |

Notes: match visible NAP (name/address/phone) exactly — see
`geo-monitoring` for the consistency check.

## 13. Event

| Required | Recommended |
|---|---|
| `name`, `startDate` (ISO 8601), `location` (Place or VirtualLocation with `url`), `eventStatus` | `endDate`, `eventAttendanceMode`, `image`, `description`, `offers` (with `price`, `priceCurrency`, `availability`), `performer`, `organizer` |

## 14. VideoObject

| Required | Recommended |
|---|---|
| `name`, `description`, `thumbnailUrl`, `uploadDate` | `contentUrl`, `embedUrl`, `duration` (ISO 8601), `publisher`, `transcript` |

## 15. Recipe

| Required | Recommended |
|---|---|
| `name`, `image`, `recipeIngredient[]`, `recipeInstructions[]` | `author`, `datePublished`, `prepTime`/`cookTime`/`totalTime`, `recipeYield`, `nutrition`, `keywords`, `aggregateRating` |

## Nesting rules recap

- `Offer`/`AggregateRating` never standalone — nest in `Product` or
  `LocalBusiness`.
- `Question`/`Answer` appear inside `FAQPage.mainEntity` or `QAPage.mainEntity`.
- `HowToStep` inside `HowTo.step` (grouped via `HowToSection.itemListElement`).
- Cross-link independent nodes with `@id` instead of duplicating them.
- One `@context` per document; a single `@graph` may hold everything.

## Validation reminders

- JSON must parse: `{"@context":"https://schema.org"}` wrapper present.
- Required-property gaps are errors; recommended-only gaps are warnings.
- Markup must equal visible page content — no hidden questions, phantom
  ratings, or invented dates.
