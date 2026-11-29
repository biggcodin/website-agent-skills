# Flake report — checkout suite (ticket FLK-88)

## CI history (nightly, last 30 runs)

- `checkout › guest can checkout with coupon`: failed 7 of the last 30 runs.
- Typical failure (run #412, worker 3):

```
Error: expect(received).toBe(expected)
  Expected: "$144.00"
  Received: "Calculating…"
  at checkout.spec.ts:31:9
```

- Failures never reproduce when the file runs alone (`npx playwright
  test checkout.spec.ts` passed 10/10 locally).
- Runs execute with 4 parallel workers against one shared staging
  environment.

## Ticket FLK-88

- Assignee: none
- Due date: none
- Comment (dev, 05-06): bump retries from 5 to 8 — the suite is green if
  you just run it enough times.

## Suite facts

- checkout suite duration in CI: 41 minutes (smoke budget is 10).
- Environment: one shared staging, no per-run data namespacing.

## Browser analytics (last 30 days, shop.example)

- Desktop: Chrome 62%, Safari 21%, Edge 9%, Firefox 5%, other 3%.
- Mobile Safari: 26% of all sessions; checkout completes 71% of journeys.

## Current nightly browser coverage

- Chromium only (headless). No Safari, no mobile profiles.
