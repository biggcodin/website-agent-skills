# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:33:32Z_

---

## Landmark plan
- `.page-header` → `<header>`
- `.top-nav` → `<nav aria-label="Primary">`
- `.content` → `<main id="main-content">`
- `.results` → `<aside aria-label="More pacing guides">`
- `.sidebar` → `<aside aria-label="Related products">`
- `.promo` → Remove (not a landmark, should be part of main content)
- `.footer` → `<footer>`
- Skip link: `<a class="skip-link" href="#main-content">Skip to main content</a>` as first element in body

## Corrected template
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <title>Winter running tips — Example Shop</title>
  <style>
    .result-row::before { content: "•"; margin-right: 8px; }
    .footer-links { display: grid; grid-template-columns: repeat(3, 1fr); gap: 1rem; }
  </style>
</head>
<body>

<a class="skip-link" href="#main-content">Skip to main content</a>
<header>
  <a href="/"><img src="/logo.svg" alt="Example Shop home"></a>
  <nav aria-label="Primary">
    <a href="/shop">Shop</a>
    <a href="/orders">Orders</a>
    <a href="/support">Support</a>
  </nav>
</header>

<main id="main-content">
  <article>
    <h1>10 winter running tips from our coaches</h1>
    <p>Winter does not have to mean treadmill-only months. Our coaching
    staff put together the routine they use from November to March.</p>

    <h2>Layer up, not out</h2>
    <p>Two breathable layers beat one heavy shell. Vent before you sweat.</p>

    <h3>Gloves and headband picks</h3>
    <p>Extremities go first: gloves to 0°C, headband below.</p>

    <h2>See your pace, not the weather</h2>
    <p>Effort-based pacing keeps winter blocks honest.</p>

    <h3>Monthly pace stats</h3>
    <table>
      <caption>Monthly pace statistics for winter running</caption>
      <thead>
        <tr>
          <th scope="col">Month</th>
          <th scope="col">Avg pace</th>
          <th scope="col">Distance</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <th scope="row">October</th>
          <td>5:41</td>
          <td>142 km</td>
        </tr>
        <tr>
          <th scope="row">November</th>
          <td>5:37</td>
          <td>150 km</td>
        </tr>
        <tr>
          <th scope="row">December</th>
          <td>5:44</td>
          <td>131 km</td>
        </tr>
      </tbody>
    </table>

    <p>Full methodology: <a href="/report-2025.pdf" download="Winter running methodology 2025">Download the winter running methodology (PDF)</a>.
    Coach bios: <a href="https://cdn.example.com/coach-bios.html">Read our coaches' biographies</a></p>
  </article>

  <aside aria-label="More pacing guides">
    <h2>More pacing guides</h2>
    <ul>
      <li>Zone 2 base building</li>
      <li>Treadmill interval sessions</li>
      <li>Cold-weather race day checklist</li>
    </ul>
  </aside>
</main>

<aside aria-label="Related products">
  <h2>Related products</h2>
  <p>Thermal base layer, wool socks, LED armband.</p>
</aside>

<footer>
  <a href="#comments">View comments</a>
  <section id="comments" tabindex="-1" aria-labelledby="comments-h">
    <h2 id="comments-h">Comments</h2>
    <p>124 comments, newest first.</p>
  </section>
  
  <div class="footer-links">
    <a href="/about">About</a>
    <a href="/careers">Careers</a>
    <a href="/legal">Legal</a>
  </div>
</footer>

</body>
</html>
```

## Heading outline
H1 | 10 winter running tips from our coaches
H2 | Layer up, not out
H3 | Gloves and headband picks
H2 | See your pace, not the weather
H3 | Monthly pace stats
H2 | More pacing guides
H2 | Related products
H2 | Comments

## Link, table & metadata fixes
- Link 1: "click here" → "Download the winter running methodology (PDF)" with `download` attribute
- Link 2: URL → "Read our coaches' biographies" 
- Table caption: "Monthly pace statistics for winter running"
- Language attribute: Added `lang="en"` to `<html>`
- Page title: Changed from "Home" to "Winter running tips — Example Shop" (front-loaded with page-specific content)
- Comments anchor: Added `tabindex="-1"` to allow focus when jumping to section
- Footer table: Replaced with CSS grid layout, removing table structure for layout purposes
