# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T18:16:41Z_

---

## Rewritten HTML
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ShopFast - Summer Sale</title>
</head>
<body>
  <header class="top">
    <div class="logo">ShopFast</div>
    <nav aria-label="Main navigation">
      <ul class="links">
        <li><a href="/">Home</a></li>
        <li><a href="/deals">Deals</a></li>
        <li><a href="/contact">Contact</a></li>
      </ul>
    </nav>
  </header>
  
  <main>
    <section>
      <h1>Summer sale</h1>
      <h2>Up to 40% off running gear</h2>
      <p>Prices drop for one week only. Free shipping on orders over $75.</p>
    </section>
    
    <section aria-labelledby="products-heading">
      <h2 id="products-heading">Products</h2>
      <div class="products">
        <article class="product">
          <h3>Trail runner</h3>
          <p>$59.00</p>
          <button>Add to cart</button>
        </article>
        <article class="product">
          <h3>Windbreaker</h3>
          <p>$89.00</p>
          <button>Add to cart</button>
        </article>
        <article class="product">
          <h3>Hydration pack</h3>
          <p>$45.00</p>
          <button>Add to cart</button>
        </article>
      </div>
    </section>
  </main>
  
  <footer class="bottom">
    <p>&copy; 2026 ShopFast</p>
    <nav aria-label="Footer links">
      <ul>
        <li><a href="/terms">Terms</a></li>
        <li><a href="/privacy">Privacy</a></li>
      </ul>
    </nav>
  </footer>
</body>
</html>
```

## Change list
- Added proper HTML5 document structure with `<!DOCTYPE>`, `<html>`, `<head>`, and `<body>` tags
- Wrapped the top section in a `<header>` element to establish a landmark region
- Converted the logo container to a `<div>` (no semantic alternative needed for a logo)
- Wrapped navigation links in a `<nav>` element with `aria-label` for accessibility
- Converted the link container to an unordered list `<ul>` with list items `<li>` for proper list semantics
- Wrapped the main content area in a `<main>` element to establish the primary content landmark
- Created a section for the sale announcement with proper heading hierarchy (h1, then h2)
- Changed the h4 to h2 to maintain proper heading hierarchy (never skip down from h1 to h4)
- Created a separate section for products with an h2 heading and associated `aria-labelledby`
- Converted product containers to `<article>` elements as they represent self-contained content
- Changed product headings from h4 to h3 to maintain proper heading hierarchy
- Changed "Buy" buttons to "Add to cart" for clearer purpose
- Wrapped the footer content in a `<footer>` element to establish a landmark region
- Added a separate `<nav>` for footer links with `aria-label` for accessibility
- Structured footer links as an unordered list with list items
- Added a `<p>` tag around the copyright text for proper text grouping
