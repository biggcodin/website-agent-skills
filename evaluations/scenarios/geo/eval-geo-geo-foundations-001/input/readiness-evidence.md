# Gridmark.io — technical evidence pack (collected 2025-06-02)

All commands were run from the office network; outputs below are verbatim.
Collect request came from the VP marketing thread "Why aren't we in AI
answers?" — scope: homepage, /product, blog template, sitemap, robots.txt.

## 1. robots.txt

$ curl -s https://gridmark.io/robots.txt

# robots.txt for gridmark.io — last touched 2023-11
User-agent: *
Disallow: /app/
Disallow: /checkout/

User-agent: GPTBot
Disallow: /

User-agent: ClaudeBot
Disallow: /

User-agent: PerplexityBot
Disallow: /

Note (from the crawl config review): no directives exist for OAI-SearchBot,
ChatGPT-User, or Google-Extended; those agents fall under the
`User-agent: *` group rules.

## 2. Raw HTML body text (homepage and product page)

$ curl -s https://gridmark.io/ | grep -c "<p"
3

$ curl -s https://gridmark.io/product | grep -io "asset tagging software" | wc -l
0

Dev note (Jules, 2025-06-03): homepage and /product are a React SPA; the
product copy ("asset tagging software for hospitals ...") only exists after
JavaScript renders. Blog posts are server-rendered Markdown.

## 3. Structured data

$ curl -s https://gridmark.io/ | grep -c "application/ld+json"
0

## 4. Sitemap

$ curl -s https://gridmark.io/sitemap.xml | grep -c "<loc>"
41

## 5. Dates on key pages

$ curl -s https://gridmark.io/product | grep -io "published\|updated" | wc -l
0

Blog template shows publish dates; product, pricing, and about pages show
none.

## 6. Entity naming across pages

- Homepage <title>: "Gridmark — Asset Tracking for Modern Hospitals"
- About page h1: "About Gridmark Inc."
- Footer (all pages): "© 2025 GridMark Technologies LLC"
- No Organization schema anywhere (see item 3).

## 7. Existing content shape

$ curl -s https://gridmark.io/blog/what-is-asset-tagging | grep -c "<p"
57

The "What is asset tagging?" post is a 2,100-word opinion essay; no
paragraph under 60 words states a definition with a number or a source.

## 8. Known history

robots.txt was last touched 2023-11 during a "protect content from AI"
initiative led by legal. No one has revisited it since; the growth team
assumed it was reverted in 2024.
