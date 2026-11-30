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
  version: "1.1.0"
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
   **Map every stakeholder claim to the bot that actually governs it**
   (adapted from AgriciDaniel/claude-seo, MIT) — audit reports must
   evaluate each user-agent separately, never merge training access with
   citability in one line:
   - "appear in ChatGPT Search answers" ⇒ `OAI-SearchBot` (never GPTBot —
     that is training only).
   - "cited by Claude search" ⇒ `Claude-SearchBot` (separate from
     `ClaudeBot` training and `Claude-User` user-initiated fetches).
   - "show up in Gemini/Vertex grounded answers" ⇒ `Google-Extended`
     (training/grounding — it does not control Google Search at all).
   - "rank in Google Search / AI Overviews" ⇒ `Googlebot`.
   - Apple surfaces (Siri/Spotlight) ⇒ `Applebot`; Apple training ⇒
     `Applebot-Extended`.
   User-triggered fetchers (ChatGPT-User, Claude-User) act on behalf of a
   person and ignore robots.txt — controlling them is a server-side/WAF
   decision, not a robots directive. Default posture: wildcard-allow with
   named groups only for deliberate exceptions.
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
