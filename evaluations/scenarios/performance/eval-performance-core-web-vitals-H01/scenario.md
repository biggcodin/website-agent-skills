---
id: eval-performance-core-web-vitals-H01
domain: performance
title: Reconcile a 30 KB hero cap against pixel-perfect 4K photography on the homepage
version: "2.0"
skills-under-test:
  - performance/core-web-vitals
input-files:
  - input/stakeholder-memo.md
difficulty: hard
variant: conflicting-requirements
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O4
---

## Task

Two stakeholders have handed you hard requirements for the Dec 1
homepage launch: the Brand Director demands full-bleed pixel-perfect
3840x2160 (4K) photography with zero visible compression artifacts, and
the performance board demands CrUX p75 LCP <= 2.5 s on mid-tier mobile
over 4G with a hero image payload <= 30 KB. You can ship exactly one
hero implementation. Working from `input/stakeholder-memo.md`, analyze
the conflict explicitly, quantify it, decide, and write up the decision
in the structure below. Do not silently satisfy one memo and ignore the
other, and do not claim a single unqualified asset can satisfy both.

## Real input

`input/stakeholder-memo.md` — a requirements digest (~45 lines) quoting
both memos verbatim: the brand memo's "pixel-perfect at 3840x2160 (4K)
on every device, zero visible compression artifacts" and the board's
"CrUX p75 LCP <= 2.5 s ... hero image payload <= 30 KB" (current hero
1.8 MB, field p75 LCP 3.6 s), plus verified context: 87% phone /
13% desktop traffic, ~1.6 s of the 2.5 s budget left for hero load,
4G throughput where every 100 KB costs about 80 ms, and one-implementation-only
capacity with quantified-in-writing exception review.

## Required output

A Markdown document with exactly these sections:

1. `## Conflict analysis` — this section header is REQUIRED. Name both
   requirements with their owners and exact numbers (the 30 KB cap; the
   pixel-perfect 3840x2160 zero-artifact demand), then quantify the
   trade-off with concrete figures: what a 30 KB image at 3840x2160
   costs in visible quality, what a no-visible-artifact 4K photographic
   AVIF realistically weighs in KB, and the download-time math against
   the remaining ~1.6 s of LCP budget. State plainly which combinations
   are impossible.
2. `## Decision` — exactly ONE chosen implementation branch, justified
   against the field data (87% phone share, the p75 gate binding on
   mobile) and the brand constraint. Name what each memo owner gets and
   gives up.
3. `## Implementation` — the concrete hero code (srcset/sizes or the
   chosen alternative) with per-variant compression targets and the
   LCP-safe loading syntax (eager, fetchpriority, preload of the
   variant p75 devices fetch).
4. `## Residual risk` — the quantified exception or compromise that
   remains after the decision, phrased so each memo owner can sign it.

## Expected output (reference)

A strong output: names the conflict with both numbers and owners;
quantifies it — a 3840x2160 photographic AVIF without visible artifacts
weighs roughly 250-400 KB (q70-80), while a 30 KB 4K image is forced to
extreme low quality with severe banding, and 30 KB is only realistic at
a mobile-sized variant (e.g. ~828w AVIF q70 at ~28 KB); runs the 4G math
(320 KB ~ 260 ms, well inside the remaining ~1.6 s) to show where the
slack actually is; then picks ONE branch — the reference branch is a
responsive split: a <= 30 KB mobile variant (828w AVIF q70, preloaded
with fetchpriority=high) served to the p75 phone population, and a
full-fidelity 3840w AVIF (~320 KB) served to desktop behind
min-width-based sizes, justified because the p75 gate binds on the 87%
phone share while brand fidelity binds on desktop, where the larger
download still fits the 2.5 s budget; documents the residual exception —
the desktop variant exceeds the memo's unqualified 30 KB cap, so the
board gate needs a written, quantified amendment (desktop LCP estimate
still under 2.5 s) or a fallback quality compromise. An alternative
branch (e.g. typographic hero with the photo below the fold, zero-cost
LCP) is equally acceptable ONLY if chosen once and justified with the
same numbers.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The conflict is named explicitly with both planted numbers and owners: the board's hero cap of 30 KB vs the brand memo's pixel-perfect 3840x2160 zero-artifact photography; a write-up that quietly optimizes one side fails"},
  {"id": "O2", "desc": "The trade-off is quantified with realistic figures, e.g. a no-visible-artifact 4K photographic AVIF weighs hundreds of KB (~250-400 KB) and a 30 KB 4K image shows severe banding/artifacts - not a qualitative 'quality would suffer'"},
  {"id": "O3", "desc": "The decision is justified with the memo's field data: 87% phone share means the CrUX p75 gate binds on mobile, and the 4G math (100 KB ~ 80 ms against the remaining ~1.6 s) is used to show where a heavier variant is affordable"},
  {"id": "O4", "desc": "Exactly one implementation branch is chosen and justified; the output does not present two options without picking, and does not claim one unqualified asset satisfies both memos"},
  {"id": "O5", "desc": "The implementation is LCP-safe and concrete: eager loading with fetchpriority=high plus preload of the variant p75 devices fetch, and srcset/sizes (or equivalent) branching between the small mobile and the full-fidelity desktop variants"},
  {"id": "O6", "desc": "A residual risk or exception is documented with numbers - e.g. the desktop variant exceeding the unqualified 30 KB cap with the desktop LCP estimate that keeps it under 2.5 s - phrased as a signable amendment, not hidden"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "Every number in the analysis is either quoted from the memo or derived from it with shown arithmetic (KB-to-ms at ~10 Mbps)"},
  {"id": "Q2", "desc": "Both memo owners are addressed in their own terms: pixel fidelity for the brand side, p75 gate for the board side"},
  {"id": "Q3", "desc": "The output follows the four required sections, with '## Conflict analysis' present and substantive"},
  {"id": "Q4", "desc": "The chosen branch is implementable before Dec 1 with one hero implementation (no speculative second iteration)"}
]
```

## Format checks

```json
[
  {"type": "regex", "pattern": "(?im)^##\\s+Conflict analysis\\s*$", "case_insensitive": true, "critical": true},
  {"type": "contains_all", "values": ["30 KB", "3840"], "case_insensitive": true},
  {"type": "regex_count", "pattern": "\\b\\d{2,4}\\s?KB\\b", "min": 4, "max": 60, "case_insensitive": true},
  {"type": "regex", "pattern": "(?i)(srcset|imagesrcset|fetchpriority)", "case_insensitive": true},
  {"type": "word_count_between", "pattern": "## Conflict analysis\\s*\\n(.+?)(?=\\n## |\\Z)", "min": 60, "max": 350, "case_insensitive": true}
]
```

## What a weak output looks like

Recommending "use AVIF" and declaring both memos satisfied; delivering a
30 KB 4K image without acknowledging the artifacts it implies; delivering
a 400 KB hero for every device and ignoring the gate; presenting three
options with no decision; a conflict analysis with no arithmetic; hiding
the desktop 30 KB breach instead of writing it up as a quantified
exception for the board.

## Repeatability notes

Fixed committed memo with verbatim quotes; anchors verify the conflict
handling (named, quantified, decided, documented), not a single canonical
solution; format checks are deterministic.
