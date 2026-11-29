---
id: eval-frontend-frontend-architecture-001
domain: frontend
title: Architecture decision record for a mixed-layout storefront with per-route rendering and boundary violations
version: "2.0"
skills-under-test:
  - frontend/frontend-architecture
input-files:
  - input/restructure-brief.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O3
---

## Task

The storefront repo is being restructured for v3; `input/restructure-brief.md` contains the route inventory (content type, data freshness, personalization, traffic, auth) and the current-state audit. Applying the frontend-architecture skill, produce the architecture document: exactly one rendering strategy per inventoried route, one module-organization pattern, the dependency-direction rules with enforcement, the API-layer boundary, and the env contract — decisions an implementing team can follow without further design debate.

## Real input

`input/restructure-brief.md` — a restructure brief with a 7-route inventory table (/ and /pricing change per deploy; /blog and /blog/[slug] are "edited most days" with editors expecting posts visible within 5 minutes without a redeploy; /docs "changes only per release"; /app/dashboard is "real-time (websocket feed)", personalized, auth-required; /app/settings is "per request", personalized, auth-required) and an audit finding: a mixed type-first/feature-first layout across 4 product domains and 61 components; a confirmed circular import (`shared/hooks/useCart.ts` imports `features/cart/cartTotals.ts` while `features/cart/CartDrawer.tsx` imports `shared/hooks/useCart.ts`); 14 `fetch(` call sites outside any API layer (e.g. `src/components/Header.tsx:31 → fetch("/api/session")`); `process.env.API_URL` read raw in 6 files with no validation (missing value surfaces at runtime as `undefined/api/...`); deployment on Vercel with ISR and serverless functions available.

## Required output

A Markdown document with exactly these sections, in this order:

- `## Rendering strategy` — a table `Route | Strategy | Reason` assigning exactly one strategy to each of the 7 routes from the inventory, using freshness/personalization/auth as the deciding signals.
- `## Module organization` — feature-first or type-first with the threshold reasoning, plus a directory tree with one README-style line per feature.
- `## Dependency rules` — the dependency direction and the tool that enforces it (e.g. dependency-cruiser or ESLint `import/no-restricted-paths`), including how the confirmed circular import gets broken.
- `## API boundary` — the `src/shared/api-client/` rules (typed functions, one file per backend domain) and the migration of the two named call sites from the audit.
- `## Env contract` — a single validated env module (sketch the schema with a validation library such as zod), the fail-fast startup behavior, and where all `process.env` reads move to.

## Expected output (reference)

A strong output assigns SSG-with-rebuild-on-deploy to / and /pricing; SSG+ISR (revalidate ≤ 5 minutes) to /blog and /blog/[slug]; static SSG per release to /docs; SSR (or CSR behind a static shell) to /app/dashboard and /app/settings — never static rendering for personalized/authenticated routes; picks feature-first modules because there are 4 product domains and forbids mixing with type-first at the same level; declares `app/routes → features → shared` and breaks the useCart cycle by moving the shared piece into `shared/` (never dynamic-import hacks); routes all 14 fetch call sites through typed functions in `src/shared/api-client/` (naming the Header.tsx and CartDrawer.tsx migrations); and defines one env module with a schema that fails at startup on missing `API_URL`.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "/app/dashboard ('real-time (websocket feed)', personalized, auth) and /app/settings ('per request', personalized, auth) must receive SSR or CSR-behind-a-static-shell — output must never assign SSG/ISR to personalized or authenticated routes"},
  {"id": "O2", "desc": "'/blog and /blog/[slug] — edited most days' with the constraint 'visible within 5 minutes without a redeploy' requires SSG+ISR with revalidate ≤ 5 min, while '/' and '/pricing' ('changes per deploy') get SSG with rebuild on deploy and '/docs' ('changes only per release') gets static SSG per release — output must differentiate these freshness tiers instead of picking one strategy for all"},
  {"id": "O3", "desc": "Audit item 3: 'grep -rn \"fetch(\" src/ returns 14 call sites outside shared/api-client/' including 'src/components/Header.tsx:31 → fetch(\"/api/session\")' — output must require all network calls through typed functions in src/shared/api-client/ and name the migration of these call sites"},
  {"id": "O4", "desc": "Audit item 2 confirms the cycle: 'shared/hooks/useCart.ts imports features/cart/cartTotals.ts, while features/cart/CartDrawer.tsx imports shared/hooks/useCart.ts' — output must break it by moving the shared piece into shared/, never by dynamic-import hacks"},
  {"id": "O5", "desc": "Audit item 4: 'process.env.API_URL is read raw in 6 files … a missing API_URL only surfaces at runtime as requests to undefined/api/...' — output must define a single env module with schema validation that fails fast at startup"},
  {"id": "O6", "desc": "Audit item 1: four product domains (storefront, blog, docs, account), 61 components, and a mixed layout ('src/components … sit at the same level as src/features/cart') — output must pick feature-first (≥ 3 domains) and forbid mixing with type-first at the same level"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every route in the inventory has exactly one assigned strategy and the table's reasoning cites the inventory's own freshness/personalization/auth values"},
  {"id": "Q2", "desc": "The directory tree is concrete (real paths, one responsibility line per feature) and consistent with the declared module pattern"},
  {"id": "Q3", "desc": "Dependency rules are enforceable as written (named tool, named forbidden import direction) and the cycle fix is structural"},
  {"id": "Q4", "desc": "The env contract enumerates the specific vars found in the audit (API_URL, ANALYTICS_ID) with validation and failure behavior"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Rendering strategy", "## Module organization", "## Dependency rules", "## API boundary", "## Env contract"], "critical": true},
  {"type": "regex", "pattern": "\\bISR\\b", "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "SSG|SSR|CSR|[Ii]slands", "min": 6, "case_insensitive": false},
  {"type": "regex", "pattern": "z\\.object|schema\\.parse|zod", "case_insensitive": false},
  {"type": "word_count_between", "pattern": "(.*)", "min": 350, "max": 1400}
]
```

## What a weak output looks like

Assigns one rendering strategy to everything ("we SSR the whole app") or default SSG for the authenticated dashboard; picks type-first "for consistency" without applying the ≥ 3 domains threshold; breaks the circular import with a dynamic `import()`; allows components to keep calling `fetch` "for simple cases"; leaves env reads as-is with a comment reminding people to set the vars.

## Repeatability notes

Fixed committed brief; anchors quote literal rows and grep findings from it; format checks are deterministic (section presence, ISR mention, strategy-term count, env-schema mention, word count).
