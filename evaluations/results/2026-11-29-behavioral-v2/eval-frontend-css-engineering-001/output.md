# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:03:39Z_

---

## Layer audit

1. **Unlayered rules**: The entire stylesheet lacks `@layer` declarations, violating the requirement to declare layer order once at the top.
2. **`!important` outside utilities**: `.product-card .price { color: #b12704 !important; }` uses `!important` outside the utilities layer.
3. **Specificity budget violations**: 
   - `#shop .product-list .product-card .card-body a.product-link span.price` has specificity 0-4-0, exceeding the 0-2-0 budget for components.
   - Multiple selectors with chained classes exceed the budget.
4. **Raw literals**: Many color and size values are hardcoded (e.g., `#111827`, `16px`, `12px`) instead of using tokens.
5. **Global vendor CSS**: The chat widget styles are mixed in with the main stylesheet without isolation.
6. **Naming inconsistency**: Mix of camelCase (`.cardTitle`) and BEM (`.product-card__title`) naming conventions.

## Refactored stylesheet

```css
@layer reset, tokens, base, layout, components, utilities;

@layer reset {
  body {
    margin: 0;
    font-family: Inter, system-ui, sans-serif;
  }
}

@layer tokens {
  :root {
    /* Colors */
    --color-text-primary: #111827;
    --color-background: #ffffff;
    --color-link: #3b82f6;
    --color-sale: #b12704;
    --color-border: #e5e7eb;
    --color-text-light: #f3f4f6;
    
    /* Sizes */
    --size-xs: 8px;
    --size-sm: 12px;
    --size-md: 14px;
    --size-lg: 16px;
    --size-xl: 24px;
    
    /* Spacing */
    --spacing-sm: 8px;
    --spacing-md: 16px;
    --spacing-lg: 24px;
    
    /* Border radius */
    --radius-md: 12px;
  }
  
  @media (prefers-color-scheme: dark) {
    :root {
      --color-text-primary: #d7c6a8;
      --color-background: #000000;
    }
  }
}

@layer base {
  body {
    color: var(--color-text-primary);
    background: var(--color-background);
  }
  
  a {
    color: var(--color-link);
  }
}

@layer layout {
  /* Comparison table layout */
  .compare-table td {
    padding: var(--spacing-sm);
    border-bottom: 1px solid var(--color-border);
  }
  
  .compare-table td.promo {
    color: var(--color-sale);
    font-size: var(--size-sm);
    font-weight: 700;
  }
  
  .compare-table .best-plan td {
    background: var(--color-text-light);
  }
}

@layer components {
  /* Product card component */
  .product-card {
    display: grid;
    grid-template-columns: 96px 1fr;
    gap: var(--spacing-md);
    padding: var(--spacing-md);
    border: 1px solid var(--color-border);
    container-type: inline-size;
  }
  
  .product-card__thumb {
    width: 96px;
    height: 96px;
    object-fit: cover;
  }
  
  .product-card__title {
    font-size: var(--size-lg);
    font-weight: 600;
    margin: 0 0 var(--size-xs);
  }
  
  .price {
    font-size: var(--size-sm);
    font-weight: 700;
    color: var(--color-sale);
  }
  
  @container (max-width: 768px) {
    .product-card {
      grid-template-columns: 1fr;
    }
    
    .product-card__thumb {
      width: 100%;
      height: 180px;
    }
  }
  
  /* Form components */
  .field-label {
    font-size: var(--size-sm);
    color: var(--color-text-primary);
  }
  
  .field-input {
    padding: var(--spacing-sm);
    border: 1px solid var(--color-border);
    border-radius: var(--radius-md);
  }
  
  /* Card title (legacy camelCase, kept for compatibility) */
  .cardTitle {
    letter-spacing: 0.02em;
  }
}

@layer utilities {
  /* Utility classes for overrides */
  .text-sale {
    color: var(--color-sale) !important;
  }
}
```

## Token table

| Original value/selector | Role-named token |
|------------------------|------------------|
| `--color-gray-800` | `--color-text-primary` |
| `--color-gray-100` | `--color-text-light` |
| `--color-blue-500` | `--color-link` |
| `--color-sale` | `--color-sale` (kept) |
| `--size-14` | `--size-sm` |
| `--size-16` | `--size-lg` |
| `--size-24` | `--size-xl` |
| `#111827` | `var(--color-text-primary)` |
| `#f3f4f6` | `var(--color-text-light)` |
| `#3b82f6` | `var(--color-link)` |
| `#b12704` | `var(--color-sale)` |
| `#e5e7eb` | `var(--color-border)` |
| `#ffffff` | `var(--color-background)` |
| `#d7c6a8` | `var(--color-text-primary)` (dark mode) |
| `16px` | `var(--spacing-md)` |
| `12px` | `var(--spacing-sm)` |
| `8px` | `var(--spacing-xs)` |
| `14px` | `var(--size-sm)` |
| `24px` | `var(--size-xl)` |
| `12px` (border-radius) | `var(--radius-md)` |

## Lint rules

1. **`max-specificity`**: Enforces the specificity budget (0-2-0 for components, 0-1-0 for base). Prevents overly specific selectors that make styles hard to override.

2. **`declaration-no-important`**: Prohibits `!important` declarations except in the utilities layer. Prevents specificity wars and makes styles predictable.

3. **`custom-property-pattern`**: Requires all custom properties to follow the naming convention (e.g., `--color-*`, `--size-*`). Ensures consistent token naming.

4. **`no-duplicate-selectors`**: Detects duplicate selectors across layers. Prevents redundant styles and cascade confusion.

5. **`no-unknown-properties`**: Warns about non-standard CSS properties. Ensures browser compatibility.

6. **`color-hex-length`**: Enforces 3 or 6 digit hex colors. Ensures consistent color notation.

7. **`unit-no-unknown`**: Warns about unknown units. Prevents mistakes in spacing, sizing, etc.

8. **`media-feature-range-notation`**: Enforces standard media query syntax. Ensures consistent responsive design.

9. **`declaration-block-no-duplicate-properties`**: Detects duplicate property declarations within the same rule. Prevents redundant styles.

10. **`property-no-vendor-prefix`**: Warns about vendor prefixes. Ensures modern CSS usage.
