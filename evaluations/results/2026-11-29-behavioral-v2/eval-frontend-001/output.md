# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:03:15Z_

---

## Rewritten HTML
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Summer Sale - ShopFast</title>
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
  
  <main class="content">
    <h1>Summer sale</h1>
    <h2>Up to 40% off running gear</h2>
    <p>Prices drop for one week only. Free shipping on orders over $75.</p>
    
    <section class="products">
      <article class="product">
        <h3>Trail runner</h3>
        <p>$59.00</p>
        <button>Buy</button>
      </article>
      <article class="product">
        <h3>Windbreaker</h3>
        <p>$89.00</p>
        <button>Buy</button>
      </article>
      <article class="product">
        <h3>Hydration pack</h3>
        <p>$45.00</p>
        <button>Buy</button>
      </article>
    </section>
  </main>
  
  <footer class="bottom">
    <p>&copy; 2026 ShopFast &middot; <a href="/terms">Terms</a> &middot; <a href="/privacy">Privacy</a></p>
  </footer>
</body>
</html>
```

## Change list
- Added `<!DOCTYPE html>`, `<html>`, `<head>`, and `<body>` elements to create a complete HTML document structure
- Wrapped the logo and navigation in a `<header>` element to properly define the page header
- Changed the navigation links to use `<nav>` with `aria-label` for accessibility and `<ul>` with `<li>` elements for proper list semantics
- Converted the content area to `<main>` to indicate the primary content of the page
- Changed the subheading from `<h4>` to `<h2>` to maintain proper heading hierarchy (h1 → h2)
- Wrapped the products in a `<section>` element to group related content
- Changed product containers from `<div>` to `<article>` as they represent self-contained content pieces
- Changed product headings from `<h4>` to `<h3>` to maintain proper heading hierarchy within the section
- Wrapped the footer content in a `<footer>` element to properly define the page footer
- Removed inline styles (`style="border:1px solid #ccc"`) as they should be moved to CSS instead of being inline
