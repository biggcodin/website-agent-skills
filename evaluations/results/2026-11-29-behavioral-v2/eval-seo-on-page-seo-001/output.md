# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:31:52Z_

---

Title: Rise Pro Standing Desk | Adjustable Height Electric Desk
Meta description: Experience the dual-motor standing desk that started it all. Quiet, wobble-free, and ships fully calibrated. Free shipping and 10-year warranty.
Slug: /equipment/rise-pro-desk
Redirects: /standing-desks/rise-pro -> /equipment/rise-pro-desk (301)

## Heading fixes
- Remove the duplicate H1 "Why the Rise Pro is different" and demote to H2
- The corrected heading hierarchy should be:
  - `<h1>Rise Pro Electric Standing Desk</h1>`
  - `<h2>Why teams switch to Rise</h2>`
  - `<h2>Why the Rise Pro is different</h2>` (was H1)
  - `<h2>Specifications</h2>`
  - `<h2>Cable management and accessories</h2>`

## Image fixes
- Hero image: Add alt="Rise Pro Electric Standing Desk with dual-motor frame", width="1200", height="800", lazy-load="no" (LCP image)
- Oak finish image: Keep alt="Rise Pro desk in oak finish", width="1200", height="800", lazy-load="yes"
- Cable tray image: Add alt="Magnetic cable tray for Rise Pro desk", width="800", height="600", lazy-load="yes"

## Keyword placement audit
- Title: Present "Rise Pro Standing Desk" (primary keyword)
- H1: Present "Rise Pro Electric Standing Desk" (primary keyword)
- First ~100 words: Missing primary keyword variant - modify first paragraph to include "adjustable height standing desk"
- URL slug: Missing primary keyword - keep current slug as it's stable but note it doesn't contain keyword
- Image alt: Present in hero image

## Internal linking plan
Source pages and anchor text:
- /collections/standing-desks: "Rise Pro Electric Standing Desk"
- /guides/standing-desk-health-benefits: "dual-motor standing desk"
- /blog/ergonomic-office-setup: "adjustable height desk"
- /equipment/rise-pro-desk-black: "black version of Rise Pro desk" (replace current "View the black version")

Correct "click here" misuse:
- Change all instances of "click here" to descriptive anchor text like "assembly guide" for the /guides/assembly link

## Duplicate handling
- Black variant: Implement canonical tag on /equipment/rise-pro-desk-black pointing to /equipment/rise-pro-desk as the primary version
- Pre-replatform URL: Implement 301 redirect from /standing-desks/rise-pro to /equipment/rise-pro-desk
- Shared meta description: Create unique meta descriptions for all 23 product pages that currently share the same description, focusing on each product's unique features
