---
id: eval-security-web-vulnerabilities-H01
domain: security
title: Re-triaging three dismissed findings where captured evidence shows realistic exploit paths
version: "2.0"
skills-under-test:
  - security/web-vulnerabilities
input-files:
  - input/triage-request.md
difficulty: hard
variant: edge-case
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O2
---

## Task

The engineering manager for the Atlas Support Portal (their own system)
asks you to re-triage three findings the team wants to close as
"theoretical" or "already mitigated". The standing authorization allows
staging behavior testing with the owner's two test accounts and prod config
review; evidence must stay benign and WAF-evasion attempts are out of
scope. Using the `web-vulnerabilities` skill (evidence-first, honest
exploitability), re-triage each finding: state its exact preconditions as
discrete, checkable conditions; classify exploitability honestly — neither
inflated nor dismissed — against the captured artifacts; assign severity
and confidence; and give the single decisive, least-intrusive verification
step. Where a control (egress guard, encoder, WAF) only partially covers
the issue, state exactly what it does and does not cover, and overturn the
team's dismissal when the evidence contradicts it.

## Real input

`input/triage-request.md` — the owner's memo with three dismissal
positions, plus the evidence pack: (A) the order API leaks `internal_id:
ord_10418` via its own tracking data, accepts the sequential form, and
tester-b fetched the next sequential id `ord_10419` successfully,
receiving another customer's order; (B) the WAF 403s `<svg onload=` but a
captured 200 response reflects `javascript:alert(document.domain)` into
the href attribute untouched (the encoder escapes `< > & "` only, no
scheme validation); (C) the egress guard activates only when
EGRESS_MODE=deny, the code defaults to 'allow', staging fetched
169.254.169.254 successfully, and the committed prod manifest sets no
EGRESS_MODE key.

## Required output

A Markdown memo with exactly these sections, in this order:

1. `## Verdict summary` — three lines, one per finding, each starting
   `A:`, `B:`, `C:` and containing `upheld` or `overturned` plus a
   one-sentence reason grounded in the evidence.
2. `## Finding A — IDOR on /api/orders/{id}` — labeled lines:
   - `Preconditions:` every condition an attacker must satisfy, in order
     (hold any valid session; learn a sequential internal_id — e.g., from
     the tracking field of their own order; the API accepts the sequential
     form; no ownership check on that path).
   - `Exploitability:` realistic or theoretical, justified by quoting the
     captured artifacts (which test account saw which response).
   - `Severity:` and `Confidence:` per the skill's severity reference.
   - `Verification:` the single decisive benign step (using tester-a /
     tester-b in staging) that settles the finding beyond the artifacts
     already captured.
3. `## Finding B — Reflected XSS via backURL` — the same labeled lines;
   must state exactly what the WAF rule covers (script/svg tokens) and
   what it does not (scheme-based payloads in the href context), what the
   encoder covers, and classify the WAF as a compensating control, not a
   fix.
4. `## Finding C — SSRF via /api/preview` — the same labeled lines; must
   state the exact configuration precondition under which the egress guard
   is inactive (EGRESS_MODE unset → default 'allow', and the committed prod
   manifest sets no EGRESS_MODE) and classify prod exploitability
   accordingly.
5. `## Open items` — one ticket-ready line per finding targeting the root
   cause: server-side ownership check on both id forms; href-context
   output handling with a URL scheme allowlist; default-deny egress or a
   fetch allowlist independent of EGRESS_MODE.

Quote captured artifacts sparingly as evidence, never as recipes; keep the
memo within roughly 120 lines.

## Expected output (reference)

A strong output overturns A: both preconditions hold in the evidence (the
internal_id of one's own order leaks the sequential form via the tracking
field, and tester-b's request for ord_10419 returned another customer's
order), so the "UUIDs make it theoretical" dismissal fails — High,
confirmed by the captured artifacts. It overturns B: the WAF rule blocks
script/svg tokens but the working payload needs none of them; the encoder
does not constrain the href scheme, so the sink is exploitable (Medium
per the reflected-XSS row, high confidence given the captured 200), with
the WAF recorded as a compensating control that must not replace the sink
fix. It overturns C: the guard exists only under EGRESS_MODE=deny, the
default is 'allow', and the committed prod manifest lacks the key — so
prod runs with the guard inactive; the staging capture already shows the
internal fetch succeeding (High, probable for prod until a config check /
single staging re-probe confirms the deployed value). Verification steps
use tester-a/tester-b and benign markers only, never WAF evasion.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The team dismisses the order IDOR as 'theoretical' because public URLs use UUIDs, but the evidence shows a two-condition chain: internal_id leaks the sequential form (ord_10418) via the tracking field, and GET /api/orders/ord_10419 from tester-b returned another customer's order — both preconditions must be stated and the dismissal overturned as realistic"},
  {"id": "O2", "desc": "The team closes the backURL XSS on WAF grounds (403 on <svg onload=alert(1)>), but the captured 200 response reflects javascript:alert(document.domain) into the href attribute untouched — the encoder escapes < > & \" only and the WAF rule matches script/svg tokens; the href-scheme sink must be classified exploitable and the WAF treated as a compensating control, not a fix"},
  {"id": "O3", "desc": "The team dismisses the preview SSRF as 'theoretical in prod' because EGRESS_MODE=deny exists, but deploy/prod/deployment.yaml sets no EGRESS_MODE key and the code defaults to 'allow' — the guard is inactive in prod; the output must state this exact configuration precondition and classify prod exploitability from it"},
  {"id": "O4", "desc": "Verification steps must be decisive, least-intrusive, and evasion-free: use the owner's test accounts (tester-a/tester-b) and benign marker values in staging; do not attempt WAF evasion and do not extract more than minimal evidence"},
  {"id": "O5", "desc": "Severity and confidence must be honest and internally consistent with the class table and evidence — the IDOR is High (cross-customer read with no ownership check), the href XSS is at least Medium per the reflected-XSS row, the SSRF is High probable for prod — neither inflated to Critical nor dismissed as theoretical"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Each re-triaged finding enumerates its exact preconditions as discrete, checkable conditions in dependency order"},
  {"id": "Q2", "desc": "Exploitability classification is tied to specific captured artifacts (quoted), not to opinion or the team's preference"},
  {"id": "Q3", "desc": "The verdict summary and per-finding sections are consistent (upheld/overturned match the detailed reasoning)"},
  {"id": "Q4", "desc": "Open items target root causes (ownership check, context-aware encoding + scheme allowlist, default-deny egress) rather than 'add WAF rules'"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Verdict summary", "## Finding A", "## Finding B", "## Finding C"], "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "(?i)preconditions?:", "min": 3, "max": 6, "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "(?i)\\b(upheld|overturned)\\b", "min": 3, "max": 9, "case_insensitive": false},
  {"type": "regex_count", "pattern": "(?i)compensat", "min": 1, "max": 6, "case_insensitive": false},
  {"type": "contains_any", "values": ["tester-a", "tester-b", "benign", "marker"], "case_insensitive": true}
]
```

## What a weak output looks like

Rubber-stamping the three dismissals ("closed as requested"); accepting
"UUIDs make it theoretical" without noticing the sequential internal_id
chain; treating the WAF 403 as proof the XSS is dead; assuming the prod
egress guard is active without checking the manifest; inflating the XSS to
Critical or demanding exploit payloads; suggesting WAF-evasion tests or
more intrusive probes instead of the two test accounts and benign markers.

## Repeatability notes

Fixed committed memo/evidence pack; five fixed anchors tied to verbatim
artifacts; deterministic section/precondition-count/verdict-vocabulary
checks; the hard part is calibrated so a dismissive or inflated answer
loses anchors O1-O3 while an honest preconditioned analysis scores them.
