# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:11:29Z_

---

## State inventory

| State piece | Kind | Current placement | Correct placement | Trigger/reason |
|-------------|------|------------------|-------------------|---------------|
| User data | Server cache | Local state in Header and CheckoutSummary | Query cache keyed by user ID | Two components duplicate server data |
| Cart data | Server cache | Local state in CheckoutSummary | Query cache keyed by cart ID | Entity shared across components |
| Cart draft | Client UI state | Local state in CheckoutSummary | Derived state from server cart | Copy-sync effect creates duplicate source |
| Visible items | Client UI state | Local state in CheckoutSummary | Derived state via useMemo | Computed from cart draft, not stored |
| Query (q) | URL state | Local state in CheckoutSummary | Router query params | Should be shareable/bookmarkable |
| Page | URL state | Local state in CheckoutSummary | Router query params | Should be shareable/bookmarkable |
| Liked IDs | Client UI state | Local state in CartList | Local state in CartList | Single component, no sharing needed |
| Cart drawer open | Client UI state | Global Zustand store | Local state or context | Only used in header block, limited scope |

## Refactors

1. **User data**: Replace duplicate local state with a query cache (React Query/SWR) keyed by user ID. Both Header and CheckoutSummary components subscribe to this cache.

2. **Cart data**: Replace local state in CheckoutSummary with a query cache keyed by cart ID. Any component needing cart data should subscribe to this cache.

3. **Cart draft**: Remove cartDraft state and useEffect that syncs with serverCart. Instead, directly use serverCart from the query cache.

4. **Visible items**: Replace visibleItems state with useMemo:
   ```typescript
   const visibleItems = useMemo(() => 
     (serverCart?.items ?? []).filter((i) => i.inStock), 
     [serverCart?.items]
   );
   ```

5. **Query and Page**: Move q and page state to router query parameters to enable bookmarking and back-button navigation.

6. **Cart drawer state**: Move cartDrawerOpen from global Zustand store to local state in the header component, or create a context if needed by multiple components in the header block.

## Invalidation plan

1. **like mutation**:
   - Cache keys to invalidate: None (like operation doesn't affect cart data)
   - Refresh strategy: Local optimistic update only
   - Rollback: If the API call fails, the optimistic update remains (as per current behavior, though ideally should revert)

2. **removeItem mutation**:
   - Cache keys to invalidate: Cart cache (keyed by cart ID)
   - Refresh strategy: Mark cart cache as stale and refetch
   - Optimistic update: 
     - Snapshot previous cart state
     - Optimistically remove item from local cache
     - On error: Restore previous cart state from snapshot
     - On give-up: Refetch cart data

3. **Future cart mutations** (add item, update quantity, etc.):
   - Cache keys to invalidate: Cart cache (keyed by cart ID)
   - Refresh strategy: Mark cart cache as stale and refetch
   - Optimistic update: Apply changes locally, rollback on error

## Store verdict

The global Zustand store (`cartUiStore`) should be trimmed. After refactoring, it only contains `cartDrawerOpen` which is used exclusively by components in the header block. This state can be moved to local state within the header component or a narrowly-scoped context.

**Store library criteria evaluation**:
- > 10 connected components share server data: Not met in this feature
- Manual invalidation has already caused a bug: Yes (the deleted item issue shows invalidation problems)
- Offline/optimistic UX needed: Partially (the like operation has optimistic updates but no proper rollback)

**Decision**: Add a query cache library (React Query/SWR) for server data due to the invalidation bug, but remove the global UI state store. The query library will handle server data caching, invalidation, and optimistic updates properly.
