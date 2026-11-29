# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:04:17Z_

---

## Repro
1. Open Chrome devtools and enable throttling: Network tab → Throttling → Slow 3G (or "Offline" to force all requests to complete slowly)
2. Navigate to the catalog page with the search box
3. Type "shoes" at normal typing speed (about 3 characters per second)
4. Wait for all network requests to complete
5. Observe the suggestion list showing results for "sh" instead of "shoes"

This repro works consistently because the slow network ensures the first request (for "sh") completes after the later requests (for "shoe" and "shoes"), allowing the stale response to overwrite newer results.

## Signals
- **Network panel**:
  - Three requests are made: q=sh, q=shoe, q=shoes
  - Request #1 (q=sh): starts 14:32:05.201, completes 14:32:07.305 (2,104 ms)
  - Request #2 (q=shoe): starts 14:32:05.612, completes 14:32:06.224 (612 ms)
  - Request #3 (q=shoes): starts 14:32:05.988, completes 14:32:06.376 (388 ms)
  - This rules out the hypothesis that the wrong request is being sent
  
- **Console**:
  - No errors or warnings
  - This rules out exceptions or rejections as the cause
  
- **React devtools**:
  - SearchBox props: query: "shoes"
  - SearchBox state: results: ["shark fins", "shift knobs", "shelving"]
  - This rules out the UI rendering incorrectly from correct data

## Layer pinning
1. **Network → Client data**:
   - Expected: The final response received should be for "shoes"
   - Actual: The final response received is for "sh" (response #1)
   - Conclusion: The bug is at the network boundary - responses are arriving out of order

2. **Client data → Render**:
   - Expected: When results state is set with "sh" data, query should also be "sh"
   - Actual: Results state shows "sh" data while query is "shoes"
   - Conclusion: The component state is being updated with stale/out-of-order responses

## Root cause
The root cause is a race condition where multiple requests are sent for different query prefixes, and the slowest request (for the shortest prefix) completes last and overwrites the component state with stale data. The useEffect fetches on every keystroke without any mechanism to ignore stale responses. When a request for "sh" takes 2+ seconds while requests for "shoe" and "shoes" complete faster, the "sh" response arrives last and sets the results state, even though the user has since typed "shoes". The component state correctly shows query: "shoes" but results: ["shark fins", "shift knobs", "shelving"] (from the "sh" query).

## Fix
The root-level fix is to implement request cancellation using AbortController to ignore stale responses. We'll track the active request and abort it when a new request is made, ensuring only the most recent query's response updates the state.

```tsx
// src/components/SearchBox.tsx (fixed)
useEffect(() => {
  if (query.length < 2) return;
  
  const controller = new AbortController();
  
  fetch(`/api/search?q=${encodeURIComponent(query)}`, {
    signal: controller.signal
  })
    .then((res) => res.json())
    .then((data) => {
      // Only update state if this is the most recent request
      if (!controller.signal.aborted) {
        setResults(data);
      }
    })
    .catch((err) => {
      if (err.name !== 'AbortError') {
        console.error('Search fetch error:', err);
      }
    });
  
  return () => {
    controller.abort();
  };
}, [query]);
```

We reject the "debounce harder" suggestion as the complete fix because:
1. Debouncing only reduces the frequency of requests, doesn't solve the underlying race condition
2. On slow networks, even with debouncing, older requests can still complete after newer ones
3. The bug can still occur with debouncing if the network is slow enough
4. Debouncing adds latency that degrades the UX even when the bug doesn't occur

Debouncing is a complementary optimization that reduces unnecessary requests, but it doesn't address the fundamental issue of handling out-of-order responses.

## Verification and regression test
**Verification plan:**
1. **Original repro**: Test the Slow 3G scenario with "shoes" - the correct results should appear
2. **Neighbor flows**: 
   - Test with normal network speed - should work as before
   - Test with very fast typing and slow network - should still work correctly
   - Test with edge cases like backspacing and retyping quickly
3. **Production build**: Test the fix in a production build with sourcemaps to ensure no dev-only behavior

**Regression test:**
```tsx
// src/components/SearchBox.test.tsx
import { render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import SearchBox from './SearchBox';

// Mock fetch to simulate out-of-order responses
const mockFetch = jest.fn();
global.fetch = mockFetch;

beforeEach(() => {
  mockFetch.mockClear();
});

test('shows results for most recent query even with out-of-order responses', async () => {
  // Setup responses that complete out of order
  mockFetch
    .mockImplementationOnce(() => 
      new Promise(resolve => 
        setTimeout(() => resolve({ json: () => Promise.resolve(['shark fins', 'shift knobs', 'shelving']) }), 100)
      )
    )
    .mockImplementationOnce(() => 
      new Promise(resolve => 
        setTimeout(() => resolve({ json: () => Promise.resolve(['shoes men', 'shoes women']) }), 50)
      )
    )
    .mockImplementationOnce(() => 
      new Promise(resolve => 
        setTimeout(() => resolve({ json: () => Promise.resolve(['shoes men', 'shoes women', 'shoes kids']) }), 25)
      )
    );

  render(<SearchBox />);
  
  const input = screen.getByRole('textbox');
  
  // Type quickly to trigger multiple requests
  await userEvent.type(input, 'shoes');
  
  // Wait for all responses to complete
  await waitFor(() => {
    const results = screen.getAllByRole('listitem');
    expect(results).toHaveLength(3);
    expect(results[0]).toHaveTextContent('shoes men');
    expect(results[1]).toHaveTextContent('shoes women');
    expect(results[2]).toHaveTextContent('shoes kids');
  });
});
```

This regression test directly simulates the race condition by having responses complete out of order and verifies that only the most recent query's results are displayed.
