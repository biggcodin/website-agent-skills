# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:37:33Z_

---

## Failure-pattern sweep

| Pattern | 320 px | 375 px | 768 px | 1024 px | 1440 px |
|---|---|---|---|---|---|
| Horizontal scroll | Fail | Fail | Pass | Pass | Pass |
| Cramped touch targets | Fail | Fail | Fail | Pass | Pass |
| Hover-gated content | Fail | Fail | Fail | Fail | Fail |
| Fixed-width media | Fail | Fail | Fail | Pass | Pass |
| Squished tables | Fail | Fail | Fail | Pass | Pass |
| Stacked buttons off-screen | Fail | Fail | Pass | Pass | Pass |
| Text orphaning | Fail | Fail | Pass | Pass | Pass |

## Findings

1. **Fixed-width media causing horizontal scroll**: 
   - Offending CSS: `.hero-img { width: 1180px; }`
   - Failure pattern: Horizontal scroll
   - Fix: `.hero-img { max-width: 100%; height: auto; }`

2. **Fixed-width table causing horizontal scroll**:
   - Offending CSS: `.compare-table { min-width: 980px; }`
   - Failure pattern: Horizontal scroll
   - Fix: Wrap table in `.compare-wrap { overflow-x: auto; }` and remove `min-width` from table

3. **Insufficient touch targets**:
   - Offending CSS: `.site-nav a { padding: 10px 6px; }`
   - Failure pattern: Cramped touch targets
   - Fix: `.site-nav a { padding: 12px 16px; }`

4. **Insufficient touch targets on chips**:
   - Offending CSS: `.chip { padding: 3px 8px; margin-right: 4px; margin-bottom: 4px; }`
   - Failure pattern: Cramped touch targets
   - Fix: `.chip { padding: 8px 16px; margin-right: 8px; margin-bottom: 8px; }`

5. **Hover-only tooltip inaccessible on touch**:
   - Offending CSS: `.help-trigger:hover .help-pop { display: block; }`
   - Failure pattern: Hover-gated content
   - Fix: 
   ```css
   .help-trigger:focus-within .help-pop { display: block; }
   @media (pointer: coarse) {
     .help-trigger:focus-within .help-pop { display: none; }
     .help-trigger:active .help-pop { display: block; }
   }
   ```

6. **Fixed font sizes without fluid scaling**:
   - Offending CSS: Multiple fixed font-size declarations across breakpoints
   - Failure pattern: Text orphaning (at mid-widths)
   - Fix: Replace all font-size with clamp() functions:
   ```css
   .hero h1 { font-size: clamp(20px, 4vw, 40px); }
   .card h2 { font-size: clamp(18px, 3vw, 24px); }
   .price { font-size: clamp(24px, 5vw, 32px); }
   body { font-size: clamp(14px, 3vw, 16px); }
   ```

7. **Table squished at mobile widths**:
   - Offending CSS: `.compare-table { width: 100%; }`
   - Failure pattern: Squished tables
   - Fix: Wrap in `.compare-wrap { overflow-x: auto; }` and ensure table has no fixed width

8. **Stacked buttons off-screen at mobile**:
   - Offending CSS: No sticky positioning for primary CTA
   - Failure pattern: Stacked buttons off-screen
   - Fix: Add `.header-cta { position: sticky; top: 16px; }`

## Responsive contract

Min width supported: 320 px

Breakpoints:
- 480 px: Cards switch from single column to 2-column grid (content breaks when third card wraps)
- 720 px: Cards switch to 3-column grid (content breaks when all cards fit side-by-side)
- 1024 px: Table becomes full-width without horizontal scroll (content breaks when table becomes readable as real table)

Container-query candidates:
- Plan cards (.card)
- Add-on chips (.chip)

Touch-target rule: All interactive elements must be minimum 44×44 px with at least 8 px spacing between adjacent targets

Hover/touch rule: All hover-only interactions must have equivalent focus-within or pointer: coarse media query overrides
