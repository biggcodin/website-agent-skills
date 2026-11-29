# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:41:48Z_

---

## Type system

| Token | Size min@320 px → max@1200 px | clamp() | Line-height | Letter-spacing | Weight |
|---|---|---|---|---|---|
| font-size-display | 32px → 48px | `clamp(2rem, 1.33rem + 2.78vw, 3rem)` | 1.1 | -0.02em | 700 |
| font-size-heading-1 | 26px → 40px | `clamp(1.625rem, 1.17rem + 2.27vw, 2.5rem)` | 1.15 | -0.01em | 700 |
| font-size-heading-2 | 22px → 32px | `clamp(1.375rem, 1.13rem + 1.2vw, 2rem)` | 1.2 | -0.01em | 600 |
| font-size-heading-3 | 18px → 24px | `clamp(1.125rem, 1.05rem + 0.38vw, 1.5rem)` | 1.25 | 0 | 600 |
| font-size-body-lg | 16px → 18px | — | 1.6 | 0 | 400 |
| font-size-body | 14px → 16px | — | 1.6 | 0 | 400 |
| font-size-body-sm | 12px → 14px | — | 1.5 | 0 | 400 |
| font-size-caption | 11px → 12px | — | 1.4 | +0.01em | 500 |
| font-size-eyebrow | 11px → 12px | — | 1.2 | +0.08em | 600 |
| font-size-code | 13px → 14px | — | 1.45 | 0 | 400 |
| line-height-body | — | — | 1.6 | — | — |
| line-height-heading | — | — | 1.15 | — | — |
| line-height-caption | — | — | 1.4 | — | — |
| line-height-code | — | — | 1.45 | — | — |
| letter-spacing-body | — | — | — | 0 | — |
| letter-spacing-heading | — | — | — | -0.01em | — |
| letter-spacing-eyebrow | — | — | — | +0.08em | — |
| letter-spacing-caption | — | — | — | +0.01em | — |
| measure-body | — | — | — | — | 66ch |
| measure-caption | — | — | — | — | 40ch |

## Scale decisions

- Base size: 16px (minimum for body text, mobile-first)
- Ratio: Minor third (1.2) - optimal for dense product UIs with many information hierarchies
- Measure cap: 66ch for body text (optimal for readability), 40ch for captions
- Family limits: 
  - Primary: Montserrat (weights: 300/400/500/600/700/800)
  - Secondary: Poppins (weights: 300/400/500/600)
  - Mono: JetBrains Mono (weights: 400/500)
- Rationale: Minor third ratio provides clear hierarchy without excessive size jumps, ideal for settings pages with multiple information layers. The 16px base ensures legibility on mobile devices while maintaining comfortable reading lengths.

## Pairing decision

- Primary superfamily: Montserrat (covers all heading weights and display uses)
- Secondary body font: Poppins (complements Montserrat with slightly more rounded forms for body text)
- Mono font: JetBrains Mono (superior legibility for API keys and code snippets)
- Weights to load: Montserrat (300/400/500/600/700/800), Poppins (400/500), JetBrains Mono (400)

## Fixes

1. `body` - `font-size: 14px` (was 13px, below minimum legibility threshold)
2. `body` - `line-height: 1.6` (was 1.2, too cramped for body text)
3. `p` - `letter-spacing: 0` (was 0.04em, unnecessary spacing for body text)
4. `.page-title` - `font-size: 40px` → use `font-size-heading-1` token with clamp() (was fixed 40px, not responsive)
5. `.page-title` - `line-height: 1.15` (was default, now proper heading spacing)
6. `.page-title` - `letter-spacing: -0.01em` (was 0, proper heading spacing)
7. `.section-title` - `font-size: 26px` → use `font-size-heading-2` token with clamp() (was fixed 26px, not responsive)
8. `.section-title` - `line-height: 1.2` (was default, now proper heading spacing)
9. `.section-title` - `letter-spacing: -0.01em` (was 0, proper heading spacing)
10. `.card-title` - `font-size: 19px` → use `font-size-heading-3` token with clamp() (was fixed 19px, not responsive)
11. `.card-title` - `line-height: 1.25` (was default, now proper heading spacing)
12. `.plan-price` - `font-size: 44px` → use `font-size-display` token with clamp() (was fixed 44px, not responsive)
13. `.plan-price` - `line-height: 1.1` (was default, now proper display spacing)
14. `.plan-price` - `letter-spacing: -0.02em` (was 0, proper display spacing)
15. `.eyebrow` - `font-size: 12px` (was 11px, below minimum legibility threshold)
16. `.eyebrow` - `line-height: 1.2` (was default, now proper eyebrow spacing)
17. `.eyebrow` - `letter-spacing: +0.08em` (was 0, proper eyebrow spacing for all caps)
18. `.footnote` - `font-size: 12px` (was 10px, below minimum legibility threshold)
19. `.footnote` - `line-height: 1.4` (was default, now proper caption spacing)
20. `.footnote` - `letter-spacing: +0.01em` (was 0, proper caption spacing)
21. `p, .line-item` - add `max-width: 66ch` (was missing measure cap, leading to long lines)
22. `.apikey` - `font-family: JetBrains Mono` (was generic monospace, now proper mono font)
23. `.apikey` - `font-size: 14px` → use `font-size-code` token (was 13px, below minimum legibility threshold)
24. `.apikey` - `line-height: 1.45` (was default, now proper code spacing)
25. `.btn` - `font-size: 14px` → use `font-size-body` token (was 13px, below minimum legibility threshold)
