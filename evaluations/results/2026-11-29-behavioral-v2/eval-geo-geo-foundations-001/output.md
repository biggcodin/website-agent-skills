# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:12:46Z_

---

## Pipeline frame
Generative engines follow a three-stage pipeline: retrieve (fetching candidate documents via AI crawlers), ground (selecting specific passages that support answers), and synthesize-and-cite (generating responses with source links). Unlike classic SEO where the unit of competition is pages/URLs, GEO operates at the passage/claim level - a page can rank #1 classically but never be cited if it lacks the specific passages that answer conversational queries. This explains why Gridmark's #1 position for "asset tagging software" doesn't translate to AI citations, as the engines need quotable answer passages, not just page-level relevance.

## Readiness checklist
- AI crawlers allowed: N (evidence: "User-agent: GPTBot\nDisallow: /")
- Body text in raw HTML: N (evidence: "homepage and /product are a React SPA; the product copy ... only exists after JavaScript renders")
- Structured data present: N (evidence: "grep -c \"application/ld+json\"\n0")
- Sitemap healthy: Y (evidence: "grep -c \"<loc>\"\n41")
- Visible publish/updated dates: N (evidence: "product, pricing, and about pages show none")
- Entity definition block on homepage/about: N (evidence: "No Organization schema anywhere")
- 40-60-word quotable answers on key pages: N (evidence: "The \"What is asset tagging?\" post is a 2,100-word opinion essay; no paragraph under 60 words states a definition")
- Consistent org name/description across pages: N (evidence: "Homepage <title>: \"Gridmark — Asset Tracking for Modern Hospitals\"\nAbout page h1: \"About Gridmark Inc.\"\nFooter: \"© 2025 GridMark Technologies LLC\"")

## Misconception corrections
> SearchPeak will place Gridmark in top-3 AI ranking positions across ChatGPT, Perplexity, and Google AI Overviews within 60 days — guaranteed, or months 1-6 are free.

No method guarantees citations in AI answers. Engine selection inputs are undocumented and citation behavior differs per engine. Even with perfect GEO implementation, there's no certainty of citation - only increased probability.

> We will submit gridmark.io directly to ChatGPT's index through our partner API, a channel most agencies cannot access.

There's no public API for submitting sites to AI indexes. AI crawlers find and index content through discovery, just like traditional search engines. Any "partner API" claim is unsubstantiated.

> AI crawlers fully render JavaScript now, exactly like Googlebot, so your React single-page app is not a concern. No engineering work needed.

AI crawlers like GPTBot, ClaudeBot, and PerplexityBot do not render JavaScript. Gridmark's React SPA blocks these crawlers via robots.txt and lacks server-rendered content on key pages, making the content invisible to AI engines.

> We will rewrite your 30 highest-traffic pages with AI-optimized keywords (keyword density 3-5%) so the models select you more often.

GEO prioritizes passage-level answer quality and entity clarity over keyword density. The "3-5% keyword density" approach is a classic SEO tactic with no documented relevance to AI citation selection.

> Our SEO lead insists our rankings prove the site is technically healthy and that "something must be broken on OpenAI's end."

Classic SEO rankings don't ensure GEO visibility. Gridmark's robots.txt blocks all AI crawlers, making content invisible to AI engines regardless of content quality. The issue is access, not engine functionality.

## Gap ranking & routing
1. **Access** (highest priority): AI crawlers blocked site-wide
   - Evidence: robots.txt explicitly blocks GPTBot, ClaudeBot, PerplexityBot
   - Owning skill: geo-technical
   - Affected pages: All pages on gridmark.io
   - Action: Revise robots.txt to allow AI crawlers while still blocking /app/ and /checkout/

2. **Extraction**: Content not extractable due to JavaScript-only rendering
   - Evidence: homepage and /product are React SPA with no server-rendered content
   - Owning skill: geo-technical
   - Affected pages: Homepage, /product, and other JavaScript-heavy pages
   - Action: Implement server-side rendering for key pages

3. **Attribution**: Inconsistent entity naming and missing structured data
   - Evidence: Inconsistent organization names (Gridmark, Gridmark Inc., GridMark Technologies LLC) and no Organization schema
   - Owning skill: geo-content
   - Affected pages: Homepage, about page, footer
   - Action: Standardize organization name and implement Organization schema

4. **Corroboration**: No quotable answer passages
   - Evidence: Blog content lacks 40-60-word quotable passages with clear definitions
   - Owning skill: geo-content
   - Affected pages: Blog posts, product pages
   - Action: Rewrite content to include clear, self-contained answer passages

## Expectation setting
No method guarantees citations in AI answers, as engine selection inputs are undocumented and subject to change. The factors discussed here are based on observed behavior and research findings, not official specifications. Once access issues are resolved, we'll establish a measurement plan using a fixed set of hospital asset tagging-related queries, manually probing ChatGPT, Perplexity, and Google AI Overviews monthly to track citation status. Success will be measured by increased citation frequency, not guaranteed positions.
