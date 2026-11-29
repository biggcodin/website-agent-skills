# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:03:59Z_

---

## Rendering strategy

| Route | Strategy | Reason |
|-------|----------|--------|
| / | SSG + ISR | Marketing content, no personalization, high traffic benefits from fast static rendering with revalidation to catch content updates |
| /pricing | SSG + ISR | Marketing content, no personalization, high traffic benefits from fast static rendering with revalidation to catch pricing updates |
| /blog | SSG + ISR | Content with daily updates, no personalization, ISR allows new content to appear within 5 minutes without redeploy |
| /blog/[slug] | SSG + ISR | Content with daily updates, no personalization, ISR allows new content to appear within 5 minutes without redeploy |
| /docs | SSG | Content that only changes per release, no personalization, perfect for static generation with no revalidation needed |
| /app/dashboard | SSR | Personalized and real-time data needs, requires server-side rendering for authentication and websocket feed integration |
| /app/settings | SSR | Personalized content, per-request data freshness, requires server-side rendering for authentication |

## Module organization

Feature-first organization is selected because there are 4 distinct product domains (storefront, blog, docs, account) and the team has grown to 3 separate shipping teams. The threshold of ≥ 3 product domains is met, making feature-first the appropriate choice for clear boundaries and team autonomy.

Directory tree:
```
src/
├── app/                          # Next.js app router
│   ├── layout.tsx                # Root layout
│   └── page.tsx                 # Home page
├── features/                     # Feature-first organization
│   ├── storefront/               # Core storefront functionality
│   │   ├── components/           # Storefront-specific components
│   │   ├── hooks/               # Storefront-specific hooks
│   │   ├── types/               # Storefront-specific types
│   │   └── README.md             # Core storefront components and hooks for product display, cart, and navigation
│   ├── blog/                    # Blog functionality
│   │   ├── components/          # Blog-specific components
│   │   ├── hooks/              # Blog-specific hooks
│   │   ├── types/              # Blog-specific types
│   │   └── README.md           # Blog components for post listing, individual posts, and categories
│   ├── docs/                    # Documentation functionality
│   │   ├── components/         # Docs-specific components
│   │   ├── hooks/             # Docs-specific hooks
│   │   ├── types/             # Docs-specific types
│   │   └── README.md          # Documentation components for versioned docs and search
│   └── account/                # Account functionality
│       ├── components/         # Account-specific components
│       ├── hooks/             # Account-specific hooks
│       ├── types/             # Account-specific types
│       └── README.md          # Account components for dashboard, settings, and authentication
├── shared/                      # Shared utilities and abstractions
│   ├── components/              # Reusable UI components
│   ├── hooks/                  # Reusable hooks
│   ├── lib/                    # Utility libraries
│   ├── api-client/             # API client functions and types
│   ├── config/                 # Environment configuration
│   └── README.md               # Shared UI components, hooks, utilities, and API client
└── types/                       # Global type definitions
    └── README.md                # Global TypeScript type definitions
```

## Dependency rules

The dependency direction follows a strict hierarchy: `app/routes → features → shared (ui, lib, api-client)`. Features may import from shared; shared must never import features; routes may import anything below.

The circular import between `shared/hooks/useCart.ts` and `features/cart/cartTotals.ts` will be broken by:
1. Moving all cart-related logic into `features/storefront/`
2. Creating a new `features/storefront/hooks/useCart.ts` that contains the cart logic
3. Updating `shared/hooks/useCart.ts` to import from `features/storefront/hooks/useCart.ts` (reversing the dependency direction)

This will be enforced using `dependency-cruiser` with a configuration that prohibits:
- Any imports from `features/` in `shared/`
- Any imports from `app/` in `features/` or `shared/`

## API boundary

All network calls must go through `src/shared/api-client/`, which contains:
- Typed functions for each backend domain
- One file per backend domain (e.g., `cart.ts`, `products.ts`, `user.ts`)
- Response types generated from OpenAPI schema or hand-written next to client functions

Migration of the two named call sites:
1. `src/components/Header.tsx:31` → `fetch("/api/session")` 
   - Will be replaced with `import { getSession } from '@/shared/api-client/user';`
   - Call becomes `getSession()`

2. `src/features/cart/CartDrawer.tsx:58` → `fetch("/api/cart", { method: "POST", ... })`
   - Will be replaced with `import { updateCart } from '@/shared/api-client/cart';`
   - Call becomes `updateCart(data)`

## Env contract

Environment configuration will be centralized in `src/shared/config/env.ts` with validation using Zod:

```ts
// src/shared/config/env.ts
import { z } from 'zod';

const schema = z.object({
  API_URL: z.string().url(),
  ANALYTICS_ID: z.string().optional(),
  NEXT_PUBLIC_SENTRY_DSN: z.string().optional(),
});

export const env = schema.parse(process.env);
```

This module will be imported at startup and fail fast with named errors if required values are missing. All `process.env` reads throughout the application will be replaced with imports from this module.
