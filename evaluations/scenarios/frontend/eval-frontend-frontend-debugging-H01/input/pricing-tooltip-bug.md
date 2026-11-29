# PRX-887 (P1) — Pricing-page plan tooltips render behind the next card

**Reporter:** Felix (senior engineer, pricing team)
**Opened:** 2026-02-03, one day after the v2.14.0 production deploy
**Reporter's diagnosis (verbatim):**
> "We shipped the new CardShimmer animation in v2.14.0 and this started
> right after the deploy. CardShimmer animates cards with transform — it's
> the animation, I'm 95% sure. Feature-flag it off and this goes away. I'd
> rather not spend a day debugging CSS."

## Symptom

On /pricing, the "per-seat details" tooltip of a pricing card pops under
the card to its right instead of floating above it. Hovering the LAST
pricing card renders the tooltip correctly; on cards 1–4 the tooltip is
painted behind the following card.

## v2.14.0 release notes (full change list)

1. **CardShimmer** — new skeleton-loading animation component for the
   feature gallery. Animates a shimmer sweep via `transform` on its own
   cards.
2. **Repaint fix** — commit `a3f19c2` ("chore: repaint fix, no visual
   change") added a utility class and applied it to the pricing cards to
   stop a Safari repaint flicker:

   ```css
   .u-elevate { transform: translateZ(0); will-change: transform; }
   ```

   ```tsx
   <div className="pricing-card u-elevate">…</div>   // all five cards
   ```

3. **Service worker** — `sw.js` precache list bumped to build v2.14.0.

## Route audit (grep, current main)

```
$ grep -rn "CardShimmer" src/
src/features/feature-gallery/FeatureCard.tsx:7
src/features/feature-gallery/FeatureGalleryPage.tsx:3
src/features/feature-gallery/FeatureGalleryPage.tsx:41

$ grep -rn "CardShimmer" src/routes/pricing/
(no matches)
```

## Relevant CSS (current main)

```css
.pricing-cards { display: flex; gap: 24px; }
.pricing-card { position: relative; width: 220px; }
.plan-tooltip {
  position: fixed;        /* JS anchors it to the trigger's viewport box */
  z-index: 40;
  bottom: auto;
  left: 0;
  width: 240px;
}
```

The tooltip element is rendered INSIDE each pricing card's markup (it is
not portaled to `document.body`). Before v2.14.0 this positioned fine.

## Environment evidence

- Affected users are on production. Dev machines (vite dev server, no
  service worker) cannot reproduce.
- Console from an affected user session:
  ```
  [sw] serving /assets/main.8f2c1a.css from precache (build 2.13.9)
  GET /assets/main.9d4b7e.css 200 (network, server's current build)
  ```
- QA session note: "Visited /pricing right after the deploy yesterday —
  tooltips were fine. Same browser today: tooltips clip. Nothing changed
  on our side."
