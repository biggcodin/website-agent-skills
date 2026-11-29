# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:34:03Z_

---

## Question audit

| Ticket question | Draft section | Status | New heading |
|---|---|---|---|
| How long does shipping take? | Shipping details | rewrite | ### How long does shipping take? |
| How do I cancel my subscription? | Subscription management | rewrite | ### How do I cancel my subscription? |
| What is your return window? | Returns policy | rewrite | ### What is your return window? |
| How much does shipping cost? | Shipping times and costs | split | ### How much does shipping cost? |
| Do you ship to Alaska and Hawaii? | Not explicitly addressed | new | ### Do you ship to Alaska and Hawaii? |

## FAQ content blocks

### How long does shipping take?
Standard shipping takes 4-6 business days from order confirmation to delivery. Orders are picked within one business day and handed to the carrier the same afternoon. During promotional peaks, this window may extend, with any delays published on the order status page.
- Most customers receive their gear in the standard timeframe
- Delivery times may vary during high-volume periods

### How do I cancel my subscription?
To cancel your subscription, open your account portal and use the membership controls. Your Trail Box will continue shipping until the end of your current paid cycle, with billing occurring on the anniversary of your first box.
- Cancellation takes effect immediately in the system
- No partial refunds for boxes already in the shipping queue

### What is your return window?
You can return gear purchased on cascadiatrail.co within 30 days of delivery for a full refund to the original payment method. Items must be unused to qualify for return so they can find a second home with another hiker.
- Returns must be in their original condition
- Refunds process within 5-7 business days after receipt

### How much does shipping cost?
Standard shipping is a flat $7.95 on orders under $75. Orders of $75 and above qualify for free standard shipping. Expedited shipping options are available at checkout with real-time rates displayed.
- Shipping costs are calculated at checkout before purchase
- International shipping rates vary by destination

### Do you ship to Alaska and Hawaii?
Yes, we ship to Alaska and Hawaii with additional shipping charges applied. These rates are calculated at checkout based on your specific location and package weight. Delivery times may extend beyond standard shipping windows for these locations.
- Remote areas may have extended delivery times
- Contact customer service for specific shipping quotes to these regions

## Publishing notes

- The current CMS renders all Q&As inside a JS-only accordion that creates empty HTML shells with no visible content to crawlers. This requires technical implementation changes to render FAQ content in raw HTML before publishing.
- FAQPage structured data should be added via aeo-structured-data once the accordion visibility issue is resolved, as answer engines can only extract content visible in the page source.
- The subscription answer requires legal review to ensure compliance with subscription cancellation policies before publishing.
- The Alaska and Hawaii shipping answer needs specific rate confirmation from the shipping team to provide accurate pricing information.
