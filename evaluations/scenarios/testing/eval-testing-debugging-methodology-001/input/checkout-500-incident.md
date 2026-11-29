# BUG-2201 — POST /checkout returns 500 for checkouts using promo WELCOME15

| Field | Value |
|---|---|
| Reported | 2024-05-13 20:40 UTC (PagerDuty alert `checkout-5xx-rate`) |
| Severity | S2 — checkout broken for a subset of users |
| Component | checkout-api 2.21.0 (deployed 2024-05-06) |
| Environment | production, all regions |

## Symptom

`POST /checkout` returns HTTP 500 with body `{"error": "internal_error"}`.

- 312 failed checkout requests between 2024-05-13 09:41 and 20:11 UTC —
  0.4% of all checkout attempts in that window (78,900 attempts).
- Every failed request carried promo code `WELCOME15`.
- Checkouts with promo `SAVE10`, other codes, or no code succeeded all day.

## Timeline (all 2024-05-13, UTC)

| Time | Event |
|---|---|
| 09:14 | Marketing disables promo `WELCOME15` in the admin panel (`promos.active = FALSE`) |
| 09:41 | First checkout 500 using `WELCOME15` |
| 20:11 | Mitigation: `WELCOME15` re-enabled; error rate drops to zero immediately — no deploy, no code change |

## Stack trace (representative)

```
2024-05-13 09:41:22.411 UTC checkout-api[7741] ERROR — 500 on POST /checkout corr_id=9f2c-8a11
java.lang.NullPointerException: promo 'WELCOME15' resolved to null
    at com.shop.pay.DiscountService.lookup(DiscountService.java:214)
    at com.shop.pay.CheckoutController.applyDiscount(CheckoutController.java:88)
```

## Code

`DiscountService.java` lines 206-216:

```java
// loads the promo row; the query filters on active = TRUE
PromoRow lookupRow = promoRepo.findActiveByCode(code);  // null when the promo is disabled
return lookupRow.getPercent();                          // line 214 — NPE site
```

`CheckoutController.java` line 88 calls `discountService.lookup(code)`
and uses the result as the discount percent for the order.

## Cart-entry validation

The cart page validates promo codes against `promo_whitelist.json`, a
static file bundled with the SPA at build time. The file still lists
`WELCOME15`. Server-side changes to the `promos` table do not propagate
to this file; it is regenerated only on a frontend release.

## Impact

Mean cart value of the failed attempts: $132. Estimated abandoned cart
value: ~$41,000. Support tickets opened in the window: 47.

## Comment thread

- **dario (payments), 21:02** — Cheapest fix: in applyDiscount, skip the
  discount when lookup returns null and return 200. One-line change,
  ships tomorrow.
- **priya (QA), 21:15** — no test covers disabling an active promo; the
  promo suite only covers applying valid codes.
- **lee (eng lead), 21:30** — Before anyone codes: write this up
  properly. Root cause, not the quick patch. I want the five-whys and
  the regression test in the ticket.
