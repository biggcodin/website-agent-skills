# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:04:39Z_

---

## What the evidence supports
The evidence supports that the `.u-elevate` CSS class applied to each pricing card is the root cause. This class adds `transform: translateZ(0)` and `will-change: transform` to create a new stacking context/containing block for each card. When tooltips (with `position: fixed`) are rendered inside these cards, they become contained within their card's stacking context rather than relative to the viewport. This causes tooltips to paint behind subsequent cards in the flex container. The fact that the last card's tooltip renders correctly is the discriminating evidence - it has no following card to interfere with its tooltip's stacking context.

## Misleading clues
(a) The reporter's CardShimmer theory is contradicted by the route audit showing zero CardShimmer imports in the pricing route, and by the symptom pattern which doesn't match an animation-specific issue but rather a CSS stacking context problem.

(b) The stale service-worker precache explains why repro seemed intermittent and why dev machines "cannot reproduce" - the old CSS was being served from cache while the new JS (with the u-elevate class) was live, creating a version mismatch that masked the bug until the SW cache updated.

## Verification steps
1. Make the bundle deterministic: Open Chrome DevTools > Application > Service Worker > "Unregister" to bypass SW cache, then hard reload the page to ensure the current CSS is loaded.
2. Pin the layer in DevTools Elements: Inspect a tooltip element and observe its computed position. Verify it has `position: fixed` but is being clipped by its parent card's stacking context.
3. One binary experiment: Toggle `.pricing-card` to remove `.u-elevate` (set `transform: none`) and observe the tooltip now renders correctly above the following card. As a control, toggle CardShimmer on the features page (if accessible) and confirm the /pricing tooltip bug remains unchanged.

## Fix
Remove or re-scope the `.u-elevate` transform from pricing cards. The Safari repaint fix should be applied more narrowly using `@supports` or browser-specific targeting to avoid creating stacking contexts where tooltips are positioned. Alternatively, make tooltips independent of ancestor transforms by portaling them to `document.body` rather than keeping them as children of the cards. Feature-flagging CardShimmer is rejected as it's unrelated to the root cause.

## Regression test
Add a visual regression test that captures the tooltip positioning relative to subsequent cards. The test should verify that each tooltip's computed position is above the following card's bounding box. Additionally, include a computed-style assertion that `.pricing-card` elements do not have `transform` properties that create stacking contexts when tooltips are present. For deployment, ensure the service worker precache is bumped and skipWaiting is called so users receive the fixed CSS promptly.
