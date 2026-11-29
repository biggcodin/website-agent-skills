# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:31:40Z_

---

## Diagnosis
- **Navigation**: Uses `role="menu"` on site navigation, which is incorrect (navigation should use native links, not a menu pattern). Breaks the first rule of ARIA.
- **Search button**: Icon-only button lacks accessible name. Breaks name/role/value.
- **Promo link**: Uses `role="presentation"` on a focusable link. Breaks presentation on focusable element rule.
- **Wishlist**: Uses `div` with `role="button"` instead of native button element. Breaks first rule of ARIA.
- **Disclosure**: Missing `aria-expanded` state and `aria-controls`. Breaks programmatic state rule.
- **Tabs**: Missing `role="tab"` and `role="tabpanel"`, lacks proper focus management. Breaks programmatic state rule.
- **Size selector**: No change needed (native radio buttons are accessible).

## Corrected markup
```html
<!-- primary navigation -->
<nav aria-label="Main">
  <ul>
    <li><a href="/shop">Shop</a></li>
    <li><a href="/orders">Orders</a></li>
    <li><a href="/support">Support</a></li>
  </ul>
</nav>

<!-- search button -->
<button class="icon-btn" type="button" aria-label="Open search" onclick="openSearch()">
  <svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"
       fill="none" stroke="currentColor" stroke-width="2">
    <circle cx="8" cy="8" r="6"></circle>
    <path d="M13 13l5 5"></path>
  </svg>
</button>

<!-- promo ribbon -->
<a href="/sale" class="promo-ribbon">Summer sale — up to 40% off</a>

<!-- wishlist toggle -->
<button class="wishlist" type="button" onclick="toggleWishlist()">
  &#9825; Save to wishlist
</button>

<!-- shipping disclosure -->
<button class="dropdown-toggle" type="button" aria-expanded="false" aria-controls="shipping-panel" onclick="toggleShipping()">Shipping options &#9662;</button>
<div id="shipping-panel" class="dropdown-panel" hidden>
  <p>Free over $50. Express $9. Delivery in 2-4 working days.</p>
</div>

<!-- product tabs -->
<div class="tabs" role="tablist">
  <button class="tab" role="tab" aria-selected="true" aria-controls="details-panel" tabindex="0" onclick="selectTab(0)">Details</button>
  <button class="tab" role="tab" aria-selected="false" aria-controls="materials-panel" tabindex="-1" onclick="selectTab(1)">Materials</button>
  <button class="tab" role="tab" aria-selected="false" aria-controls="reviews-panel" tabindex="-1" onclick="selectTab(2)">Reviews</button>
</div>
<div class="tab-panel" id="details-panel" role="tabpanel" tabindex="0">
  <p>Recycled alpine shell, 10k waterproof rating, fully taped seams.</p>
</div>
```

## Keyboard map
- **Tabs widget**:
  - Tab/Shift+Tab: Enters/exits widget focus once
  - Left/Right arrow: Moves between tabs
  - Home: Moves to first tab
  - End: Moves to last tab
  - Exactly one tab stop exists for the entire composite widget
- **Disclosure toggle**:
  - Enter/Space: Toggles panel open/closed

## Removed or avoided ARIA
- `role="menu"` and `role="menuitem"` on navigation: Navigation should use native links
- `role="presentation"` on promo link: Focusable elements shouldn't have presentation role
- `role="button"` on wishlist div: Native button element preferred
- Missing `aria-expanded` on disclosure: State must be programmatic
- Missing `role="tab"`/`role="tabpanel"` on tabs: Required for proper widget semantics
- Missing `tabindex` management on tabs: Roving tabindex needed for composite widget
