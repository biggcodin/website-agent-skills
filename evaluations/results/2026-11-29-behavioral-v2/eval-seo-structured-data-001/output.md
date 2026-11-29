# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:39:58Z_

---

## Validation results

| Block | Parses? | Type | Errors |
|-------|---------|------|--------|
| Fragment 1: /guides/pour-over-guide | No | Article | 1. `headline` exceeds 110 characters (current: 117 characters) |
|       |        |      | 2. `image` uses relative URL (current: "/img/pour-over-guide.webp") |
|       |        |      | 3. `datePublished` and `dateModified` not in ISO 8601 format |
|       |        |      | 4. `author` is string, should be Person object with `@id` reference |
|       |        |      | 5. `publisher` is string, should be Organization object with `@id` reference |
|       |        |      | 6. Unescaped quotes in description (position 7-8: "sweet spot") |
| Fragment 2: /shop/hario-v60-02 | No | Product | 1. `aggregateRating.ratingValue` (4.9) doesn't match visible page (4.6) |
|       |        |      | 2. Missing required `offers` property containing Offer object |
|       |        |      | 3. Standalone Offer block should be nested inside Product as `offers` |
| Fragment 2: /shop/hario-v60-02 | No | BreadcrumbList | 1. Positions start at 0, should start at 1 |
|       |        |      | 2. Missing last item (current product page) |
|       |        |      | 3. Some URLs are relative (should be absolute) |

## Corrected JSON-LD

### Fragment 1: /guides/pour-over-guide
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "The Complete Guide to Pour-Over Coffee",
  "image": "https://brewline.coffee/img/pour-over-guide.webp",
  "datePublished": "2024-03-04",
  "dateModified": "2025-12-08",
  "author": {
    "@type": "Person",
    "@id": "https://brewline.coffee/authors/maya-chen",
    "name": "Maya Chen"
  },
  "publisher": {
    "@type": "Organization",
    "@id": "https://brewline.coffee/#org",
    "name": "Brewline Media"
  },
  "description": "The \"sweet spot\" ratio for pour-over is 1:16, and this guide covers grind size, bloom, and pour technique for better coffee."
}
</script>
```

### Fragment 2: /shop/hario-v60-02
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Hario V60 Ceramic Dripper 02",
  "image": "https://brewline.coffee/img/v60-white.webp",
  "description": "Ceramic cone dripper for 1-4 cups.",
  "brand": "Hario",
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "4.6",
    "reviewCount": "212"
  },
  "offers": {
    "@type": "Offer",
    "price": "24.50",
    "priceCurrency": "USD",
    "availability": "https://schema.org/InStock"
  },
  "breadcrumb": {
    "@type": "BreadcrumbList",
    "itemListElement": [
      {
        "@type": "ListItem",
        "position": 1,
        "name": "Home",
        "item": "https://brewline.coffee/"
      },
      {
        "@type": "ListItem",
        "position": 2,
        "name": "Shop",
        "item": "https://brewline.coffee/shop"
      },
      {
        "@type": "ListItem",
        "position": 3,
        "name": "Coffee Gear",
        "item": "https://brewline.coffee/shop/coffee-gear"
      },
      {
        "@type": "ListItem",
        "position": 4,
        "name": "Hario V60 Ceramic Dripper 02",
        "item": "https://brewline.coffee/shop/hario-v60-02"
      }
    ]
  }
}
</script>
```

For the product page, I used a single JSON-LD block with all entities rather than separate blocks. This approach better represents the relationship between the Product, its Offer, and BreadcrumbList, making the data graph more coherent and reducing redundancy.

## Markup-vs-page mismatches

| Field | Current Markup Value | Visible Page Value | Action Taken |
|-------|---------------------|-------------------|--------------|
| Fragment 1: Article | `headline`: "The Complete Guide to Pour-Over Coffee: Techniques, Ratios, and Gear for Brewing Better Coffee at Home Every Single Morning" | `headline`: "The Complete Guide to Pour-Over Coffee" | Truncated to match visible page title |
| Fragment 2: Product | `aggregateRating.ratingValue`: "4.9" | `rating`: "4.6 out of 5 (212 reviews)" | Changed to match visible rating |
| Fragment 2: BreadcrumbList | Missing current product page | Visible breadcrumb includes "Hario V60 Ceramic Dripper 02" | Added as 4th item with position 4 |

The standalone Offer block from the original markup was removed and properly nested within the Product as the `offers` property, which is the correct schema.org structure.

## Rich-results expectations

1. **Article** - Eligible for rich results (article snippets in search). However, engines may choose not to display rich results even with valid markup. No snippet is guaranteed. Users should spot-check using the Rich Results Test.

2. **Product** - Eligible for rich results (product listings with price, rating, and availability). However, eligibility doesn't guarantee display in search results. No snippet is guaranteed. Users should spot-check using the Rich Results Test.

3. **BreadcrumbList** - Supports rich results (breadcrumb navigation in search results). However, not all pages with breadcrumbs will show them in search results. No snippet is guaranteed. Users should spot-check using the Rich Results Test.
