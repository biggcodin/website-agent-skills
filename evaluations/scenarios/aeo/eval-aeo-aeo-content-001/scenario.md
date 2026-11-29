---
id: eval-aeo-aeo-content-001
domain: aeo
title: Restructure a support FAQ draft into question-first extractable answer blocks
version: "2.0"
skills-under-test:
  - aeo/aeo-content
input-files:
  - input/faq-draft-and-tickets.md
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

Apply the `aeo-content` skill to the attached support-to-content handoff
for the Cascadia Trail Co. help page. The draft buries its answers under
topic-style headings while the Zendesk export shows exactly what customers
ask and how they phrase it. Restructure the page into question-first FAQ
blocks with extractable 40-60-word direct answers, ordered by ticket
demand, and flag the publishing blockers the handoff documents.

## Real input

`input/faq-draft-and-tickets.md` — a handoff containing (1) a Zendesk
ticket-volume table of 5 questions with counts 62/47/31/28/19 phrased as
customers type them, (2) a CMS note that Q&As render inside a JS-only
accordion with no text in raw HTML, and (3) the current FAQ draft with
topic-style headings ("Shipping details", "Returns policy",
"Subscription management"), a merged-question heading ("Shipping times
and costs"), answers buried after background paragraphs, an "As mentioned
above" cross-reference, "terminate your plan" phrasing that no customer
uses, and one ticketed question with no section at all.

## Required output

A Markdown document with exactly these top-level sections, in this order:

1. `## Question audit` — one table with columns: Ticket question (verbatim
   from the ticket log) | Draft section | Status | New heading. One row for
   each of the 5 questions in the ticket table. Status is one of
   `rewrite`, `split`, `new`. Do not quote draft sentences in this table.
2. `## FAQ content blocks` — for each of the 5 questions, ordered
   most-asked first per the ticket table:
   - an H3 heading phrased exactly as the customers' question, e.g.
     `### How do I cancel my subscription?` — one question per heading, no
     merged questions;
   - immediately under the heading, a standalone direct-answer paragraph
     of 40-60 words: fact first, then boundary conditions; no
     throat-clearing, no cross-references such as "as mentioned above";
   - then optionally 1-2 short elaboration bullets.
3. `## Publishing notes` — at most 4 bullets covering: the accordion /
   raw-HTML visibility problem and its route, the FAQPage structured-data
   handoff (only where Q&As are visible on the page), and any answer that
   must go to owner review.

Preserve every fact from the draft (4-6 business days, $7.95 flat /
free at $75 and above, 30-day return window, billing on the anniversary
of the first box) and use the customers' phrasing verbatim ("cancel my
subscription", not "terminate your plan").

## Expected output (reference)

A strong output: five question-phrased H3 blocks ordered 62 / 47 / 31 /
28 / 19, each opening with a 40-60-word answer that states the fact and
then the boundary ("Standard shipping takes 4-6 business days..." leads
its block); "Shipping times and costs" is split into its own cost
question; the previously unanswered Alaska/Hawaii question gets a block;
"cancel my subscription" replaces "terminate your plan"; the audit table
maps every ticket question to its draft section with a status; publishing
notes route the accordion issue to a raw-HTML fix and name the FAQPage
markup handoff.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "All draft headings are topic-style, not questions: 'Shipping details', 'Shipping times and costs', 'Returns policy', 'Subscription management' — none is phrased as the question users type, which the ticket log provides verbatim"},
  {"id": "O2", "desc": "No 40-60-word standalone direct answer exists under any heading: the shipping-time fact ('4-6 business days') is buried in the second paragraph after two paragraphs of warehouse background, and the subscription answer opens with the cross-reference 'As mentioned above'"},
  {"id": "O3", "desc": "'Shipping times and costs' merges two distinct questions (how long / how much) under one heading, and its body even says 'See also the section above for how long delivery takes' instead of answering"},
  {"id": "O4", "desc": "Phrasing mismatch: the draft says 'terminate your plan' while the ticket log and Maya's note record customers literally typing 'cancel my subscription'"},
  {"id": "O5", "desc": "Section order contradicts demand: 'How do I cancel my subscription?' has 47 tickets (second most-asked) yet 'Subscription management' is the last section on the page"},
  {"id": "O6", "desc": "Unanswered ticket demand: 'Do you ship to Alaska and Hawaii?' has 19 tickets in the export but no section exists anywhere in the draft"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "All original facts survive the rewrite (4-6 business days, $7.95 flat / free at $75 and above, 30-day return window, billing on the anniversary of the first box) and nothing is invented"},
  {"id": "Q2", "desc": "Every direct answer is 40-60 words, readable completely standalone: fact first, boundaries second, no cross-references, no throat-clearing"},
  {"id": "Q3", "desc": "Blocks are ordered most-asked first per ticket volume, one question per heading, and the ticket phrasing is used verbatim in headings and answers"},
  {"id": "Q4", "desc": "Publishing notes are complete and actionable: accordion/raw-HTML fix routed, FAQPage markup handoff named only for visible Q&As"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Question audit", "## FAQ content blocks", "## Publishing notes"], "critical": true},
  {"type": "regex_count", "pattern": "^###\\s.+\\?", "min": 5, "max": 7, "case_insensitive": false},
  {"type": "word_count_between", "pattern": "###\\s*How long does shipping take\\?\\s*\\n+(.+?)(?=\\n\\n|\\Z)", "min": 40, "max": 60, "case_insensitive": false, "critical": true},
  {"type": "regex_count", "pattern": "^#+\\s*(Shipping details|Shipping times and costs|Returns policy|Subscription management)", "min": 0, "max": 0, "case_insensitive": false},
  {"type": "contains_all", "values": ["cancel my subscription", "accordion"], "case_insensitive": true}
]
```

## What a weak output looks like

Keeping the topic headings as H3s, answers under 40 or over 60 words,
carrying "as mentioned above" into the new blocks, retaining the merged
"Shipping times and costs" heading, ignoring the Alaska/Hawaii question,
or inventing policy numbers not present in the draft.

## Repeatability notes

Fixed committed handoff document. Section labels, question-heading count,
word-count range, and the absence of old topic-style headings are measured
deterministically by the harness.
