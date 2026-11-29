# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T21:42:36Z_

---

## Layer audit

1. **Unlayered rules**: All rules in the stylesheet are unlayered, which violates the cascade layer model. The entire stylesheet needs to be organized into the defined layers.

2. **`!important` outside utilities**: `!important` is used in `.product-card .price { color: #b12704 !important; }`, which violates the specificity budget rule that only allows `!important` in the utilities layer.

3. **Specificity budget violations**: 
   - `#shop .product-list .product-card .card-body a.product-link span.price` has a specificity of 0-5-0, far exceeding the 0-2-0 budget for components.
   - Multiple selectors with IDs violate the specificity budget.

4. **Raw literals**: 
   - `color: #111827` instead of using tokens
   - `background: #ffffff` instead of using tokens
   - `color: #3b82f6` instead of using tokens
   - Multiple other hardcoded values instead of tokens

5. **Global vendor CSS**: The chat widget CSS is included directly in the global stylesheet without isolation, violating the vendor isolation rule.

6. **Naming inconsistency**: Mix of camelCase (`cardTitle`) and BEM (`product-card__title`) naming conventions.

## Refactored stylesheet

```css
@layer reset, tokens, base, layout, components, utilities;

@layer tokens {
  :root {
    /* Text colors */
    --color-text-primary: #111827;
    --color-text-link: #3b82f6;
    --color-text-sale: #b12704;
    --color-text-secondary: #d7c6a8;
    
    /* Background colors */
    --color-bg-primary: #ffffff;
    --color-bg-secondary: #f3f4f6;
    --color-border: #e5e7eb;
    
    /* Spacing */
    --space-xs: 8px;
    --space-sm: 12px;
    --space-md: 16px;
    --space-lg: 24px;
    
    /* Typography */
    --text-sm: 14px;
    --text-base: 16px;
    --text-lg: 24px;
    --font-weight-medium: 600;
    --font-weight-bold: 700;
    
    /* Border radius */
    --radius-md: 12px;
  }
  
  @media (prefers-color-scheme: dark) {
    :root {
      --color-text-primary: #f3f4f6;
      --color-text-secondary: #d7c6a8;
    }
  }
}

@layer reset {
  body {
    margin: 0;
    font-family: Inter, system-ui, sans-serif;
  }
}

@layer base {
  body {
    color: var(--color-text-primary);
    background: var(--color-bg-primary);
  }
  
  a {
    color: var(--color-text-link);
  }
}

@layer components {
  .product-card {
    display: grid;
    grid-template-columns: 96px 1fr;
    gap: var(--space-md);
    padding: var(--space-md);
    border: 1px solid var(--color-border);
  }
  
  .product-card__thumb {
    width: 96px;
    height: 96px;
    object-fit: cover;
  }
  
  .product-card__title {
    font-size: var(--text-base);
    font-weight: var(--font-weight-medium);
    margin: 0 0 var(--space-xs);
  }
  
  .price {
    color: var(--color-text-sale);
    font-size: var(--text-sm);
    font-weight: var(--font-weight-bold);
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
  
  .compare-table td.promo {
    color: var(--color-text-sale);
    font-size: var(--text-sm);
  }
  
  .compare-table .best-plan td {
    background: var(--color-bg-secondary);
  }
  
  .compare-table td {
    padding: var(--space-sm);
    border-bottom: 1px solid var(--color-border);
  }
  
  .card-title {
    letter-spacing: 0.02em;
  }
  
  .field-label {
    font-size: var(--text-sm);
    color: var(--color-text-primary);
  }
  
  .field-input {
    padding: var(--space-xs);
    border: 1px solid var(--color-border);
    border-radius: var(--radius-md);
  }
}

@layer utilities {
  /* Isolated vendor styles */
  .chat-widget {
    position: fixed;
    bottom: 0;
    right: 0;
    width: 320px;
    z-index: 9999;
    font-family: Arial, sans-serif;
    all: revert;
  }
  
  .chat-widget button {
    background: var(--color-text-primary);
    color: var(--color-bg-primary);
    padding: var(--space-xs) var(--space-md);
  }
}
```

## Token table

| Original Value | Role-Named Token |
|----------------|------------------|
| `--color-gray-800` | `--color-text-primary` |
| `--color-gray-100` | `--color-bg-secondary` |
| `--color-blue-500` | `--color-text-link` |
| `--color-sale` | `--color-text-sale` |
| `--color-dim` | `--color-text-secondary` |
| `--size-14` | `--text-sm` |
| `--size-16` | `--text-base` |
| `--size-24` | `--text-lg` |
| `#111827` | `var(--color-text-primary)` |
| `#ffffff` | `var(--color-bg-primary)` |
| `#3b82f6` | `var(--color-text-link)` |
| `#b12704` | `var(--color-text-sale)` |
| `#d7c6a8` | `var(--color-text-secondary)` |
| `#f3f4f6` | `var(--color-bg-secondary)` |
| `#e5e7eb` | `var(--color-border)` |
| `8px` | `var(--space-xs)` |
| `12px` | `var(--space-sm)` |
| `16px` | `var(--space-md)` |
| `24px` | `var(--space-lg)` |
| `14px` | `var(--text-sm)` |
| `16px` | `var(--text-base)` |
| `24px` | `var(--text-lg)` |
| `600` | `var(--font-weight-medium)` |
| `700` | `var(--font-weight-bold)` |
| `12px` | `var(--radius-md)` |

## Lint rules

1. **`max-specificity`** - Prevents selectors with specificity exceeding 0-2-0 in components layer and 0-1-0 in base layer. This prevents specificity wars and ensures maintainable CSS.

2. **`declaration-no-important`** - Prohibits `!important` declarations except in the utilities layer. This ensures the cascade layers work as intended.

3. **`custom-property-pattern`** - Enforces that all custom properties follow the role-naming convention (e.g., `--color-text-primary` instead of `--color-gray-800`).

4. **`no-unknown-properties`** - Ensures only valid CSS properties are used, preventing typos and unsupported properties.

5. **`unit-no-unknown`** - Validates that all units are appropriate for their property values.

6. **`color-named`** - Requires using named colors or custom properties instead of hex literals.

7. **`selector-class-pattern`** - Enforces consistent naming conventions (BEM in this case) across class selectors.

8. **`selector-max-compound-selectors`** - Limits the number of compound selectors to prevent overly specific selectors.

9. **`selector-max-id`** - Limits the number of ID selectors in a rule to prevent overly specific selectors.

10. **`layer-order`** - Ensures that CSS rules are placed in the correct cascade layers as declared at the top of the stylesheet.
