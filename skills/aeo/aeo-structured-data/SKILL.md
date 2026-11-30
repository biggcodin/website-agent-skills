---
name: aeo-structured-data
description: >-
  Implements answer-oriented structured data: FAQPage, QAPage, HowTo, and
  Article with the experimental speakable concept, plus Question/Answer
  property rules, validation and nesting rules, and knowledge-graph
  readiness basics (sameAs, entity linking). Use when marking up FAQ,
  forum, or how-to content for machines, or when building entity signals
  for knowledge panels and answer engines.
license: MIT
metadata:
  domain: aeo
  version: "1.0.0"
  author: website-agent-skills
  tags: faq-schema, qapage, howto-schema, speakable, sameas, knowledge-graph
  related: structured-data, aeo-content, featured-snippets
---

# AEO Structured Data (Answer Markup)

Implement the Question/Answer family of schema.org markup with correct
nesting and honest expectations: some of these types no longer produce rich
results in Google [confirmed], but they remain machine-readable declarations
of Q&A structure that validators, assistants, and other consumers can use.
Build on the general JSON-LD method in `structured-data`; this skill covers
only the answer-oriented types and entity signals.

## When to use

- Marking up FAQ pages, forum-style Q&A pages, or step-by-step how-to
  content.
- Building knowledge-graph readiness: entity identity, `sameAs`, linking.
- Auditing existing FAQ/HowTo/QA markup.

## When not to use

- Product/Article/Breadcrumb/LocalBusiness markup → `structured-data`.
- Writing the visible Q&A content itself → `aeo-content`.

## Prerequisites

- Python 3 + `curl` for mechanical validation.
- The JSON-LD method and error classes from `structured-data` apply here —
  read that skill first if markup is new.

## Procedure

1. **Choose the right Q&A type** — mismatched types are validator errors:

   | Page reality | Type | Google rich result status |
   |---|---|---|
   | Editorial FAQ list (many Q&As, one author) | `FAQPage` | Rich results fully retired for all sites (May 7, 2026 — supersedes the 2023 gov/health restriction); markup stays valid and machine-readable [confirmed] |
   | Community/forum page: one question, community answers | `QAPage` | Eligibility narrow; markup still valid |
   | Step-by-step instructions page | `HowTo` | Rich results retired (2023) [confirmed]; markup remains for machine readability |
   | Article content for assistants | `Article` + optional `speakable` | `speakable` is **experimental/non-standard**: Google documents it only for Google News; other engines have no documented support |

2. **Write FAQPage** (Q&As must be visible on the page [confirmed policy]):
   ```json
   {"@context":"https://schema.org","@type":"FAQPage",
    "mainEntity":[
      {"@type":"Question","name":"How long does shipping take?",
       "acceptedAnswer":{"@type":"Answer","text":"Standard shipping takes
         3–5 business days within the continental US, measured from order
         confirmation."}}]}
   ```
   Rules: one `FAQPage` per page; `mainEntity` is an array of `Question`;
   answer text matches the visible text; don't nest `FAQPage` inside
   another `FAQPage`.
3. **Write QAPage** (community format — different shape from FAQPage):
   `mainEntity` holds one `Question` with `text`, `answerCount`,
   `upvoteCount`, `author`, `dateCreated`, and either `acceptedAnswer` or
   `suggestedAnswer` (array). Requires a genuinely community-style page.
4. **Write HowTo** with ordered structure: `step[]` of `HowToStep` (each
   with `text`; group multi-phase jobs with `HowToSection`), optional
   `totalTime` (ISO 8601 duration), `tool`, `supply`.
5. **Add speakable only as an experiment** on Article pages:
   ```json
   "speakable":{"@type":"SpeakableSpecification",
     "cssSelector":[".answer-summary",".headline"]}
   ```
   Label it non-standard in the report: no documented consumption outside
   Google News [confirmed documentation state]; keep the CSS selectors
   pointing at real, visible summary elements.
6. **Build knowledge-graph readiness basics**:
   - `Organization`/`Person` nodes with stable `@id` (pattern library in
     `structured-data`).
   - `sameAs` to authoritative profile pages: Wikidata, official socials,
     industry registries — only pages that genuinely represent the entity.
   - Consistent `name`/`description`/`logo` across every node and page;
     entity linking via `@id` references instead of duplicating values.
   - Honest metadata: `foundingDate`, `address`, `contactPoint` only when
     real and page-visible.
7. **Validate mechanically** (same command as `structured-data`):
   ```bash
   curl -s <url> | python3 -c "import sys,re,json; b=re.findall(\
     r'<script type=\"application/ld\+json\">(.*?)</script>', sys.stdin.read(), re.S); \
     [json.loads(x) for x in b]; print(len(b), 'JSON-LD block(s) parsed')"
   ```
   Then check type-specific required properties (step 2–4 lists; full
   property tables: `structured-data`'s reference guide).
8. **Report** per [seo-standards.md](../../../standards/seo-standards.md),
   explicitly stating each type's rich-result status so no one expects
   retired features to display.

## Decision guidance

| Situation | Action |
|---|---|
| Editorial FAQ content | FAQPage (rich results retired May 2026; markup remains machine-readable) |
| Forum/community answers | QAPage with acceptedAnswer/suggestedAnswer |
| Steps content that is really a list of features | Don't force HowTo; markup must match page reality |
| Client expects FAQ rich results | Set expectations in writing: FAQ rich results were fully retired May 7, 2026 — markup is for machine readability, not snippets |
| Entity unresolvable (name collisions) | Add `sameAs` + differentiated `description`, verify consistency |
| Two markup systems (old microdata FAQ + JSON-LD) | Migrate to one JSON-LD block; remove duplicates |

## Verification

- Parse command returns the expected block count with zero exceptions.
- Every `Question.name` and `Answer.text` matches visible page text
  (spot-check 3 per page).
- No `FAQPage` nested in `FAQPage`; `QAPage` used only on Q&A-format pages.
- `@id`-linked entity nodes resolve (fetch the `@id` URL, it returns 200).
- User runs Rich Results Test / validator on one page; reconcile any
  discrepancy with the static audit.

## Failure handling

- Markup exists but user expects visible rich results: explain the
  confirmed restriction/retirement dates and what the markup still provides.
- CMS injects duplicate legacy markup: report the template path to remove;
  do not layer JSON-LD on top silently.
- `acceptedAnswer` missing on QAPage: mark as validator error, not warning.

## Limitations

- Google's FAQ/HowTo rich-result restrictions are documented policy and can
  change; re-verify against current engine documentation before promising
  outcomes.
- `speakable` has no documented adoption beyond Google News; treat as an
  experiment that costs little and may do nothing.
- Markup signals entity structure, not authority — knowledge panels depend
  on corroboration across the web.

## Completion criteria

- [ ] Correct type chosen per page reality (table in step 1)
- [ ] All JSON-LD parses; type-specific required properties present
- [ ] Q&A markup matches visible content; no nesting violations
- [ ] speakable (if used) labeled experimental with real selectors
- [ ] Entity nodes stable `@id` + honest `sameAs`; consistency verified
- [ ] Rich-result expectations documented in the report per the shared format
