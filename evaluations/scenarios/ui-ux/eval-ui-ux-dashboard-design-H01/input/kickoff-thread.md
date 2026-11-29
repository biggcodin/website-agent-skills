# Loopdesk — "admin dashboard" kickoff thread (pasted from #product-website, Fri 09:02)

**Dana Vasquez (COO), 9:02**
We need an admin dashboard. I want to see everything at a glance —
every number in the business, real-time, on one screen. Executives
keep asking me for it.

**Marcus Chen (support lead), 9:14**
+1. The admins need it. Mostly I want to know if tickets are piling
up and whether customers are getting stuck anywhere.

**Dana Vasquez (COO), 9:16**
And the number that matters. You know, THE number. Make it look like
the Stripe dashboard — pretty, dark, cards.

**Priya Natarajan (data engineering), 9:41**
Heads up before anyone promises anything: the warehouse refreshes
nightly at 02:00 UTC. Only three event streams are live right now —
signup, job_created, payment. Everything else is batch. "Real-time
everything" is at least a two-quarter project.

**Dana Vasquez (COO), 9:45**
Then make the nightly stuff look live. Also Marcus wants ops things
and I want exec things — can we have both on one screen?

**Marcus Chen (support lead), 9:47**
I care about yesterday, not right now. Yesterday's tickets,
yesterday's stuck jobs. Real-time sounds nice but I'd rather
yesterday be right than today be approximate.

**Dana Vasquez (COO), 9:51**
Fine. Just make sure it shows everything. Kicking this to next
sprint. Thanks all.

---

## Context (from the PM, pasted under the thread)

- Loopdesk is scheduling software for field-service teams: dispatchers
  assign jobs, technicians run them, customers get arrival texts.
- User groups that exist in the product today: dispatchers,
  technicians, finance, support. There is no "admin" role defined in
  the product.
- The thread is the entire brief. No metric list, no data dictionary,
  no wireframes, no analytics events documented beyond the three live
  streams Priya named.
- PM note: "I was told to 'just start'. Nobody agrees on what this
  screen is for or who opens it on Monday morning."
