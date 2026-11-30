# Attribution and Licensing

## This repository

All content in this repository (skills, agents, workflows, standards,
references, templates, scripts, tests, documentation) is **original work**
created for this library and licensed under the **MIT License**
(see [LICENSE](../LICENSE)).

Since the 2026-11-30 alignment pass, a limited set of **methods**
(procedures, decision rules, scoring dimensions) from upstream sources is
adapted into our skills — re-expressed in our own words, with the source,
upstream path, commit, license, and reason recorded per adaptation in
[upstream-traceability.md](upstream-traceability.md) and
[sources/manifest.json](../sources/manifest.json). One script
(`scripts/citability_scorer.py`) is a port of an MIT-licensed scorer with
attribution in its header. No verbatim text is copied from any source,
and no adaptation touches CC-BY-SA or unlicensed material's *expression*
(methods are re-expressed; see the trailofbits and vercel rows below).
The full research record — including what was inspected and what was
learned from each source — is in [source mapping](source-mapping.md).

## Third-party rights respected

| Source | License | Our use |
|--------|---------|---------|
| anthropics/skills | Apache-2.0 (per skill) | Concepts + method adaptation (re-expressed, attributed in upstream-traceability.md); `doc-coauthoring` has no license — never copied |
| nextlevelbuilder/ui-ux-pro-max-skill | MIT | Concepts + dark-mode method adaptation (re-expressed, attributed) |
| Leonxlnx/taste-skill | MIT | Concepts + method adaptations (re-expressed, attributed); bundled photos never copied |
| vercel-labs/agent-skills | **None found** | No copying of unlicensed files; CWV noise-floor concept re-expressed (no text). 4 skills with `license: MIT` frontmatter noted in manifest, not used this pass |
| groundfeel/securityskills | MIT | Method adaptations (threat-modeling depth, SSVC triage, fixer gates, finding schema — re-expressed/restructured, attributed) |
| trailofbits/skills | **CC-BY-SA-4.0** | Methods re-expressed only (FP gates, measured verdicts, context phases); **no text copied** — share-alike not triggered; recorded per adaptation |
| other Trail of Bits repos | varies (Apache-2.0, AGPL, CC-BY) | Concepts only |
| coreyhaines31/marketingskills | MIT | Method adaptations (prompt portfolio, copy gate — re-expressed, attributed) |
| AgriciDaniel/claude-seo | MIT | Method adaptations (claim→bot mapping, schema ledger, CWV guard — re-expressed, attributed) |
| zubair-trabzada/geo-seo-claude | MIT | `scripts/citability_scorer.py` ported to stdlib with header attribution; scoring dimensions faithful |
| obra/superpowers | MIT | Concepts + debugging-method method adaptations (re-expressed, attributed) |
| mattpocock/skills | MIT | Concepts + code-review/debugging method adaptations (re-expressed, attributed) |
| agentskills.io | Not stated | Normative reference only; our spec summary is our own writing with a link to the official page |

## Referenced standards (factual, uncopyrightable elements)

Skills reference publicly documented industry standards. Our files contain
our own summaries and practical guidance, with links to the authoritative
sources where the canonical wording lives:

- OWASP Top 10 (2021) — https://owasp.org/Top10/
- OWASP ASVS — https://owasp.org/www-project-application-security-verification-standard/
- WCAG 2.2 — https://www.w3.org/TR/WCAG22/
- ARIA Authoring Practices — https://www.w3.org/WAI/ARIA/apg/
- Core Web Vitals — https://web.dev/articles/vitals
- Schema.org — https://schema.org/
- Agent Skills specification — https://agentskills.io/

Vendor-documented crawler directives (e.g., GPTBot, ClaudeBot,
PerplexityBot robots tokens) are factual identifiers; verify current vendor
documentation before relying on any specific directive.

## Trademarks

Product and company names referenced in documentation (Claude, ChatGPT,
Perplexity, Lighthouse, etc.) belong to their owners and are used for
identification only.

## If you redistribute this library

- Keep the MIT LICENSE and this attribution document.
- The license of this repo does not change third-party licenses; if you add
  third-party content, record it here with its license and restrictions.

## Reporting attribution problems

If you believe any content here improperly reproduces protected material,
open an issue or contact the maintainers — see
[SECURITY.md](../SECURITY.md) for contact expectations; attribution issues
can go through the same reporting path. Verified problems are fixed or
removed promptly.
