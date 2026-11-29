# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:14:02Z_

---

## Header audit

| URL/class | Current directive | Tier | Recommended directive | Why |
|----------|------------------|------|----------------------|-----|
| `/` (HTML documents) | `max-age=86400, public` | HTML | `no-cache` | Must always revalidate to fetch updated asset references |
| `/assets/*` (content-hashed static assets) | `no-cache`, `etag off` | Hashed assets | `max-age=31536000, immutable` | Content never changes under one name; hash busting handles updates |
| `/api/products` | `no-store` | Public API | `max-age=60, s-maxage=600, stale-while-revalidate=86400` | CDN can shield origin with short TTL and stale-while-revalidate |
| `/api/cart` | `max-age=300, public` | User-specific API | `private, max-age=300` | Cart data is user-specific and should not be shared in public caches |
| `/account` | `no-store` | Auth pages/PII | `no-store` | Correct - sensitive data should never be cached |

## Deploy pipeline fix

1. **HTML caching + purge**:
   - Add CDN purge hook for `/` (HTML paths) immediately after deploy
   - Set HTML directive to `no-cache` (store + revalidate)
   - Implement automated purge of HTML paths on deploy

2. **Old-asset retention window**:
   - Modify pipeline to keep previous release's assets for 24 hours after deploy
   - Update CDN configuration to respect this retention window
   - Set up automated cleanup of old assets after retention period

3. **Validator behavior**:
   - Enable ETag headers for `/api/products` to support conditional requests
   - Add `Last-Modified` headers for all dynamic content
   - Implement 304 response handling for product catalog API

## Incident diagnosis

### T-104: "Banner still shows last week's promo"

- **Cache layer**: Browser disk cache (Age: 43199s shows CDN hit with stale content)
- **Root cause**: HTML documents cached with `max-age=86400` (24 hours) without revalidation
- **Chain**: Deploy #4711 updated banner content → HTML still served from cache → browser shows old banner → hard reload bypasses cache

### T-109: Order confirmation rendered with OLD prices under NEW header

- **Cache layer**: CDN cache (Age header present but not captured in probe)
- **Root cause**: HTML and product API cached separately → HTML updated but product prices still stale
- **Chain**: Deploy updated HTML with new header → product API still returning stale prices → mixed old/new content displayed

### T-117: Blank page with 404 for /assets/app.9f2c1.js

- **Cache layer**: CDN origin (404 indicates asset was purged but still referenced)
- **Root cause**: Pipeline deleted old assets immediately after upload → HTML still references old hashed asset name
- **Chain**: Deploy uploaded new app.c41d8be.js → pipeline deleted app.9f2c1.js immediately → HTML still references app.9f2c1.js → 404 error → page blank

### T-121: Shoppers seeing each other's cart contents

- **Cache layer**: Shared CDN cache (public directive on user-specific data)
- **Root cause**: Cart API cached with `public` directive in shared cache
- **Chain**: User A accesses cart → cart data cached publicly → User B accesses cart → receives User A's cart data → privacy violation

## Verification

### Per-tier curl commands

```bash
# HTML documents (should have no-cache and revalidate)
curl -sI https://shop.example.com/ | grep -i -E "cache-control|etag|age"

# Hashed assets (should be immutable)
curl -sI https://shop.example.com/assets/app.c41d8be.js | grep -i -E "cache-control|etag|age"

# Public API (should have s-maxage and stale-while-revalidate)
curl -sI https://shop.example.com/api/products | grep -i -E "cache-control|etag|age"

# User-specific API (should be private)
curl -sI https://shop.example.com/api/cart | grep -i -E "cache-control|etag|age"

# Auth pages (should be no-store)
curl -sI https://shop.example.com/account | grep -i -E "cache-control|etag|age"
```

### 304 round trip verification

```bash
# Get ETag from product API first
ETAG=$(curl -sI https://shop.example.com/api/products | grep -i etag | cut -d' ' -f2 | tr -d '\r')

# Then test conditional request
curl -s -o /dev/null -w "%{http_code}\n" -H "If-None-Match: $ETAG" https://shop.example.com/api/products
```

### Deploy test verification

```bash
# Before deploy, check current HTML and asset hashes
curl -sI https://shop.example.com/assets/app.c41d8be.js | grep -i "cache-control"

# After deploy, verify:
# 1. New HTML references new hash
curl -s https://shop.example.com/ | grep -o "app\.[a-f0-9]\{8\}\.js"

# 2. Old hash still resolves for retention window
curl -sI https://shop.example.com/assets/app.c41d8be.js | grep -i "age"

# 3. HTML was purged (no Age header or new ETag)
curl -sI https://shop.example.com/ | grep -i -E "cache-control|etag|age"

# 4. Cart API no longer public
curl -sI https://shop.example.com/api/cart | grep -i "cache-control"
```
