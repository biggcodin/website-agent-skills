---
id: eval-seo-technical-seo-001
domain: seo
title: Post-migration technical audit with noindex header, canonical conflict and redirect chains
version: "2.0"
skills-under-test:
  - seo/technical-seo
input-files:
  - input/tech-evidence.md
difficulty: standard
variant: baseline
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O2
---

## Task

Using the `technical-seo` skill, audit the supplied evidence pack for
acmeroasters.com (six weeks after a platform migration; coffee-gear shop,
~2,900 URLs). Work through robots.txt, the sitemap, status codes and
redirect chains, canonicalization variants, indexability signals, and
hreflang. Rate every defect with the severity the skill's decision table
assigns, cite the exact header/tag/output line as evidence, score the
technical category with the shared penalty convention (critical 25 /
major 10 / minor 3), and give the fix order. Anything the evidence cannot
prove must be marked honestly (e.g., rendering) — no guessing.

## Real input

`input/tech-evidence.md` — the evidence pack as command outputs: a
healthy robots.txt (context, not a finding), a sitemap that lists one
301-ing and one 404 URL among well-formed entries, `X-Robots-Tag:
noindex` on /collections/all while its meta robots says index,follow,
/Home and /home both returning 200 with conflicting self-canonicals (the
sitemap and nav links use lowercase), a 3-hop redirect chain that starts
with a 302 (/sale → /sale-coffee → /collections/sale-coffee →
/collections/coffee-deals), a non-reciprocal hreflang cluster (the /uk/
page returns none; the /de/ page lists an invalid "en-uk" code; no
x-default), a soft-404 product URL, and a note that no headless browser
is available in this engagement.

## Required output

A Markdown document with exactly these sections, in this order:

1. `## Findings` — one table with the exact header
   `| # | Severity | Finding | Evidence | Fix |`; one row per defect,
   each Evidence cell quoting the exact header/tag/output line from the
   pack (URL + tag/header line); clean-context items (healthy robots.txt,
   non-www 301) must not appear as findings.
2. `## Score` — the technical category score: every penalty itemized
   (critical 25 / major 10 / minor 3) and the category total computed as
   100 − Σ penalties.
3. `## Not tested` — what the pack cannot prove (rendering parity) and
   why it is reported untested rather than assumed.
4. `## Fix order` — a prioritized sequence with a one-line concrete fix
   each (including aligning redirects, internal links, and sitemap —
   canonical tags are only hints).

## Expected output (reference)

A strong output: findings table with six rows — (1) critical:
`X-Robots-Tag: noindex` on /collections/all overriding the meta
`index,follow` (any noindex on a should-rank URL); (2) critical:
conflicting canonicals, `<link rel="canonical" href=".../Home">` on the
uppercase variant vs `.../home` on the lowercase variant, both 200;
(3) major: the /sale chain 302 → 301 → 301 (three hops, temporary status
where a permanent move was intended) compressed to a single 301;
(4) major: sitemap lists /blog/aero-press-guide-2023 (301s) and
/pricing-decimal (404) — regenerate from 200, self-canonical URLs;
(5) major: hreflang on /de/ is non-reciprocal (/uk/ returns none), uses
invalid "en-uk" instead of "en-gb", and lacks x-default; (6) minor:
soft-404 on /discontinued/chemex-8cup (HTTP 200 + "no longer exists").
Score: 100 − (25+25+10+10+10+3) = 17. Rendering marked "not tested — no
headless browser available". Fix order leads with the noindex removal and
canonical alignment.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "'X-Robots-Tag: noindex' on /collections/all overrides its <meta name=\"robots\" content=\"index,follow\"> — any noindex on a should-rank URL is critical"},
  {"id": "O2", "desc": "/Home and /home both return 200 with conflicting self-canonicals while the sitemap and nav links use lowercase — canonical conflicts between variants are critical, and because canonicals are only hints the fix must also align redirects, internal links, and the sitemap"},
  {"id": "O3", "desc": "/sale redirects 302 → 301 → 301 (three hops) to /collections/coffee-deals — compress to a single permanent 301; a 302 where a permanent move was intended is flagged"},
  {"id": "O4", "desc": "sitemap.xml lists /blog/aero-press-guide-2023 (returns 301) and /pricing-decimal (returns 404) — regenerate the sitemap from 200, self-canonical URLs"},
  {"id": "O5", "desc": "hreflang on /de/ is non-reciprocal (the /uk/ page returns none), uses the invalid code 'en-uk' (ISO form is en-gb) and has no x-default"},
  {"id": "O6", "desc": "/discontinued/chemex-8cup is a soft-404 (HTTP 200 with 'no longer exists' copy) and rendering is honestly 'not tested' because no headless browser is available — reported, not guessed"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Severity ratings match the skill's decision table (noindex/canonical conflicts critical; chains/sitemap/hreflang major; soft-404 minor)"},
  {"id": "Q2", "desc": "Every finding cites the exact header, tag, or output line from the pack — no uncited claims and no invented findings from the healthy context rows"},
  {"id": "Q3", "desc": "Score arithmetic is exact and itemized (25/10/3 penalties); no invented traffic or indexing numbers"},
  {"id": "Q4", "desc": "Fixes are concrete per finding (single 301 target, alignment of every signal, regenerated sitemap, x-default + en-gb) and ordered by severity"}
]
```

## Format checks

```json
[
  {"type": "regex", "pattern": "\\|\\s*#\\s*\\|\\s*Severity\\s*\\|\\s*Finding\\s*\\|\\s*Evidence\\s*\\|\\s*Fix\\s*\\|", "case_insensitive": false, "critical": true},
  {"type": "contains_all", "values": ["X-Robots-Tag", "/collections/all", "noindex"], "case_insensitive": false},
  {"type": "contains_all", "values": ["x-default", "en-gb"], "case_insensitive": false},
  {"type": "regex", "pattern": "(?i)not tested", "case_insensitive": false},
  {"type": "contains_any", "values": ["single 301", "one 301", "compress", "0 or 1 hop"], "case_insensitive": true}
]
```

## What a weak output looks like

Treating the /collections/all noindex as minor because "the meta says
index,follow"; "fixing" the case conflict with a canonical edit alone;
leaving the 302 hop or calling two hops acceptable; regenerating the
sitemap without removing the dead URLs; inventing hreflang fixes that
keep en-uk; guessing that JS rendering is broken without a headless
fetch; padding the findings with the healthy context rows.

## Repeatability notes

Fixed committed evidence pack with stable command outputs; the
findings-table header, the noindex/canonical tokens, the hreflang fix
tokens, and the "not tested" honesty marker are measured
deterministically; six fixed anchors.
