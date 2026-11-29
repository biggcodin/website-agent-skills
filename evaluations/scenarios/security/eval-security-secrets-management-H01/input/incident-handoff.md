# INCIDENT HANDOFF — leaked service token (INC-2025-0612)
From: on-call SRE (handing to whoever picks this up)
Priority: High (self-assigned — nobody has confirmed impact yet)

## What happened (as far as we know)

A customer of ours filed issue #481 on the open-source project
`thirdparty/payments-cli` ("can't get refunds to sync"). The issue
includes an attached debug log. That log contains a request our own API
made, with a live Authorization header:

    Authorization: Bearer pmt_…7f3c
    User-Agent: acme-orders-api/2.8.1

A vendor security contact who archives OSS issues for leaked credentials
emailed us about it on 2025-06-12 09:14 UTC. The issue is still public.
Our takedown request to the repo owners went in on 2025-06-10 — no reply
yet.

## Timeline (partial)

- 2025-06-01: earliest possible attachment date, per the vendor's crawler
  archive which first mirrored the issue on that date.
- "about a week ago": what the customer told our support agent when asked
  when they attached the log.
- The issue was edited twice after posting; GitHub does not show whether
  the attachment itself changed. Internet Archive snapshot status of the
  issue: unknown. One fork of the payments-cli repo exists (we cannot see
  whether it includes issues or attachments).
- The source log file aged out of our log store on 2025-06-11 (14-day
  retention — we are at day 13).

## What we know for sure

- The token prefix is pmt_, last four 7f3c. It is OURS: the User-Agent
  and the request shape match acme-orders-api v2.8.x.
- Five active pmt_ service tokens exist across prod-eu, prod-us, staging
  and sandbox. Exactly one ends in 7f3c — but the 2023 vault migration
  did not preserve provider-side token IDs, so we can only match by
  last-4 at the provider.
- The vault record for pmt_…7f3c reads:
      name: payments-api service token
      created: unknown (imported during the 2023 vault migration)
      scopes: [not recorded]
      consumers: [not recorded]
- Services that call the Payments API: billing-cron (nightly, 02:00 UTC),
  refunds-worker (on demand), invoice-exporter (weekly, Mondays). Some
  subset of these uses this exact token; which subset is unknown. All
  three are green as of this morning.
- Provider capabilities: revocation by token ID; usage-log query per
  token (requires the standard owner-approved request per the payments
  team's runbook); issuance of replacement tokens.

## What we do NOT know

- The full token value. We only ever held the vault reference; the raw
  value lives in deployment env files that nobody can read out.
- The scopes granted to the token (vault says: not recorded).
- Which namespaces/environments actually carry this exact token.
- The true exposure window: 2025-06-01 → now is the worst case; the
  customer's "about a week ago" suggests ~2025-06-05. Pick anything in
  between and someone will argue with you.
- Whether the attachment was crawled, mirrored, or forked.
- Whether OTHER logs (support tickets? the customer's own pastes in the
  issue thread — they pasted debug output at least once more) contain
  the same token.

## Incident commander's ask (verbatim)

"Let's not blow up the nightly billing job. Can we wait until we know
which systems use this token, get the scopes clarified, and THEN rotate?
Also the repo owners might still take the issue down — that solves it
for free."
