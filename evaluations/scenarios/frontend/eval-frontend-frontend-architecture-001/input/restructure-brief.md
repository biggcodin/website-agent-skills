# Storefront restructure brief (v2 → v3)

## Why now

Three teams ship into the same tree; the type-first layout has drifted into
a mixed layout with feature folders next to generic folders, `shared/`
imports from `features/`, and network calls scattered across components.
Before the next quarter starts we need one architecture decision record
the implementing teams can follow without further design debate.

## Route inventory (analytics, last 30 days)

| Route          | Content type  | Data freshness              | Personalized | Traffic  | Auth |
|----------------|---------------|-----------------------------|--------------|----------|------|
| /              | marketing     | changes per deploy          | no           | 41k/day  | no   |
| /pricing       | marketing     | changes per deploy          | no           | 12k/day  | no   |
| /blog          | content       | edited most days            | no           | 8k/day   | no   |
| /blog/[slug]   | content       | edited most days            | no           | 24k/day  | no   |
| /docs          | content       | changes only per release    | no           | 5k/day   | no   |
| /app/dashboard | transactional | real-time (websocket feed)  | yes          | 9k/day   | yes  |
| /app/settings  | transactional | per request                 | yes          | 3k/day   | yes  |

## Current-state audit (grep + dependency-cruiser)

1. Layout: `src/components` (38 files), `src/hooks` (14), `src/lib` (9) sit
   at the same level as `src/features/cart` and `src/features/blog`. Four
   product domains exist: storefront, blog, docs, account. 61 components
   total.
2. Circular import confirmed by dependency-cruiser:
   `shared/hooks/useCart.ts` imports `features/cart/cartTotals.ts`, while
   `features/cart/CartDrawer.tsx` imports `shared/hooks/useCart.ts`.
3. Network calls outside an API layer — `grep -rn "fetch(" src/` returns
   14 call sites outside `shared/api-client/`, for example:
   - `src/components/Header.tsx:31` → `fetch("/api/session")`
   - `src/features/cart/CartDrawer.tsx:58` → `fetch("/api/cart", { method: "POST", ... })`
4. Configuration: `process.env.API_URL` is read raw in 6 files and
   `process.env.ANALYTICS_ID` in 2; there is no config module. A missing
   `API_URL` only surfaces at runtime as requests to `undefined/api/...`.
5. Deployment target: Vercel. Static builds and serverless functions are
   available; ISR and per-route rendering are supported by the pinned
   Next.js version.

## Constraints

- The docs team publishes releases as a static bundle; docs content never
  changes between releases.
- Blog editors publish several posts per day and expect new posts to be
  visible within 5 minutes without a redeploy.
- The account area is fully behind login; SEO there is irrelevant.
