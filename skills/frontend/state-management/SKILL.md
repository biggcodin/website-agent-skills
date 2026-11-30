---
name: state-management
description: >-
  Classifies frontend state (server cache, client UI, URL, form) and chooses
  placement: local state, context, or a store library. Covers normalization,
  cache invalidation, and optimistic update pitfalls. Use when deciding where
  state lives, whether to add a state library, or fixing duplicated/stale
  data across components.
license: MIT
metadata:
  domain: frontend
  version: "1.0.0"
  author: website-agent-skills
  tags: state, context, cache, normalization, store
  related: frontend-architecture, typescript-practices, component-architecture
---

# State Management

## Purpose

Decide, for each piece of state, where it lives and what manages it — and
equally, when no library is needed. Output: a state inventory table, correct
placement per piece, and documented invalidation behavior for server data.
Prevents the two classic failure modes: everything in a global store, and
fifteen unrelated `useState` hooks passing data through five components.

## When to use

- Starting a feature with data requirements (which state, where).
- Two components show different values for "the same" data (stale copies).
- Considering adding Redux/Zustand/Jotai/MobX or a server-cache library.
- Prop drilling ≥ 3 levels or context re-render storms.

## When not to use

- Server-side caching strategy or backend state (backend domain skills).
- Component split questions once state is placed (use `component-architecture`).
- Type-shape questions (use `typescript-practices`).

## Prerequisites

- Data source inventory: which endpoints/entities exist, who mutates them.
- Existing libraries pinned (router, fetch layer, any store).
- Update frequency knowledge per state piece (per keystroke? per request?).

## Procedure

1. **Classify every state piece** into exactly one of four kinds — this is
   the entire foundation of the decision:

| Kind | Definition | Examples |
|------|------------|----------|
| Server cache | Backend data mirrored client-side; has an owner | user profile, product list, permissions |
| Client UI state | Widgets, selections, ephemeral UI | modal open, selected tab, draft filters |
| URL state | Shareable, affects deep-linking | search query, page number, sort order |
| Form state | Input values with validation lifecycle | field values, touched, errors |

2. **Place each kind by default rule**: server cache → a query/cache library
   or framework cache (React Query, SWR, RSC/loader); URL state → the router
   (query params); form state → a form library or local state; remaining UI
   state → `useState` closest to where it renders. If UI ends up coupled to
   the store implementation, expose a provider implementing a generic
   `state / actions / meta` interface and have components consume the
   interface, not the hook or store — providers stay swappable [decoupling
   contract re-expressed from vercel-labs/agent-skills
   composition-patterns, MIT].
3. **Escalate UI state only when forced**: local `useState` → lifted state /
   context when ≥ 2 sibling subtrees need it → a store when the subtree is
   broad, updates are high-frequency, or context consumers re-render visibly
   on unrelated changes. Document each escalation with its trigger.
4. **Never duplicate server data.** Components read server entities through
   the cache layer's selectors only. If two components need the same entity,
   they subscribe to the same cache entry, keyed by ID.
5. **Normalize when entities cross-reference**: lists of entities with
   relations (`post.authorId → user`) are stored as `{ byId, allIds }` or as
   cache entries per ID; nesting is allowed only for read-only, bounded
   payloads that are never edited piecewise.
6. **Define invalidation with every mutation**: for each write operation,
   list which cache keys become stale and how they refresh (mark stale and
   refetch on focus, refetch on mutate, or optimistic patch + rollback).
   A mutation with no invalidation plan does not ship.
7. **Apply optimistic updates only for** idempotent, high-success-probability
   mutations where latency is user-visible (like/rename/mark-read). Always
   implement rollback: snapshot previous cache, restore on error, refetch on
   give-up.
8. **Keep derived state derived.** If a value is computable from existing
   state (filtered list, totals), compute it via `useMemo`/selector at render
   time; storing it creates a second source of truth and sync bugs.

## Decision guidance

State placement table (Steps 2–3):

| Signal | Placement |
|--------|-----------|
| Read by one component, resets on unmount | local `useState` |
| Read by many siblings, low-frequency updates | lifted state or context |
| High-frequency updates, wide subtree | external store (atom per slice) |
| Shareable/bookmarkable and drives fetch | URL (router state) |
| Owned by backend | query cache, keyed by endpoint+params |
| Multi-step, validation-heavy | form library with schema |
| Entity edited in two widgets at once | query cache entry shared by ID, never copies |
| Value derivable from other state | computed at render (selector/`useMemo`), not stored |

## Verification

- State inventory table exists: every state piece has kind + owner + invalidation.
- Grep for duplicate sources: no entity stored both in a store and in
  component state; single cache key per entity ID.
- Navigate away and back (or refresh): URL-state pages restore the same view.
- Kill the network during a mutation (devtools offline): optimistic update
  rolls back and the error state renders.
- Context check: with React Profiler, typing in one input does not re-render
  an unrelated subtree consuming the same provider (if it does, split context
  or move that piece to a store).
- No `useEffect` chains that copy prop → state to "keep it in sync" (classic
  derived-state bug; make it derived or lift it).

## Failure handling

- Team insists on a global store for everything: allow it, but enforce Step 6
  (invalidation plan) and Step 8 (derived = computed); the library is
  negotiable, the single-source-of-truth rule is not.
- Cache grows unbounded (infinite scroll): paginate cache entries with a
  window or add eviction (`maxPages`); record the limit.
- Optimistic update conflicts with another user's write: refetch on
  reconciliation; show a non-blocking "updated by others" notice if visible.
- Stale data after mutation not covered by invalidation plan: add the missed
  key to the plan, and add a regression test hitting that flow.
- Choosing not to add a library: default. Add one only when ≥ 2 of these
  hold — > 10 connected components share server data; manual cache
  invalidation has already caused a bug; you need offline/optimistic UX.

## Limitations

- Library APIs evolve; patterns are framework-agnostic, syntax must adapt.
- Cross-tab and offline sync are out of scope (needs dedicated sync engines).
- The four-kind classification does not cover WebGL/canvas/game-loop state.

## Completion criteria

- Every state piece classified, placed by table, with no duplicates.
- Each mutation has a written invalidation list; optimistic paths roll back.
- URL state survives refresh; derived values are never stored.
- Persisted client state (localStorage/sessionStorage) uses version-prefixed
  keys, stores minimal fields, reads/writes inside try/catch (private-mode
  browsers throw), and has a written v(n)→v(n+1) migration [pattern
  re-expressed from vercel-labs/agent-skills react-best-practices, MIT].
- Justified decision record if a store library was added — or none added.
