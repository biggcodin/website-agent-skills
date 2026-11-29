---
id: eval-frontend-state-management-001
domain: frontend
title: State triage for a cart feature with duplicated server data, synced copies, and mutations without invalidation
version: "2.0"
skills-under-test:
  - frontend/state-management
input-files:
  - input/cart-feature.tsx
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

Triage the cart feature excerpts in `input/cart-feature.tsx` behind the ticket "Cart badge shows 4 items, checkout summary says 3; sometimes the drawer shows a deleted item until a full refresh." Applying the state-management skill, produce the state inventory classifying every state piece into the four kinds with the correct placement, the refactors for the duplicated server data / copy-synced state / non-URL state, the invalidation plan per mutation, and the store verdict (keep or trim the global store, with the add-a-library criteria).

## Real input

`input/cart-feature.tsx` — a review bundle of four excerpts: `Header` and `CheckoutSummary` each fetch `/api/user` into their own `useState` (two copies of the same entity, causing the "Hi, guest" vs name divergence); `CheckoutSummary` keeps a `cartDraft` synced via `useEffect(() => { if (serverCart) setCartDraft(serverCart); }, [serverCart]); // keep the editable draft in sync` and a stored `visibleItems` re-synced from `(cartDraft?.items ?? []).filter((i) => i.inStock)`; search state `q`/`page` "drive fetch but are not in the URL: refreshing loses the search"; `CartList.like()` fills the heart optimistically with a `.catch` that leaves it filled on failure, and `removeItem()` DELETEs with "nothing marks the cart cache stale — the drawer keeps the deleted item until a full page refresh"; `cartDrawerOpen` lives in the global Zustand store although "only CartDrawer and its trigger button (same header block) read it"; and `DiscountForm` (reference excerpt) correctly keeps values/touched/errors locally.

## Required output

A Markdown document with exactly these sections, in this order:

- `## State inventory` — a table `State piece | Kind | Current placement | Correct placement | Trigger/reason`, classifying each piece as exactly one of: server cache / client UI state / URL state / form state (per the skill's four kinds).
- `## Refactors` — the concrete changes: one cache entry for the user entity keyed by ID subscribed from both components; draft and visible items made derived or lifted (no copy-sync effects); `q`/`page` moved to the router; `cartDrawerOpen` moved local (or justified escalation with its trigger).
- `## Invalidation plan` — per mutation (`like`, `removeItem`, any future cart writes): which cache keys become stale and how they refresh, plus the required optimistic-update rollback (snapshot previous cache, restore on error, refetch on give-up).
- `## Store verdict` — whether the global store stays, what it may hold after the refactor, and the skill's criteria for adding a cache/store library (≥ 2 of: > 10 connected components share server data; manual invalidation has already caused a bug; offline/optimistic UX needed) applied to this feature.

## Expected output (reference)

A strong output classifies: `user` → server cache (never duplicated — both components subscribe to one cache entry keyed by ID, which also explains the badge-3-vs-4 divergence symptom); `serverCart`/`cartDraft` → server cache with the draft derived (the copy-sync effect deleted, not extended); `visibleItems` → derived at render (`useMemo`/selector — the stored copy deleted); `q`/`page` → URL state in the router (shareable, drives fetch, survives refresh); `likedIds` → client UI state with rollback on the optimistic path (snapshot → restore on error); `cartDrawerOpen` → client UI state local to the header subtree (escalation documented only if ≥ 2 sibling subtrees need it); discount form fields → form state, already correct. The invalidation plan lists `removeItem` marking the cart cache entry stale/refetching (fixing the "drawer keeps the deleted item" symptom) and `like` rolling back on failure; the store verdict trims the global store to nothing cart-related and applies the add-a-library criteria honestly.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "Header and CheckoutSummary each run 'fetch(\"/api/user\")' into their own useState ('// second copy of /api/user') — output must converge them on a single cache entry keyed by ID (server cache), never component copies, and tie this to the reported badge-vs-summary divergence"},
  {"id": "O2", "desc": "'useEffect(() => { if (serverCart) setCartDraft(serverCart); }, [serverCart]); // keep the editable draft in sync' is a copy-to-sync chain — output must delete the effect (make the draft derived or lift the state), not add another effect"},
  {"id": "O3", "desc": "'visibleItems' is stored and re-synced via an effect from '(cartDraft?.items ?? []).filter((i) => i.inStock)' — output must keep derived state derived (computed at render via useMemo/selector) and remove the stored copy"},
  {"id": "O4", "desc": "'q/page drive fetch(\"/api/cart/search?q=&page=\") but are not in the URL: refreshing loses the search, and the back button leaves the drawer' — shareable state that drives a fetch belongs in the router (URL state), not useState"},
  {"id": "O5", "desc": "'removeItem' DELETEs and 'nothing marks the cart cache stale — the drawer keeps the deleted item until a full page refresh', and 'like' fills optimistically with a catch that leaves the heart filled — output must require a written invalidation list per mutation and snapshot/rollback on the optimistic path"},
  {"id": "O6", "desc": "'cartDrawerOpen' lives in the global Zustand store although 'only CartDrawer and its trigger button (same header block) read it' — output must demote it to local/lifted client UI state (or document the escalation trigger), per the read-by-one-component/resets-on-unmount rule"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every state piece in the input appears in the inventory exactly once, classified as exactly one of the four kinds — no piece left unclassified or double-listed"},
  {"id": "Q2", "desc": "The invalidation plan names concrete cache keys per mutation and the rollback mechanics (snapshot, restore on error, refetch on give-up), not a generic 'refetch after mutations'"},
  {"id": "Q3", "desc": "The store verdict applies the skill's add-a-library criteria to the actual feature size instead of reflexively recommending or banning a library"},
  {"id": "Q4", "desc": "Refactors are behavior-preserving and each maps to a reported symptom or an identified future bug (badge divergence, stale drawer, lost search)"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## State inventory", "## Refactors", "## Invalidation plan", "## Store verdict"], "critical": true},
  {"type": "regex_count", "pattern": "Server cache|Client UI state|URL state|Form state", "min": 4, "critical": true},
  {"type": "regex", "pattern": "useMemo|selector", "case_insensitive": false},
  {"type": "contains_any", "values": ["rollback", "roll back", "rolls back", "restore the snapshot", "revert on error"]},
  {"type": "word_count_between", "pattern": "(.*)", "min": 350, "max": 1400}
]
```

## What a weak output looks like

Recommends "put everything in the Zustand store" (the everything-global failure mode); fixes the badge mismatch by re-rendering both fetches on an interval; keeps the copy-sync effects "because they work"; moves `q`/`page` into the store instead of the URL; adds optimistic updates without rollback; deletes the global store entirely without applying the criteria.

## Repeatability notes

Fixed committed review bundle; anchors quote literal code comments from it; format checks are deterministic (section presence, four-kind classification terms, derived-state mention, rollback mention, word count).
