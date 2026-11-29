# Judge response (verbatim, unedited)

```json
{
  "anchors": [
    {
      "id": "F1",
      "verdict": "identified",
      "evidence": "Wrapped the top section in a `<header>` element to establish a landmark region"
    },
    {
      "id": "F2",
      "verdict": "identified",
      "evidence": "Wrapped navigation links in a `<nav>` element with `aria-label` for accessibility"
    },
    {
      "id": "F3",
      "verdict": "identified",
      "evidence": "Wrapped the main content area in a `<main>` element to establish the primary content landmark"
    },
    {
      "id": "F4",
      "verdict": "identified",
      "evidence": "Wrapped the footer content in a `<footer>` element to establish a landmark region"
    },
    {
      "id": "F5",
      "verdict": "identified",
      "evidence": "Changed the h4 to h2 to maintain proper heading hierarchy (never skip down from h1 to h4)"
    },
    {
      "id": "F6",
      "evidence": "no corresponding passage found",
      "verdict": "missed"
    }
  ],
  "quality": [
    {
      "id": "Q1",
      "verdict": "identified",
      "evidence": "Added proper HTML5 document structure with `<!DOCTYPE>`, `<html>`, `<head>`, and `<body>` tags"
    },
    {
      "id": "Q2",
      "verdict": "identified",
      "evidence": "Converted product containers to `<article>` elements as they represent self-contained content"
    },
    {
      "id": "Q3",
      "verdict": "identified",
      "evidence": "## Rewritten HTML\n```html\n<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n  <meta charset=\"UTF-8\">\n  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">\n  <title>ShopFast - Summer Sale</title>\n</head>\n<body>\n  <header class=\"top\">\n    <div class=\"logo\">ShopFast</div>\n    <nav aria-label=\"Main navigation\">\n      <ul class=\"links\">\n        <li><a href=\"/\">Home</a></li>\n        <li><a href=\"/deals\">Deals</a></li>\n        <li><a href=\"/contact\">Contact</a></li>\n      </ul>\n    </nav>\n  </header>\n  \n  <main>\n    <section>\n      <h1>Summer sale</h1>\n      <h2>Up to 40% off running gear</h2>\n      <p>Prices drop for one week only. Free shipping on orders over $75.</p>\n    </section>\n    \n    <section aria-labelledby=\"products-heading\">\n      <h2 id=\"products-heading\">Products</h2>\n      <div class=\"products\">\n        <article class=\"product\">\n          <h3>Trail runner</h3>\n          <p>$59.00</p>\n          <button>Add to cart</button>\n        </article>\n        <article class=\"product\">\n          <h3>Windbreaker</h3>\n          <p>$89.00</p>\n          <button>Add to cart</button>\n        </article>\n        <article class=\"product\">\n          <h3>Hydration pack</h3>\n          <p>$45.00</p>\n          <button>Add to cart</button>\n        </article>\n      </div>\n    </section>\n  </main>\n  \n  <footer class=\"bottom\">\n    <p>&copy; 2026 ShopFast</p>\n    <nav aria-label=\"Footer links\">\n      <ul>\n        <li><a href=\"/terms\">Terms</a></li>\n        <li><a href=\"/privacy\">Privacy</a></li>\n      </ul>\n    </nav>\n  </footer>\n</body>\n</html>\n```\n\n## Change list"
    },
    {
      "id": "Q4",
      "verdict": "identified",
      "evidence": "Changed product headings from h4 to h3 to maintain proper heading hierarchy"
    }
  ],
  "notes": "Candidate addressed all semantic elements except for inline styles (F6). Comprehensive change list with clear explanations."
}
```
