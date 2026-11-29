# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:13:18Z_

---

## Crawler inventory

| token | vendor | purpose | current status | action |
|-------|--------|---------|----------------|--------|
| GPTBot | OpenAI | Model training | Explicitly disallowed | Keep Disallow: / |
| OAI-SearchBot | OpenAI | Search retrieval | Not explicitly mentioned (falls back to *) | Change to Allow: / |
| ChatGPT-User | OpenAI | User-initiated browsing | Not explicitly mentioned (falls back to *) | Change to Allow: / |
| ClaudeBot | Anthropic | Model training | Explicitly disallowed | Keep Disallow: / |
| PerplexityBot | Perplexity | Index | Not explicitly mentioned (falls back to *) | Change to Allow: / |
| Google-Extended | Google | Controls Gemini/Vertex grounding | Explicitly disallowed | Keep Disallow: / |

## robots.txt replacement block
```
User-agent: *
Disallow: /private/
Disallow: /internal-demo/
Disallow: /search

User-agent: GPTBot
Disallow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: ClaudeBot
Disallow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Disallow: /

Sitemap: https://plainsignal.com/sitemap.xml
```

## Decision notes
- Google-Extended controls Gemini/Vertex grounding use and does not affect Google Search indexing (confirmed by Google documentation).
- Claude cited the blog because some engines pull from third-party search indexes that robots.txt cannot control, and training/user-initiated retrieval are separate agent tokens.
- llms.txt is an unproven emerging convention (proposed at llmstxt.org, 2024; engine ingestion is unproven).
- Cloaking rule: same content must be served to crawlers as to users - no differential content serving.

## llms.txt draft
```markdown
# Plainsignal — Server-side event tracking documentation

> Real-time financial tracking and analytics platform trusted by finance teams worldwide.

## Getting Started
- [Quickstart Guide](https://plainsignal.com/docs/quickstart): Auth setup and your first event tracking
- [API Reference](https://plainsignal.com/docs/api-reference): Endpoints, parameters, and rate limits

## Policies
- [Privacy Policy](https://plainsignal.com/docs/privacy): Data handling and retention practices
- [Pricing Plans](https://plainsignal.com/pricing): Growth $99/mo, Scale $349/mo

## Resources
- [Server-side Event Tracking Guide](https://plainsignal.com/blog/server-side-event-tracking): Comprehensive implementation guide
```
*Note: This llms.txt file is presented as an experiment. Engine ingestion is unproven.*

## SSR fixes
- JS-only templates requiring server rendering:
  1. Homepage (priority 1): Contains hero text "Server-side event tracking your finance team can trust" that needs to be in raw HTML
  2. Pricing page (priority 2): Contains pricing figures ($99/month, $349/month) and plan comparison table that need to be in raw HTML
- Already server-rendered templates:
  - All docs pages (/docs/*)
  - Blog pages (/blog/*)
- Note: Server rendering must produce the same content users see - no cloaking allowed.

## Verification commands
```bash
# Verify robots.txt rules for GPTBot
curl -s https://plainsignal.com/robots.txt | grep -i "GPTBot"

# Check for key phrase in homepage raw HTML
curl -s https://plainsignal.com/ | grep -io "server-side event tracking"

# Check for key phrase in pricing page raw HTML
curl -s https://plainsignal.com/pricing | grep -io "\$99/month"

# Verify llms.txt is accessible
curl -s -o /dev/null -w "%{http_code}" https://plainsignal.com/llms.txt
```
