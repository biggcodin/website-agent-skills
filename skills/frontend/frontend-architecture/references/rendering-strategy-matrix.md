# Rendering Strategy Decision Matrix

Deep-dive companion to the `frontend-architecture` skill. Use it when the
two-line default in the SKILL.md procedure is not enough — e.g. mixed-requirement
routes, framework migrations, or when a stakeholder challenges the choice.

## 1. Strategy definitions

| Strategy | HTML produced | Where | JS role |
|----------|--------------|-------|---------|
| **SSG** (static site generation) | At build time | Build server | Hydration only |
| **ISR / revalidation** | At build, regenerated on demand after TTL | Build server + runtime cache | Hydration only |
| **SSR** (server-side rendering) | Per request | Node/edge server | Hydration |
| **CSR** (client-side rendering) | Empty shell, content after JS runs | Browser | Everything |
| **Islands / selective hydration** | Static shell at build; isolated client components hydrate | Build + browser | Only island components |

## 2. Decision factors, weighted

Score each route 0–3 per factor. The strategy with the highest total (with
hard constraints applied first) wins. Hard constraints override scores: if the
host cannot run a server, SSR is out regardless of score.

| Factor | Why it matters | SSG/ISR | SSR | CSR | Islands |
|--------|----------------|---------|-----|-----|---------|
| SEO / crawlability | Content must be in initial HTML | 3 | 3 | 0 (1 with prerender) | 3 |
| First contentful paint | LCP threshold (see repo CWV reference) | 3 | 2 | 1 | 3 |
| Personalization | Per-user content defeats caching | 0 | 3 | 2 | 2* |
| Data freshness ≤ 30 s | Content must change near-instantly | 0 | 3 | 2 | 1 |
| Infra cost / ops | Static hosting is cheapest | 3 | 1 | 3 | 3 |
| Interactivity density | App-like screens need full JS | 2 | 2 | 3 | 1 |
| Auth wall in front | Crawlers never see it anyway | 1 | 2 | 3 | 1 |

\* Islands allow one personalized island to fetch client-side while the shell
stays static.

## 3. Content-type → strategy mapping

| Route type | Default | Override condition |
|------------|---------|--------------------|
| Marketing / landing pages | SSG | A/B testing server-side → SSR |
| Blog / docs / help center | SSG | Editor needs < 5 min publish → ISR |
| Product listing / category pages | ISR (revalidate = price TTL) | Faceted search on server → SSR |
| Product detail | ISR | Real-time stock badge → island fetching client-side |
| Search results | SSR or CSR | Prefetchable popular queries → ISR |
| Checkout / forms with secrets | CSR behind static shell | Server-validated pricing → SSR |
| Dashboard / admin | CSR | SEO or link-preview need → SSR |
| Notifications / feed | SSR + streaming | Polling acceptable → CSR |

## 4. Framework capability check

Before committing, verify the chosen strategy is supported by the pinned stack.
Known capability anchors (verify against the pinned version's docs):

| Capability | Exists when… |
|------------|--------------|
| SSG | Build emits `.html` per route (static export, prerender list) |
| ISR | Framework exposes revalidation API (e.g. `revalidate` route config, on-demand revalidate endpoint) and host has a cache that can be purged |
| SSR | A Node/edge runtime serves requests (check `package.json` server scripts or adapter config) |
| Streaming SSR | Runtime supports streaming responses and framework supports `<Suspense>` boundaries above the fold |
| Islands | Framework supports per-component client entry points (e.g. `client:load` directives, partial hydration config) |

If a capability is missing, apply the documented fallback (Section 6) or change
the deployment target — do not hand-roll a substitute.

## 5. Hybrid application rules

1. Assign strategies **per route**, never per app. A single app can mix SSG
   marketing pages with a CSR dashboard.
2. Keep one hydration boundary: an SSG/SSR page hydrates fully; islands pages
   list their islands explicitly in a manifest so hydration cost is auditable.
3. Navigation between strategies is allowed via `<a>`/router links; document
   which transitions cause a full page load (CSR → SSG) vs soft navigation.
4. Shared layout must not depend on server-only data if any route using it is
   CSR — otherwise the CSR variant of the layout diverges.

## 6. Fallback ladder

When the ideal strategy is unavailable, degrade in this order:

- **ISR unavailable** → SSG with scheduled rebuilds (interval = data TTL) or
  on-demand rebuild triggered by CMS webhook.
- **SSR unavailable** (static host only) → CSR behind a prerendered static
  shell; inject critical content via edge middleware if available.
- **Streaming unavailable** → SSR with skeleton placeholders in initial HTML.
- **Islands unavailable** → SSG with a small hydration bundle; enforce a
  client-JS budget (≤ 170 KB gzip for the route) as a substitute.

## 7. Route inventory template

Copy into the architecture document (Step 1 of the SKILL.md procedure):

| Route | Content type | Freshness need | Personalized | Auth | Traffic | Strategy | Fallback |
|-------|--------------|----------------|--------------|------|---------|----------|----------|
| `/` | marketing | per deploy | no | no | high | SSG | — |
| `/products/[id]` | detail | ≤ 60 s | no | no | high | ISR 60 | SSG+cron |
| `/dashboard` | app | real-time | yes | yes | med | CSR | — |
| `/search` | results | per request | partial | no | med | SSR | CSR |

## 8. Latency and cost trade-offs

Where the time goes for a user on a mid-tier phone + 4G:

| Strategy | TTFB | FCP | Interaction readiness | Scaling cost driver |
|----------|------|-----|-----------------------|---------------------|
| SSG | CDN edge (fast, flat) | Fast | After hydration | Build minutes only |
| ISR | CDN edge; miss = one server render | Fast | After hydration | Rebuild/revalidate compute |
| SSR | Server render per request | Medium | After hydration | Server CPU grows with traffic |
| Streaming SSR | First byte fast, content streams | Fast (shell) | After hydration + stream end | Server CPU + connection time |
| CSR | Static shell (fast) | Slow (JS download + render) | Slowest: after data fetch | Static hosting, near-flat |
| Islands | CDN edge (fast) | Fast | Variable per island | Static + small JS budget |

Interpretation rules:

- If p75 LCP is already green with SSG, do not move to SSR "for freshness" —
  move to ISR with a TTL matching the data (see CWV thresholds reference).
- If interaction readiness dominates (dashboards), CSR's slow FCP matters less
  than SSR's per-request cost; prefer CSR behind a cached shell.
- SSR cost is linear in traffic; SSG/ISR cost is linear in content churn.
  High-traffic + low-churn always favors static variants.

## 9. Caching and headers per strategy

| Strategy | Browser cache | CDN cache | Revalidation signal |
|----------|---------------|-----------|---------------------|
| SSG | `immutable, max-age=31536000` for hashed assets | HTML: `max-age=0, must-revalidate` or SWR | New deploy changes HTML |
| ISR | HTML: `s-maxage=TTL, stale-while-revalidate=86400` | TTL-based | Background refresh after TTL; on-demand purge endpoint |
| SSR | HTML: `no-store` (personalized) | Bypass cache; cache only per-user at edge if safe | None needed |
| CSR shell | Shell HTML cached; data never cached in HTTP without explicit directive | Shell `s-maxage` short | Data freshness handled by client cache |
| Islands | Same as SSG for shell | Same as SSG | Island fetches are client-side, uncached |

Rules:

- Personalized responses must never land in a shared cache: verify no
  `Cache-Control: public` on authenticated routes before shipping SSR.
- ISR TTL always ≤ the freshness requirement recorded in the route inventory.
- Every HTML strategy must ship cache headers deliberately; "default headers"
  is an unreviewed decision.

## 10. Worked examples

**Docs site, 2000 pages, content edited in a CMS 3×/week.**
Scores: SEO high, FCP high, freshness low, personalization none.
Choice: SSG with on-demand rebuild via CMS webhook; ISR unnecessary at that
churn. Budget: client JS ≤ 120 KB (search widget as island).

**Marketplace product pages, 500k SKUs, price updates every few minutes.**
Choice: ISR with `revalidate = 60`; real-time stock badge rendered as an
island fetching client-side. Reason: per-request SSR for 500k SKUs is cost-
prohibitive; 60 s price TTL matches business tolerance.

**Authenticated analytics dashboard, heavy charts, no SEO need.**
Choice: CSR. Server renders a shared static shell (logo, nav) so navigation
feels instant; all data client-fetched with a query cache. No SSR because
every byte is personalized.

**News homepage, editor wants updates live, anonymous traffic spikes.**
Choice: streaming SSR at the edge with `s-maxage=30, stale-while-revalidate=600`
— full freshness at 30 s granularity with cache absorbing spikes.

## 11. Anti-patterns

- **SSR by default** for a site that is 90% static content: pays per-request
  server cost for no freshness benefit.
- **CSR for the marketing home page**: LCP depends on JS execution; crawlers
  may index a shell.
- **One global hydration** on an islands-capable stack: turns islands back
  into SPA cost while keeping island complexity.
- **ISR with TTL longer than the business tolerance** recorded in the
  inventory: silent staleness, discovered by users.
- **Personalized content in a shared CDN cache**: leaks one user's data to
  another; check `Vary`/`private` headers on every authenticated route.
- **Strategy chosen per framework enthusiasm** ("we have SSR, so we use it")
  without scoring the decision factors in Section 2.

## 12. Review checklist

- [ ] Every route row in the inventory has a strategy and a fallback.
- [ ] Hard constraints checked against the deployment target before scoring.
- [ ] ISR TTL values ≤ the data freshness requirement they serve.
- [ ] No route uses SSR solely because "it feels safer" — a factor score or
      hard constraint justifies it.
- [ ] Client-JS budget recorded per strategy (CSR exempted, islands and SSG
      budgeted ≤ 170 KB gzip, SSR ≤ 200 KB gzip including hydration runtime).
- [ ] Fallback ladder acknowledged in the architecture doc for any strategy
      the stack cannot fully support.
