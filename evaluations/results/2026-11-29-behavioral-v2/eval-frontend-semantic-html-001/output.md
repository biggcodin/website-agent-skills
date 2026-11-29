# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:11:13Z_

---

## Violations

1. **Landmark missing**: The page lacks proper semantic landmarks (header, nav, main, footer). The current structure uses generic divs instead of semantic HTML5 elements.

2. **Heading hierarchy violation**: The page uses `<h4>` for section headings after an `<h1>`, which skips heading levels (h1 → h4). This breaks the document outline.

3. **Fake button**: The menu toggle uses `<div class="menu-toggle" onclick="toggleMenu()">Menu</div>` instead of a proper button element.

4. **Fake button**: The CTA uses `<div role="button" tabindex="0" class="cta">Start free trial</div>` instead of a proper button element.

5. **Fake link**: The "Show plan details" uses `<a href="#" onclick="showPlanDetails()">` which doesn't actually navigate to a URL.

6. **Missing form labels**: Email and phone inputs use placeholders instead of proper `<label>` elements.

7. **Table lacks proper headers**: The plans table doesn't use `<th>` elements with proper scope attributes.

8. **Improper list usage**: The "Plan benefits" section uses `<ul>` for a layout grid rather than actual list content.

## Corrected markup

```html
<!doctype html>
<!-- src/pages/landing.html — template served for / -->
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Acme — Inventory tools for small warehouses</title>
  <link rel="stylesheet" href="/assets/main.css">
</head>
<body>
  <header>
    <img src="/assets/logo.png" height="40" alt="Acme logo">
    <nav aria-label="Main menu">
      <a href="/product">Product</a>
      <a href="/pricing">Pricing</a>
      <a href="/docs">Docs</a>
      <button aria-label="Toggle menu" onclick="toggleMenu()">Menu</button>
    </nav>
    <button aria-label="Close banner" onclick="closeBanner()">✕</button>
  </header>

  <main>
    <h1>Run your warehouse without the spreadsheet chaos</h1>
    <p>Acme tracks every pallet, bin and pick list in one place.</p>

    <h2>Plan benefits</h2>
    <div class="layout-grid">
      <div class="tile">
        <img src="/assets/tile-scan.png" alt="Scan feature">
        <p>Scan</p>
      </div>
      <div class="tile">
        <img src="/assets/tile-sync.png" alt="Sync feature">
        <p>Sync</p>
      </div>
      <div class="tile">
        <img src="/assets/tile-report.png" alt="Report feature">
        <p>Report</p>
      </div>
    </div>

    <h2>What customers say</h2>
    <p><strong>“We cut picking errors by 40% in the first month.”</strong></p>

    <table class="plans">
      <thead>
        <tr>
          <th scope="col"></th>
          <th scope="col">Starter</th>
          <th scope="col">Growth</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <th scope="row">Price</th>
          <td>$19/mo</td>
          <td>$49/mo</td>
        </tr>
        <tr>
          <th scope="row">Seats</th>
          <td>3</td>
          <td>15</td>
        </tr>
      </tbody>
    </table>

    <div class="signup">
      <div>
        <label for="email">Email address</label>
        <input type="email" id="email" placeholder="Email address">
      </div>
      <div>
        <label for="phone">Phone number</label>
        <input type="tel" id="phone" placeholder="Phone number">
      </div>
      <button type="submit" class="cta">Start free trial</button>
      <a href="/pricing" onclick="showPlanDetails()">Show plan details</a>
    </div>
  </main>

  <footer>
    <p>© 2026 Acme Inc.</p>
  </footer>
  <script src="/assets/landing.js"></script>
</body>
</html>
```

## Remaining risks

1. **Runtime verification needed**: The corrected markup needs to be verified with axe-core to ensure no accessibility violations remain.

2. **Keyboard navigation pass**: Need to verify that all interactive elements are reachable with Tab, and that Enter/Space activate buttons properly.

3. **Focus management**: The menu toggle and banner close buttons need proper focus management when they toggle UI elements.

4. **Dynamic content**: If the menu toggle or banner close reveals dynamic content, that content needs to be properly announced to screen readers.

5. **Form submission**: The signup form needs to be tested with keyboard navigation and form submission to ensure it works without JavaScript.

6. **Image alternatives**: While alt text has been added, these should be verified by someone familiar with the content to ensure they accurately describe the images.
