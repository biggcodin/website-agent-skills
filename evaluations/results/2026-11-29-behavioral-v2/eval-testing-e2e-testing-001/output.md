# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:40:43Z_

---

## Defects found

| Line | Defect | Skill rule broken |
|------|--------|-------------------|
| 6 | Using a shared team account (qa-bot@shop.example) for all tests | Rule violation: "Set up data explicitly. Create test data through the API or a seeding script — not by clicking through the UI. Names unique per run so parallel runs never collide." |
| 8-13 | Creating test user by clicking through signup UI | Rule violation: "Set up data explicitly. Create test data through the API or a seeding script — not by clicking through the UI." |
| 15 | Using a CSS selector (#email-input-3) | Rule violation: "Choose selectors by stability priority: 1. Accessible role + name, 2. Label or placeholder association, 3. data-testid attribute, 4. Text content — last resort. Never use generated CSS/XPath paths or nth-child chains." |
| 19 | Using arbitrary sleep (waitForTimeout 3000) | Rule violation: "Wait for state, never for time. Replace every arbitrary sleep with a condition." |
| 21 | Using nth-child selector (div:nth-child(4)) | Rule violation: "Never use generated CSS/XPath paths or nth-child chains." |
| 24 | Using arbitrary sleep (waitForTimeout 3000) | Rule violation: "Wait for state, never for time. Replace every arbitrary sleep with a condition." |
| 25-26 | Using a complex CSS selector (div.cart > div:nth-child(3) > button) | Rule violation: "Choose selectors by stability priority: Never use generated CSS/XPath paths or nth-child chains." |
| 28 | Asserting on element that might be in transition state | Rule violation: "Is the assertion made on state that transitions (loading → loaded)?" |
| 30 | Comment about relying on nightly admin sweep for cleanup | Rule violation: "Isolate rather than clean up. Prefer per-run isolation (fresh user, fresh namespace) over teardown scripts that fail mid-run and leave garbage behind." |
| 41 | Suite duration exceeds 10 minutes | Rule violation: "Suite finishes < 10 minutes in CI" |
| 45 | Only running tests in Chromium | Rule violation: "Decide the browser matrix from analytics, not ambition." |

## Fixed test

```typescript
import { test, expect } from '@playwright/test';

// playwright.config.ts (relevant lines):
//   retries: 2,
//   workers: 2,
//   fullyParallel: false,
//   use: { baseURL: 'https://staging.shop.example' }

const API_BASE_URL = 'https://staging.shop.example/api/v1';

test('guest can checkout with coupon', async ({ page, request }) => {
  // ---- create unique test user via API ----
  const runId = new Date().getTime();
  const userEmail = `user-${runId}@test.example`;
  const userPassword = `Password-${runId}!`;
  
  await request.post(`${API_BASE_URL}/signup`, {
    data: {
      email: userEmail,
      password: userPassword,
      name: `Test User ${runId}`
    }
  });
  
  // ---- add item to cart ----
  await page.goto('/p/learn-javascript');
  await page.getByRole('button', { name: 'Add to cart' }).click();
  await expect(page.getByRole('button', { name: 'View cart' })).toBeVisible();
  await expect(page.getByRole('link', { name: '1 item in cart' })).toBeVisible();

  // ---- apply coupon ----
  await page.getByRole('link', { name: 'View cart' }).click();
  await page.getByRole('textbox', { name: 'Coupon code' }).fill('WELCOME10');
  await page.getByRole('button', { name: 'Apply coupon' }).click();
  await expect(page.getByText('Coupon applied')).toBeVisible();
  
  // ---- assert the discounted total after it stabilizes ----
  await expect(page.getByText('$144.00')).toBeVisible();
  const total = await page.getByRole('status', { name: 'Order total' }).textContent();
  expect(total).toBe('$144.00');

  // ---- checkout ----
  await page.getByRole('button', { name: 'Checkout' }).click();
  await expect(page.getByRole('heading', { name: 'Order confirmation' })).toBeVisible();
  await expect(page.getByText('Thank you for your order')).toBeVisible();
});
```

## Flake diagnosis

- [ ] Re-run the failed test alone — does it pass?  
  **Confirmed**: The test passes when run alone (10/10 locally). This indicates a dependency on other tests or environment state.

- [ ] Re-run the whole suite — does it pass in the same environment?  
  **Confirmed**: The test fails when run as part of the full suite, indicating interference from parallel tests.

- [ ] Is the assertion made on state that transitions (loading → loaded)?  
  **Confirmed**: The assertion `expect(total).toBe('$144.00')` is made on an element that shows "Calculating…" before displaying the total, causing flakiness.

- [ ] Did another test this run create the same record or name?  
  **Confirmed**: All tests use the same shared account (qa-bot@shop.example), causing data collisions in parallel runs.

- [ ] Does the failure correlate with slow CI runners (timing)?  
  **Confirmed**: The 41-minute suite duration suggests slow execution, contributing to timing-related flakes.

**Confirmed cause**: The test is flaky due to a combination of using a shared account across parallel runs (data collisions), making assertions on transitioning state ("Calculating…" vs "$144.00"), and running with too many workers in a shared environment.

## Retry and browser policy

**Retry setting**: Reduce from 5 to 2 retries with justification: The current high retry count (5) masks the underlying issues rather than fixing them. With the corrected test using unique per-run data and proper waits, the retry count can be safely reduced while still catching genuine transient issues.

**Quarantine rule**: If any test remains flaky after applying these fixes, quarantine it with an assigned owner and a due date within one sprint. The owner must investigate and fix the root cause, not just increase retries.

**Browser matrix**:
- **Tier 1** (run on every PR): Chrome (62%), Safari (21%)
  - These cover 83% of real users and should be run on every PR
  - Include one mobile smoke test on Safari mobile (26% of sessions, 71% checkout completion)
  
- **Tier 2** (nightly runs): Edge (9%), Firefox (5%)
  - These cover the remaining significant browser share
  - Run nightly to catch browser-specific issues without blocking PRs

**Parallel execution**: Reduce workers from 4 to 2 and set fullyParallel to false to avoid environment collisions. The suite should complete well under 10 minutes with these optimizations.
