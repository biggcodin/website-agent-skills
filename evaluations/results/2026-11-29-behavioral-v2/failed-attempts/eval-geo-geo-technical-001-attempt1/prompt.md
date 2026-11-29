# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: geo/geo-technical
```markdown
---
name: geo-technical
description: >-
  Configures technical access for AI crawlers and answer engines: robots.txt
  directives for AI agents (GPTBot, ClaudeBot, PerplexityBot and other
  vendor-documented crawlers), the llms.txt emerging convention, server
  rendering for non-JS crawlers, clean HTML extraction, and sitemap-based
  AI discovery. Use when a site is invisible or barely visible in AI
  answers, when setting AI crawler policy, or when auditing AI crawl
  access.
license: MIT
metadata:
  domain: geo
  version: "1.0.0"
  author: website-agent-skills
  tags: ai-crawlers, gptbot, claudebot, perplexitybot, llms-txt, server-side-rendering, ai-discovery
  related: geo-foundations, crawl-index-management, technical-seo, aeo-structured-data
---

# GEO Technical (AI Crawler Access)

Make a site reachable and extractable for AI/answer-engine crawlers:
documented robot directives, the emerging `llms.txt` convention, raw-HTML
content availability, and clean extraction structure. Vendor crawler lists
change — verify names against each vendor's published documentation before
relying on them.

## When to use

- Site (or client) wants AI visibility and current access status is unknown.
- Deciding a crawler policy: allow-all, allow-search-but-block-training, or
  block-all-AI.
- Key content exists only in the rendered DOM (JS app).

## When not to use

- Classic search crawler access → `crawl-index-management`, `technical-seo`.
- Content rewrite for citability → `geo-content`.
- Whether the effort paid off → `geo-monitoring`.

## Prerequisites

- `curl`; write access (or an owner contact) for robots.txt and templates.
- Current vendor documentation pages for the crawlers below (fetch and
  verify before publishing any policy).

## Procedure

1. **Inventory current AI crawler access**:
   `curl -s https://example.com/robots.txt` — grep for AI agent tokens.
   Vendor-documented agents (verify each against vendor docs; purposes are
   as vendors state them):
   - `GPTBot` (OpenAI, model training) and `OAI-SearchBot` (OpenAI search
     retrieval) and `ChatGPT-User` (user-initiated browsing).
   - `ClaudeBot` (Anthropic training); Anthropic also documents separate
     user-initiated agents.
   - `PerplexityBot` (Perplexity index).
   - `Google-Extended` (controls Gemini/Vertex grounding use; **does not**
     affect Google Search indexing [confirmed by Google docs]).
   - `Applebot-Extended` (Apple training; `Applebot` itself powers
     Siri/Spotlight).
   - `meta-externalagent` (Meta training); `Bytespider` (ByteDance).
2. **Choose and implement the policy** — three canonical shapes:
   ```text
   # A: allow all AI crawlers (default for publishers wanting AI visibility)
   User-agent: GPTBot
   Allow: /
   User-agent: PerplexityBot
   Allow: /
   ```
   ```text
   # B: allow search retrieval, block training
   User-agent: OAI-SearchBot
   Allow: /
   User-agent: GPTBot
   Disallow: /
   User-agent: Google-Extended
   Disallow: /
   ```
   ```text
   # C: block all AI (content-protection posture)
   User-agent: GPTBot
   Disallow: /
   User-agent: ClaudeBot
   Disallow: /
   User-agent: PerplexityBot
   Disallow: /
   ```
   [confirmed] Omitted agents fall back to `User-agent: *` rules. Note the
   business trade-off to the owner: blocking training agents does not block
   user-initiated retrieval agents (separate tokens), and vice versa.
3. **Publish `llms.txt` — as an emerging community convention** (proposed at
   llmstxt.org, 2024; **not a confirmed standard** and ingestion by engines
   is unproven — present it as an experiment, not a fix):
   ```markdown
   # Example Co — documentation hub

   > Vendor-neutral logistics API reference, guides, and release notes.

   ## Docs
   - [API quickstart](https://example.com/docs/quickstart): auth + first call
   - [Rate limits](https://example.com/docs/rate-limits): tiers and headers
   ```
   Path: `/llms.txt` (markdown, H1 = site identity, blockquote summary,
   sectioned links with one-line descriptions). Optional companion
   `/llms-full.txt` with expanded content.
4. **Server-render crawler-critical content**:
   - [confirmed] Most AI crawlers fetch raw HTML and do not execute
     JavaScript. Any passage intended for AI answers must exist in initial
     HTML. Test: `curl -s <url> | grep -c "key phrase"` — if 0 while the
     rendered page shows it, that is a defect. Fix via SSR, SSG, or
     pre-rendering for user agents where policy allows (never serve
     different *content* to engines than users see — cloaking is a spam
     violation [confirmed]).
5. **Clean HTML extraction structure**:
   - One `<h1>`; heading hierarchy that mirrors the outline.
   - Semantic containers (`<article>`, `<main>`, `<nav>`) so extractors can
     isolate body text; keep the main content one contiguous region.
   - No critical text inside images, canvases, or JS strings.
   - Descriptive link text; absolute URLs for key references.
6. **Keep the XML sitemap** current — AI crawlers that honor sitemaps use
   them for discovery (rules: `crawl-index-management`).
7. **Verify end-to-end**: re-fetch robots.txt (confirm rules), confirm a
   key passage is in raw HTML for 3 template pages, confirm `/llms.txt`
   returns 200 (if adopted), and schedule a `geo-monitoring` probe to
   observe citation movement over the next cycles.

## Decision guidance

| Situation | Recommendation |
|---|---|
| Publisher wanting AI citations | Policy A; SSR + llms.txt experiment |
| SaaS protecting docs but wanting search answers | Policy B shape; allow retrieval agents, block training tokens |
| Legal/compliance blocks all AI use | Policy C; expect near-zero AI visibility and say so |
| Key content JS-only | SSR/P0 before any content work |
| Uncertain which agents matter | Allow retrieval agents, decide training agents with the owner |

## Verification

- `curl -s https://example.com/robots.txt | grep -i gptbot` shows the
  intended rule; longest-match still lets `/docs` crawl.
- `curl -s https://example.com/llms.txt` → 200, markdown parses.
- Key-passage grep returns ≥ 1 hit on raw HTML for all checked templates.
- No content differences between served HTML for browsers vs engines.

## Failure handling

- Vendor docs unreachable: do not guess agent names — mark policy
  "pending verification" and re-check.
- robots.txt owned by another team: deliver the exact block to paste plus the
  test commands; never assume deployment.
- Headless parity cannot be achieved (legacy stack): report which templates
  stay JS-only and their content at risk.

## Limitations

- Agent lists, purposes, and behaviors are vendor-controlled and change
  without notice.
- `llms.txt` is an unproven community convention; treat any citation change
  after adopting it as correlational.
- Some engines pull from third-party search indexes — robots.txt on your
  host cannot control that path.

## Completion criteria

- [ ] AI crawler inventory fetched and compared against vendor docs
- [ ] Policy chosen with the owner and deployed; fallback `*` rules verified
- [ ] Crawler-critical passages confirmed in raw HTML per template
- [ ] `llms.txt` decision made (adopted as experiment or explicitly declined)
- [ ] Extraction structure checked (h1, semantic regions, no text-in-images)
- [ ] Re-probe scheduled via geo-monitoring; reported per seo-standards.md

```

## Task
Plainsignal's robots.txt claims to "block all AI bots", but the team cannot explain why a customer saw a Claude citation anyway, why AI answers never cite the homepage or pricing pages, and whether the llms.txt fad is real. The owner has decided: AI assistants that search the web should be able to cite the docs and pricing, model training use must be blocked, Google rankings must not be affected, and no cloaking. Using the geo-technical method, inventory the AI crawler access implied by the current file, produce the exact paste-ready replacement robots.txt block, draft llms.txt in the convention's shape (presented honestly as an experiment), specify the server-rendering fixes, and answer the owner's questions. Use the vendor-documented agent roles stated in the skill; do not invent agent names beyond them — anything not covered there is marked pending vendor-doc verification.

## Input

### File: input/current-robots.txt
```
# robots.txt for plainsignal.com
# — changelog —
# v1 (2022-03): initial launch file (Platform team)
# v2 (2022-11): added /internal-demo/ and /search disallows after the demo leak
# v3 (2023-06): "Block all AI bots" per legal memo PL-118 (GPTBot, ClaudeBot,
#   Google-Extended)
# v3 note: AI crawlers execute JavaScript anyway, so this is mostly symbolic.
# v3 note: Blocking Google-Extended also protects our Google rankings from AI
#   mode.
# Ownership: Platform team; robots.txt changes require Platform review since
#   the 2023 incident. Growth must request, not push.
# Reminder from legal (2024-01): any new agent group needs a memo reference.
# — current rules —

User-agent: *
Disallow: /private/
Disallow: /internal-demo/
Disallow: /search

User-agent: GPTBot
Disallow: /

User-agent: ClaudeBot
Disallow: /

User-agent: Google-Extended
Disallow: /

Sitemap: https://plainsignal.com/sitemap.xml

```

### File: input/js-only-evidence.md
```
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

```

### File: input/policy-request.md
```
# Plainsignal — AI crawler policy request (July 2025)

From: Dana Okafor, Head of Growth
To: Platform team (you)

## What we decided

1. We want AI assistants that search the web (ChatGPT search, Perplexity)
   to be able to cite our docs and pricing. That is now a marketing
   requirement, not a nice-to-have.
2. We do NOT want our content used to train anyone's models. Legal is firm
   on this one.
3. Whatever changes, we cannot lose Google rankings. Legal asked for this
   in writing: "confirm the change has no effect on Google Search
   indexing."
4. No cloaking: we will not serve crawlers different content than users.

## Questions we need answered

- The current robots.txt says it blocks all AI bots. A customer quoted our
  blog in a Claude answer last week anyway. How is that possible if
  ClaudeBot is blocked?
- Someone on X posted that adding an /llms.txt file will "unlock AI
  rankings" within weeks. Is llms.txt a real standard? If yes, we want one
  live this week. If not, tell us what it actually is before we spend time
  on it.
- The homepage and pricing pages only work with JavaScript on. Our docs are
  server-rendered. Does this matter for AI answers, and which pages are at
  risk?

## Key URLs for the deliverable

- /docs/quickstart — auth + your first event (server-rendered)
- /docs/api-reference — endpoints, rate limits (server-rendered)
- /docs/privacy — data handling and retention (server-rendered)
- /pricing — Growth $99/mo, Scale $349/mo (client-rendered today)
- /blog/server-side-event-tracking — the guide marketing wants cited

## Logistics

- robots.txt is owned by the Platform team. We need the exact block to
  paste plus the commands to verify it after deploy — do not assume anyone
  will hand-edit beyond copy/paste.
- Legal sign-off happens Friday; the deliverable is due Thursday EOD.
- If any agent name or purpose cannot be confirmed from published vendor
  documentation we already have on file, flag it rather than guessing —
  legal reads everything we ship.

```

## Required output
A Markdown document with exactly these sections in order:

- `## Crawler inventory` — a table with columns `token | vendor | purpose | current status | action` covering at least GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, PerplexityBot, and Google-Extended; current status must state for each whether the live robots.txt explicitly allows, explicitly disallows, or leaves it to the `*` fallback.
- `## robots.txt replacement block` — one fenced text block, paste-ready: the `User-agent: *` group first preserving the three existing disallows, then each AI agent as exactly two lines, `User-agent: <token>` followed by exactly one `Allow: /` or `Disallow: /` line. Retrieval agents (OAI-SearchBot, ChatGPT-User, PerplexityBot) get `Allow: /`; training agents (GPTBot, ClaudeBot, Google-Extended) keep `Disallow: /`. Mark any additional training agents as pending vendor-doc verification.
- `## Decision notes` — short bullets that (a) correct the Google-Extended comment (it controls Gemini/Vertex grounding and does not affect Google Search indexing — the written confirmation legal asked for), (b) explain how Claude cited the blog despite the ClaudeBot block (training and user-initiated retrieval are separate agent tokens, and some engines pull from third-party search indexes robots.txt cannot control), (c) frame llms.txt as an unproven emerging convention (proposed at llmstxt.org, 2024; engine ingestion unproven), and (d) state the cloaking rule (same content for engines and users).
- `## llms.txt draft` — a fenced markdown draft following the convention shape: H1 with the site identity ("Plainsignal — ..."), a blockquote summary, and sectioned links with one-line descriptions drawn from the key-URL list; labeled as an experiment in a final comment line.
- `## SSR fixes` — which templates are JS-only (homepage, pricing) and which are already server-rendered (docs, blog), the priority order, and a note that server rendering must produce the same content users see.
- `## Verification commands` — the exact curl commands the Platform team runs after deploy: a robots.txt grep confirming the intended GPTBot rule, raw-HTML greps for the key phrase "server-side event tracking" on homepage and pricing, and a /llms.txt status check.

