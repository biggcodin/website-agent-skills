# FAQ page handoff — shipping, returns & subscription

**Page:** cascadiatrail.co/help/shipping-returns (Cascadia Trail Co. — hiking
backpacks and trail accessories)
**From:** Maya Okafor, support lead
**To:** Content team
**Date:** 2026-02-10
**Purpose:** The help page gets steady traffic but never surfaces in voice
or instant answers. Restructure the FAQ before the spring catalog push.

## Support ticket volume, last 90 days (Zendesk export)

| Question as customers actually phrase it | Tickets | Also asked in chat |
|---|---|---|
| How long does shipping take? | 62 | 14 |
| How do I cancel my subscription? | 47 | 22 |
| What is your return window? | 31 | 9 |
| How much does shipping cost? | 28 | 6 |
| Do you ship to Alaska and Hawaii? | 19 | 4 |

Customers copy-paste these phrasings from the chat widget into tickets;
keep their wording when answering.

## CMS note (blocking)

The live page renders all Q&As inside a JS-only accordion
(`AccordionBundle.min.js`). The raw HTML contains empty
`<div class="acc-item">` shells with no question or answer text; the copy
is injected client-side. Crawlers and answer engines currently see an
empty page. Text must be present in raw HTML before or with this rewrite.

## Current FAQ draft (as published)

### Shipping details

At Cascadia Trail Co. we ship every order from our Reno warehouse, which
lets us keep a lean inventory and pass the savings on to you. Our carriers
are chosen annually based on rate cards and delivery performance reviews,
and we are currently between contract cycles with our two regional
partners.

Orders are picked within one business day and handed to the carrier the
same afternoon. Most customers receive their gear in 4–6 business days.
During promotional peaks this window can stretch, and we publish any
delays on the order status page.

### Shipping times and costs

Standard shipping is a flat $7.95 on orders under $75 and free at $75 and
above. Expedited options are shown at checkout with real-time rates. See
also the section above for how long delivery takes.

### Returns policy

Our return policy exists because fit is personal: a pack that carries 35
pounds comfortably for one hiker may chafe for another. We ask that gear
come back unused so it can find a second home. Gear bought on
cascadiatrail.co can be returned within 30 days of delivery for a full
refund to the original payment method.

### Subscription management

Trail Box subscribers are billed on the anniversary of their first box. As
mentioned above, carrier handoffs affect every shipment the same way. To
terminate your plan, open the account portal and use the membership
controls; your box keeps shipping until the end of the paid cycle.

---

Maya's note: the subscription section reads like contract language. In
chat, customers literally type "cancel my subscription" — three of them
used that exact phrase last week. Please keep answers short and direct:
the longest paragraph on the page today is 90 words and answers nothing
up front.
