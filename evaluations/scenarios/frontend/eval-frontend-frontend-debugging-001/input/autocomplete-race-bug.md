# BUG-4107 — Search suggestions sometimes show results for a previous query

**Reporter:** Dana W. (support escalation from a power user)
**Component:** `SearchBox` (catalog header autocomplete)
**Severity:** P2 — intermittent, a few reports per day
**Environment:** production; more reports from users on slow connections

## What happens

While typing quickly in the catalog search box, the suggestion list
sometimes shows suggestions for an earlier (shorter) prefix of the query
and keeps them on screen. Typing one more character "fixes" it. No console
errors are produced.

## Reproduction status

Only reproducible with network throttling. Dana: "I set the devtools
throttle to Slow 3G and typed 'shoes' at normal speed — after the list
settled it showed results for 'sh'. Without throttling I cannot trigger
it."

## Network capture (devtools, one repro)

| # | Request                 | Started      | Completed    | Duration |
|---|-------------------------|--------------|--------------|----------|
| 1 | GET /api/search?q=sh    | 14:32:05.201 | 14:32:07.305 | 2,104 ms |
| 2 | GET /api/search?q=shoe  | 14:32:05.612 | 14:32:06.224 |   612 ms |
| 3 | GET /api/search?q=shoes | 14:32:05.988 | 14:32:06.376 |   388 ms |

Response bodies (each verified correct for its own query):

- #1 → `["shark fins", "shift knobs", "shelving"]`
- #2 → `["shoes men", "shoes women", "shoe racks"]`
- #3 → `["shoes men", "shoes women", "shoes kids", "shoe care"]`

Final rendered list on screen after 14:32:07.305: `["shark fins",
"shift knobs", "shelving"]` — i.e. response #1's body, while the input
value was "shoes". Request #1 completed LAST and its response won.

## Console / React devtools at the moment of the wrong list

- Console: no errors, no warnings.
- React devtools: `SearchBox` props `query: "shoes"`, state
  `results: ["shark fins", "shift knobs", "shelving"]`.

## Code (current)

```tsx
// src/components/SearchBox.tsx (excerpt)
useEffect(() => {
  if (query.length < 2) return;
  fetch(`/api/search?q=${encodeURIComponent(query)}`)
    .then((res) => res.json())
    .then((data) => setResults(data));
  // no AbortController, no request token
}, [query]);
```

## Reporter's suggested fix

"Debounce harder — bump the debounce to 800 ms and this window mostly
disappears. Ship that and we can close the ticket."
