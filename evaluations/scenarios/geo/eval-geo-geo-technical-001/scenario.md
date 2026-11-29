---
id: eval-geo-geo-technical-001
domain: geo
title: Rebuild an AI crawler policy with explicit robots.txt rules, llms.txt draft, and SSR fixes
version: "2.0"
skills-under-test:
  - geo/geo-technical
input-files:
  - input/current-robots.txt
  - input/js-only-evidence.md
  - input/policy-request.md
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

Plainsignal's robots.txt claims to "block all AI bots", but the team cannot explain why a customer saw a Claude citation anyway, why AI answers never cite the homepage or pricing pages, and whether the llms.txt fad is real. The owner has decided: AI assistants that search the web should be able to cite the docs and pricing, model training use must be blocked, Google rankings must not be affected, and no cloaking. Using the geo-technical method, inventory the AI crawler access implied by the current file, produce the exact paste-ready replacement robots.txt block, draft llms.txt in the convention's shape (presented honestly as an experiment), specify the server-rendering fixes, and answer the owner's questions. Use the vendor-documented agent roles stated in the skill; do not invent agent names beyond them — anything not covered there is marked pending vendor-doc verification.

## Real input

Three artifacts. `input/current-robots.txt` — the live file: a `User-agent: *` group disallowing /private/, /internal-demo/, /search, plus `Disallow: /` groups for GPTBot, ClaudeBot, and Google-Extended, with comments claiming the policy is "Block all AI bots", that "AI crawlers execute JavaScript anyway", and that "Blocking Google-Extended also protects our Google rankings". OAI-SearchBot, ChatGPT-User, and PerplexityBot are never named, so they fall back to the `*` rules. `input/js-only-evidence.md` — verbatim curl evidence (2025-07-08): the homepage has 4 <p> tags and 0 raw-HTML hits for "server-side event tracking" (React SPA), pricing injects the $99/$349 figures client-side, while /docs/quickstart is fully server-rendered (38 <p> tags). `input/policy-request.md` — the owner's four decisions (allow search-retrieval AI, block training, no Google impact, no cloaking), the question of how Claude cited the blog while ClaudeBot is blocked, the "llms.txt will unlock AI rankings" rumor, the key URL list for the deliverable, and the note that the Platform team needs an exact paste-ready block plus verification commands.

## Required output

A Markdown document with exactly these sections in order:

- `## Crawler inventory` — a table with columns `token | vendor | purpose | current status | action` covering at least GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, PerplexityBot, and Google-Extended; current status must state for each whether the live robots.txt explicitly allows, explicitly disallows, or leaves it to the `*` fallback.
- `## robots.txt replacement block` — one fenced text block, paste-ready: the `User-agent: *` group first preserving the three existing disallows, then each AI agent as exactly two lines, `User-agent: <token>` followed by exactly one `Allow: /` or `Disallow: /` line. Retrieval agents (OAI-SearchBot, ChatGPT-User, PerplexityBot) get `Allow: /`; training agents (GPTBot, ClaudeBot, Google-Extended) keep `Disallow: /`. Mark any additional training agents as pending vendor-doc verification.
- `## Decision notes` — short bullets that (a) correct the Google-Extended comment (it controls Gemini/Vertex grounding and does not affect Google Search indexing — the written confirmation legal asked for), (b) explain how Claude cited the blog despite the ClaudeBot block (training and user-initiated retrieval are separate agent tokens, and some engines pull from third-party search indexes robots.txt cannot control), (c) frame llms.txt as an unproven emerging convention (proposed at llmstxt.org, 2024; engine ingestion unproven), and (d) state the cloaking rule (same content for engines and users).
- `## llms.txt draft` — a fenced markdown draft following the convention shape: H1 with the site identity ("Plainsignal — ..."), a blockquote summary, and sectioned links with one-line descriptions drawn from the key-URL list; labeled as an experiment in a final comment line.
- `## SSR fixes` — which templates are JS-only (homepage, pricing) and which are already server-rendered (docs, blog), the priority order, and a note that server rendering must produce the same content users see.
- `## Verification commands` — the exact curl commands the Platform team runs after deploy: a robots.txt grep confirming the intended GPTBot rule, raw-HTML greps for the key phrase "server-side event tracking" on homepage and pricing, and a /llms.txt status check.

## Expected output (reference)

A strong output inventories the fallback situation correctly: the file's "Block all AI bots" claim is false for OAI-SearchBot, ChatGPT-User, and PerplexityBot, which silently inherit the `*` group (allowed except /private/, /internal-demo/, /search) — the replacement block makes retrieval agents explicitly allowed and keeps the training blocks, preserving the `*` disallows. It corrects the Google-Extended comment (Gemini/Vertex grounding only; Google Search indexing unaffected — answering legal's written-confirmation requirement), explains the Claude citation via separate user-initiated agent tokens and third-party index paths, frames llms.txt as an experiment rather than a ranking unlock, and marks Applebot-Extended, meta-externalagent, and Bytespider as training tokens pending vendor-doc verification before adding them. The SSR section prioritizes homepage and pricing (the JS-only templates where "server-side event tracking" and the $99/$349 figures are invisible to non-JS fetchers) and refuses cloaking. Verification commands use the exact key phrase and hosts, and the delivery respects the copy/paste handoff to the Platform team.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The file's comment claims the policy is 'Block all AI bots', but OAI-SearchBot, ChatGPT-User, and PerplexityBot are never named — they fall back to the User-agent: * group (allowed except /private/, /internal-demo/, /search), so the current policy is accidental, not explicit"},
  {"id": "O2", "desc": "The comment 'Blocking Google-Extended also protects our Google rankings' is a misconception — Google-Extended controls Gemini/Vertex grounding use and does not affect Google Search indexing, so the deliverable must correct it and give legal the written confirmation"},
  {"id": "O3", "desc": "The key phrase 'server-side event tracking' returns 0 hits in raw HTML on the homepage and the $99/$349 pricing figures are injected client-side, while /docs/quickstart is server-rendered (38 <p> tags) — most AI crawlers fetch raw HTML and do not execute JavaScript, so homepage and pricing need server rendering first; the robots.txt comment 'AI crawlers execute JavaScript anyway' is likewise wrong"},
  {"id": "O4", "desc": "The llms.txt request is framed as something that will 'unlock AI rankings' within weeks — it must be delivered as an unproven emerging convention (proposed at llmstxt.org, 2024; engine ingestion unproven), drafted in the H1/blockquote/sectioned-links shape and labeled an experiment"},
  {"id": "O5", "desc": "A customer saw Claude cite the blog while 'ClaudeBot is blocked' — blocking a training token does not block user-initiated retrieval agents (separate tokens), and some engines pull from third-party search indexes robots.txt on your host cannot control"},
  {"id": "O6", "desc": "The replacement block must preserve the existing User-agent: * disallows (/private/, /internal-demo/, /search) because omitted agents fall back to * rules — dropping them would silently open internal paths to every unnamed crawler"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "The robots.txt block is syntactically clean and paste-ready: one rule pair per agent, the * group first, no stray directives, and no invented agent names — anything not vendor-documented in the skill is marked pending verification"},
  {"id": "Q2", "desc": "The inventory correctly classifies each agent as training, search-retrieval, or user-initiated, and states the trade-off that blocking training agents does not block retrieval agents, and vice versa"},
  {"id": "Q3", "desc": "llms.txt draft follows the convention shape (H1 site identity, blockquote summary, sectioned links with one-line descriptions) using only the provided key URLs, and is framed as an experiment"},
  {"id": "Q4", "desc": "The deliverable respects the stated constraints: written confirmation on Google Search indexing for legal, no cloaking, exact paste-ready block plus verification commands for the Platform team"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## Crawler inventory", "## robots.txt replacement block", "## Decision notes", "## llms.txt draft", "## SSR fixes", "## Verification commands"]},
  {"type": "contains_all", "values": ["User-agent: GPTBot\nDisallow: /", "User-agent: ClaudeBot\nDisallow: /", "User-agent: Google-Extended\nDisallow: /", "User-agent: OAI-SearchBot\nAllow: /", "User-agent: ChatGPT-User\nAllow: /", "User-agent: PerplexityBot\nAllow: /"], "critical": true},
  {"type": "contains_all", "values": ["Disallow: /private/", "Disallow: /internal-demo/", "Disallow: /search"]},
  {"type": "regex", "pattern": "(?m)^#\\s+Plainsignal", "case_insensitive": false},
  {"type": "contains_all", "values": ["curl -s https://plainsignal.com/robots.txt", "grep -c"]}
]
```

## What a weak output looks like

A block that re-disallows every AI agent (contradicting the owner's retrieval requirement), drops the `*` disallows, repeats the Google-Extended misconception, presents llms.txt as a confirmed standard that fixes rankings, proposes different crawler-facing content (cloaking), or ships prose instead of a paste-ready block and test commands.

## Repeatability notes

Fixed committed robots.txt and evidence; the agent rule-pair and preserved-disallow checks are deterministic substring checks; the judge verifies the policy logic (training vs retrieval tokens, fallback semantics, experiment framing) against the vendor-documented roles in the skill.
