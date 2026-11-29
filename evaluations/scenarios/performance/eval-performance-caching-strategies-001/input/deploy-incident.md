# Deploy incident #4711 — "customers see yesterday's storefront"

Date: 2026-11-26
Deploy: storefront release r219, 09:14 UTC.

## Deploy pipeline facts (from the CI config and the CDN dashboard)

- The pipeline uploads the new /assets/* bundle, then DELETES the
  previous release's files from the CDN origin immediately after the
  upload step succeeds.
- CDN purge for HTML paths: NOT configured — the dashboard shows
  "no purge hooks on /" (only /assets/* is purged, on upload).
- No service worker is deployed on this site.

## Support reports (23 tickets between 09:20 and 11:05 UTC)

- T-104: "Banner still shows last week's promo." A hard reload
  (Ctrl+Shift+R) fixed it for this user; normal reload did not.
- T-109: Order confirmation rendered with OLD prices under the NEW
  header. Another shopper saw the reverse (new prices, old footer).
- T-117: Blank page. Console shows 404 for /assets/app.9f2c1a.js while
  /assets/app.c41d8be.js is live. Reloading after ~5 minutes fixed it.
- T-121: Two shoppers behind the same office NAT saw EACH OTHER's cart
  contents when opening the cart page within a minute of each other.

## Probe output captured by on-call at 11:10 UTC

$ curl -sI https://shop.example.com/
  HTTP/2 200
  cache-control: max-age=86400, public
  age: 43199

$ curl -sI https://shop.example.com/assets/app.c41d8be.js
  HTTP/2 200
  cache-control: no-cache
  age: 612

$ curl -s -o /dev/null -w "%{http_code}\n" \
    -H 'If-None-Match: "e5f2"' https://shop.example.com/api/products
  200

(the /api/products probe returned 200, never 304 — the origin does not
answer conditional requests for that route)

## Impact

- 23 tickets in under two hours; two hours of engineering time on the
  incident bridge; the r219 rollback was considered but not executed.
