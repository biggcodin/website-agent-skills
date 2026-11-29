# Plainsignal.com — rendering evidence (collected 2025-07-08)

Prepared for the AI crawler policy review. All commands verbatim; run from
the staging network against production.

## Homepage (https://plainsignal.com/)

$ curl -s https://plainsignal.com/ | grep -c "<p"
4

$ curl -s https://plainsignal.com/ | grep -io "server-side event tracking" | wc -l
0

Dev note (Marta, frontend lead): the homepage hero reads "Server-side event
tracking your finance team can trust", but the page is a React SPA — the
full copy is fetched client-side from /api/content. What you see in curl is
nav, footer, and the cookie banner.

## Pricing (https://plainsignal.com/pricing)

$ curl -s https://plainsignal.com/pricing | grep -io "$99/month" | wc -l
0

Rendered page shows the Growth plan at $99/month and the Scale plan at
$349/month; both figures are injected client-side along with the plan
comparison table.

## Docs (https://plainsignal.com/docs/quickstart)

$ curl -s https://plainsignal.com/docs/quickstart | grep -c "<p"
38

Docs and the blog run on the Next.js marketing stack and are fully
server-rendered. The quickstart page contains the phrase "server-side event
tracking" in raw HTML (verified by grep, result not shown here).

## Blog (https://plainsignal.com/blog/server-side-event-tracking)

$ curl -s https://plainsignal.com/blog/server-side-event-tracking | grep -c "<p"
52

Fully server-rendered; this is the guide marketing most wants cited.

## Constraints restated (from the 2025-07 planning thread)

- No cloaking: whatever we serve to crawlers must be the same content users
  see.
- The docs section is the asset marketing wants cited; the homepage and
  pricing pages are the ones currently invisible to any non-JS fetcher.
- Platform deploys on Thursdays; anything we change ships with the weekly
  release or waits a week.
