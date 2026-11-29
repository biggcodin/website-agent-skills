---
name: frontend-architecture
description: >-
  Designs frontend application structure: rendering strategy selection, module
  boundaries, data flow, and code organization for maintainable web apps. Use
  when starting a new frontend project, restructuring an existing one, or
  choosing between SSR/SSG/CSR/islands approaches.
license: MIT
metadata:
  domain: frontend
  version: "1.0.0"
  author: website-agent-skills
  tags: architecture, rendering, ssr, code-organization
  related: component-architecture, state-management, frontend-debugging
---

# Frontend Architecture

## Purpose

Produce a concrete architecture plan for a web frontend: one rendering strategy
per route group, one module-organization pattern, explicit dependency-direction
rules, and an API-layer boundary. The deliverable is an architecture document
plus a scaffolded directory tree that the implementing agent can follow without
further design decisions.

## When to use

- Scaffolding a new frontend project or adding a major route group.
- Restructuring an existing app that has circular imports or "utils" sprawl.
- Choosing between SSR, SSG, CSR, or islands for a page or route.
- Deciding where API calls live (components vs a service layer).

## When not to use

- Building a single reusable component (use `component-architecture`).
- Selecting a state library (use `state-management`).
- Performance tuning of an already-built app (use `rendering-performance`).
- Backend API design; this skill only defines the client boundary.

## Prerequisites

- Route inventory: list of pages/routes with traffic and data-freshness needs.
- Tech stack pinned (framework, bundler, TypeScript).
- Deployment target known (static host, Node server, edge) — it constrains
  rendering choices in Step 2.
- Engineering conventions: read `../../../standards/engineering-standards.md`.

## Procedure

1. **Inventory routes.** For each route record: content type (marketing,
   dashboard, transactional), data freshness requirement (real-time, per
   request, per deploy, never), personalization (yes/no), and expected traffic.
2. **Assign a rendering strategy per route** using the decision matrix in
   `references/rendering-strategy-matrix.md`. Default to SSG+ISR for content,
   SSR for personalized/dynamic, CSR inside authenticated shells, islands for
   mostly-static pages with isolated interactive widgets.
3. **Pick a module organization.** Prefer feature-first (`src/features/<name>/`)
   when there are ≥ 3 distinct product domains; use type-first
   (`src/components|hooks|lib`) only for small apps (< ~15 components) or pure
   utility libraries. Do not mix both at the same level.
4. **Define the dependency direction** and write it into the architecture doc:
   `app/routes → features → shared (ui, lib, api-client)`. Features may import
   shared; shared must never import features; routes may import anything below.
   Enforce with `dependency-cruiser` or ESLint `import/no-restricted-paths`.
5. **Create the API layer boundary.** All network calls go through
   `src/shared/api-client/` (typed functions, one file per backend domain).
   Components never call `fetch` directly; features import typed client
   functions. Types for responses are generated from the API schema where one
   exists (OpenAPI → types), otherwise hand-written next to the client.
6. **Handle configuration explicitly.** Enumerate every env var in a single
   module with validation at startup (fail fast on missing values):

```ts
// src/shared/config/env.ts
const schema = z.object({
  API_URL: z.string().url(),
  ANALYTICS_ID: z.string().optional(),
});
export const env = schema.parse(process.env); // throws with missing names
```

7. **Write the architecture document** (≤ 2 pages): rendering table from Step
   2, directory tree, dependency rules from Step 4, API boundary from Step 5,
   env contract from Step 6.
8. **Scaffold the tree** with empty directories and one README line per
   feature describing its responsibility.

## Decision guidance

| Situation | Action |
|-----------|--------|
| Content site, SEO matters, data changes per deploy | SSG, rebuild on content change |
| Content site with frequent updates | SSG + ISR/revalidation (revalidate ≤ data TTL) |
| Personalized or authenticated page | SSR (or CSR behind a static shell) |
| App-like dashboard, login required, SEO irrelevant | CSR |
| Mostly static page with one interactive widget | Islands; hydrate that widget only |
| Unknown / mixed | Default SSG+ISR, escalate to SSR only when a route proves dynamic |
| ≥ 3 product domains or teams | Feature-first modules |
| Small app, one team, < 15 components | Type-first modules |

## Verification

- Every route in the inventory has exactly one assigned rendering strategy.
- Run the dependency rule check (e.g. `npx dependency-cruiser --validate`):
  zero violations, especially no `shared → features` imports.
- Grep proves no `fetch(` outside `shared/api-client/`.
- `env.ts` parses at startup; deleting a required var makes boot fail with a
  named error.
- Lighthouse/`curl -I` spot check: SSG routes return cached HTML with content
  in the initial payload (see `../../../references/core-web-vitals-thresholds.md`).

## Failure handling

- Missing route inventory: build a minimal one from the router config before
  choosing strategies; do not guess freshness requirements.
- Framework lacks a chosen strategy (e.g. no ISR on static hosting): fall back
  one step down the matrix (ISR → SSG with scheduled rebuilds) and record the
  deviation in the architecture doc.
- Circular import detected: break it by moving the shared piece into
  `shared/`, never by dynamic-import hacks.
- Team rejects feature-first: keep dependency rules and API boundary; they are
  mandatory regardless of module style.

## Limitations

- Does not cover backend architecture, database design, or CDN configuration.
- Rendering matrix assumes a modern meta-framework; legacy SPA-only stacks may
  only support CSR + prerender workarounds.
- Does not produce actual feature code — only structure and boundaries.

## Completion criteria

- Architecture document committed with rendering table, dependency rules, and
  env contract.
- Directory tree scaffolded and dependency check passes in CI.
- API client layer exists with typed functions for all known endpoints.
- No runtime network calls outside the API layer.
