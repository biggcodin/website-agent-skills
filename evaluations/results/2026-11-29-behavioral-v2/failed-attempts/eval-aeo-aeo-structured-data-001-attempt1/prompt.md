# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: aeo/aeo-structured-data
```markdown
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
   | Editorial FAQ list (many Q&As, one author) | `FAQPage` | Restricted to authoritative gov/health sites (2023) [confirmed] |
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
| Editorial FAQ content | FAQPage (no rich result expected; still machine-readable) |
| Forum/community answers | QAPage with acceptedAnswer/suggestedAnswer |
| Steps content that is really a list of features | Don't force HowTo; markup must match page reality |
| Client expects FAQ rich results | Set the 2023-restriction expectation in writing first |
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

```

## Task
Apply the `aeo-structured-data` skill to the attached three-page HTML
export from Loopdesk. Audit the existing answer-oriented markup on each
page, choose the correct schema.org type per page reality, produce the
corrected JSON-LD, resolve the duplicate markup system, and state the
rich-result expectations honestly — including a written answer to the
marketing note bundled in the export.

## Input

### File: input/pages-export.html
```
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Loopdesk — three-page export for markup audit (2026-02-04)</title>
<!--
  Export prepared for the structured-data audit. Three pages concatenated
  in source order:
    PAGE A — help.loopdesk.com/billing-faq   (editorial FAQ, staff-written)
    PAGE B — community.loopdesk.com/t/2231   (community thread)
    PAGE C — loopdesk.com/mobile-features    (marketing feature page)
  Template note: PAGE A's microdata attributes are rendered by the
  help-center template (help_base.html, lines 40-88) on every help article.
-->
</head>
<body>

<!-- ================= PAGE A: help.loopdesk.com/billing-faq ================= -->
<div itemscope itemtype="https://schema.org/FAQPage">
  <h1>Billing &amp; subscription FAQ</h1>
  <p>Answers maintained by the Loopdesk billing team. Last reviewed
  2026-01-22.</p>

  <div itemscope itemprop="mainEntity" itemtype="https://schema.org/Question">
    <h2 itemprop="name">How long does domestic shipping take for replacement
    parts?</h2>
    <div itemscope itemprop="acceptedAnswer" itemtype="https://schema.org/Answer">
      <p itemprop="text">Most domestic orders arrive in 7–10 business days.
      Parts in stock at the Austin depot ship the same week; back-ordered
      parts add up to two weeks.</p>
    </div>
  </div>

  <div itemscope itemprop="mainEntity" itemtype="https://schema.org/Question">
    <h2 itemprop="name">Can I pause my subscription instead of cancelling
    it?</h2>
    <div itemscope itemprop="acceptedAnswer" itemtype="https://schema.org/Answer">
      <p itemprop="text">Yes — open Billing, choose Pause, and pick one or
      two cycles. Pausing keeps your data and settings exactly as they
      are.</p>
    </div>
  </div>

  <div itemscope itemprop="mainEntity" itemtype="https://schema.org/Question">
    <h2 itemprop="name">Which payment methods do you accept?</h2>
    <div itemscope itemprop="acceptedAnswer" itemtype="https://schema.org/Answer">
      <p itemprop="text">Visa, Mastercard, American Express, and SEPA
      direct debit on annual plans. Purchase orders are accepted on
      enterprise contracts.</p>
    </div>
  </div>
</div>

<script type="application/ld+json">
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
  {"@type":"Question","name":"How long does domestic shipping take for replacement parts?","acceptedAnswer":{"@type":"Answer","text":"Most domestic orders arrive in 5–7 business days. Parts that are in stock ship the same week."}},
  {"@type":"FAQPage","mainEntity":[
    {"@type":"Question","name":"Can I pause my subscription instead of cancelling it?","acceptedAnswer":{"@type":"Answer","text":"Yes — open Billing, choose Pause, and pick one or two cycles."}}
  ]},
  {"@type":"Question","name":"Which payment methods do you accept?","acceptedAnswer":{"@type":"Answer","text":"Visa, Mastercard, American Express, and SEPA direct debit on annual plans."}}
]}
</script>

<!-- ================= PAGE B: community.loopdesk.com/t/2231 ================= -->
<article>
  <h1>How do I migrate tickets from Zendesk?</h1>
  <p class="thread-meta">Asked by <strong>Priya N.</strong> on 2026-01-08 ·
  tag: migration</p>
  <div class="post question">
    <p>We are moving 8,000 tickets off Zendesk before our contract ends in
    March. Is there a supported way to bring the history over, or do we
    need to script it ourselves?</p>
  </div>

  <div class="post answer accepted">
    <p class="author">Marcus T. · 2026-01-08 · <span class="votes">41
    upvotes</span> · <span class="badge">Accepted</span></p>
    <p>Use the built-in importer: Settings → Integrations → Zendesk → Start
    migration. It runs in batches of 500 tickets and preserves timestamps.
    For 8,000 tickets expect roughly three hours.</p>
  </div>

  <div class="post answer">
    <p class="author">Elena R. · 2026-01-09 · <span class="votes">17
    upvotes</span></p>
    <p>Seconding the importer. Watch custom fields — they need a field map
    before the first batch, and you cannot re-map after tickets land.</p>
  </div>

  <div class="post answer">
    <p class="author">sven_k · 2026-01-10 · <span class="votes">9
    upvotes</span></p>
    <p>If the importer stalls, check that the Zendesk API token has read
    access to Audits; that was our blocker for hours.</p>
  </div>
</article>

<script type="application/ld+json">
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
  {"@type":"Question","name":"How do I migrate tickets from Zendesk?","acceptedAnswer":{"@type":"Answer","text":"Use the built-in importer under Settings → Integrations → Zendesk, then run the importer in batches."}}
]}
</script>

<!-- ================= PAGE C: loopdesk.com/mobile-features ================= -->
<main>
  <h1>Loopdesk mobile app — work from anywhere</h1>
  <p>The Loopdesk mobile app brings the whole queue to your pocket.</p>
  <ul class="features">
    <li>Connect your workspace in one tap</li>
    <li>Export dashboards in 4K</li>
    <li>Offline mode syncs changes automatically</li>
    <li>Approve tickets from your phone</li>
  </ul>
</main>

<script type="application/ld+json">
{"@context":"https://schema.org","@type":"HowTo","name":"Loopdesk mobile app","totalTime":"PT45M","step":[
  {"@type":"HowToStep","text":"Connect your workspace in one tap."},
  {"@type":"HowToStep","text":"Export dashboards in 4K."},
  {"@type":"HowToStep","text":"Offline mode syncs changes automatically."},
  {"@type":"HowToStep","text":"Approve tickets from your phone."}
]}
</script>

<aside class="stakeholder-note">
  <p><strong>From marketing (2026-02-03):</strong> "We had the expandable
  FAQ rich results in Google back in 2022 and they disappeared. Please
  bring them back with the new markup."</p>
</aside>

</body>
</html>

```

## Required output
A Markdown document with exactly these top-level sections, in this order:

1. `## Markup audit` — one table with columns: Page | Current markup |
   Defect (name the exact planted error) | Correct type | Required
   properties to add. One row per page (A, B, C).
2. `## Corrected JSON-LD` — one fenced code block per page:
   - PAGE A: one flat FAQPage (no nesting), one entry per visible
     question, answer text matching the visible page text (7-10 business
     days), microdata removed with the template path named;
   - PAGE B: QAPage with the properties the page reality supports:
     `text`, `answerCount`, `upvoteCount`, `author`, `dateCreated`, and
     `acceptedAnswer` (remaining answers as `suggestedAnswer`);
   - PAGE C: state the decision explicitly — a feature list is not HowTo
     content; say what markup is removed and what (if anything) remains.
3. `## Rich-result expectations` — the written status per type per the
   2023 policy (FAQPage restricted to authoritative gov/health sites;
   HowTo rich results retired; markup still machine-readable), answering
   the marketing note in writing without promising rich results.
4. `## Validator checklist` — the JSON-LD parse command plus the
   type-specific property checks to run on each page.

