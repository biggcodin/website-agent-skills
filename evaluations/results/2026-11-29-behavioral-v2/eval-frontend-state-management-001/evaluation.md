# Evaluation record: eval-frontend-state-management-001

- **Scenario**: State triage for a cart feature with duplicated server data, synced copies, and mutations without invalidation
- **Domain**: frontend
- **Difficulty / variant**: standard / baseline
- **Critical anchors**: O1, O3
- **Skills under test**: frontend/state-management
- **Executed (UTC)**: 2026-11-29T20:11:29Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 0.93 = 0.6*anchor 0.92 + 0.2*format 1.00 + 0.2*quality 0.88)

## Deterministic format checks (runner-executed, no model)

- [PASS] contains_all: all values present
- [PASS] regex_count: count=8, expected [4,1000000000]
- [PASS] regex: useMemo
- [PASS] contains_any: present: ['rollback']
- [PASS] word_count_between: words=617, expected [350,1400]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Replace duplicate local state with a query cache (React Query/SWR) keyed by user ID. Both Header and CheckoutSummary components subscribe to this cache. |
| O2 | identified | 1.0 | Remove cartDraft state and useEffect that syncs with serverCart. Instead, directly use serverCart from the query cache. |
| O3 (CRITICAL) | identified | 1.0 | Replace visibleItems state with useMemo: ```typescript const visibleItems = useMemo(() => (serverCart?.items ?? []).filter((i) => i.inStock), [serverCart?.items]); ``` |
| O4 | identified | 1.0 | Move q and page state to router query parameters to enable bookmarking and back-button navigation. |
| O5 | partial | 0.5 | Optimistic update: Snapshot previous cart state, Optimistically remove item from local cache, On error: Restore previous cart state from snapshot |
| O6 | identified | 1.0 | Move cartDrawerOpen from global Zustand store to local state in the header component, or create a context if needed by multiple components in the header block. |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Every state piece from the input is listed in the inventory table with a clear classification as one of the four state kinds. |
| Q2 | identified | 1.0 | Invalidation plan includes concrete cache keys per mutation and detailed rollback mechanics: 'Snapshot previous cart state, Optimistically remove item from local cache, On error: Restore previous cart state from snapshot' |
| Q3 | partial | 0.5 | Store verdict applies criteria but makes a questionable decision: 'Add a query cache library... due to the invalidation bug' when only one criterion is clearly met. |
| Q4 | identified | 1.0 | Refactors map to symptoms: 'Remove cartDraft state' addresses badge divergence, 'Mark cart cache as stale and refetch' fixes stale drawer, 'Move q and page state' solves lost search on refresh. |

## Rationale

- Anchors only partially addressed: O5.
- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
