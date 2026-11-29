import { test, expect } from '@playwright/test';

// playwright.config.ts (relevant lines):
//   retries: 5,
//   workers: 4,
//   fullyParallel: true,
// QA decision 2024-04-30: retries raised to 5 after "too much red CI".

// qa-bot@shop.example is the shared team account used by every e2e test.
const QA_EMAIL = 'qa-bot@shop.example';
const QA_PASSWORD = 'Qa-Bot-2024!';

test('guest can checkout with coupon', async ({ page }) => {
  // ---- create the test user by clicking through the signup UI ----
  await page.goto('https://staging.shop.example/signup');
  await page.fill('#email-input-3', QA_EMAIL);
  await page.fill('#password-input-3', QA_PASSWORD);
  await page.click('div.signup-form > div:nth-child(4) > button');
  await page.waitForTimeout(3000); // wait for signup to settle

  // ---- add item to cart ----
  await page.goto('https://staging.shop.example/p/learn-javascript');
  await page.getByRole('button', { name: 'Add to cart' }).click();
  await page.waitForTimeout(3000); // give the cart time to update

  // ---- apply coupon ----
  await page.locator('div.cart > div:nth-child(3) > button').click();

  // ---- assert the discounted total ----
  const total = await page.locator('.cart-total').textContent();
  expect(total).toBe('$144.00');

  // ---- checkout ----
  await page.getByRole('button', { name: 'Checkout' }).click();
  await expect(page.locator('.order-confirmation')).toBeVisible();

  // cleanup: the nightly admin sweep deletes leftover qa-bot users
});
