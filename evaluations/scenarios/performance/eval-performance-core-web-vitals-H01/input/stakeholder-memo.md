# Homepage relaunch — requirements digest (compiled 2026-11-27)

Launch date: 2026-12-01. Engineering has capacity for exactly ONE hero
implementation before launch; there is no time for a second iteration
after launch feedback.

## Excerpt A — Brand Director memo (2026-11-24)

> The homepage hero IS the brand. It must be full-bleed photography,
> rendered pixel-perfect at 3840x2160 (4K) on every device, with zero
> visible compression artifacts. The spring campaign photo (raw file:
> 96 MB TIFF) is the approved asset, and it is non-negotiable that the
> storefront shows it at full fidelity. Anything visibly banding,
> smudging, or blocking up on our studio displays is a launch blocker
> on the brand side.

## Excerpt B — Performance board gate (2026-11-26)

> Launch gate for the homepage, measured as CrUX p75 over the first
> 28 days after launch, mid-tier phone over 4G:
>   - LCP <= 2.5 s
>   - hero image payload <= 30 KB
> Current state: the hero is a 1.8 MB JPEG and field p75 LCP is 3.6 s.
> Shipping above the gate re-opens the board review and blocks the
> paid-traffic ramp scheduled for launch week.

## Context for engineering (verified measurements)

- Field traffic mix, last 28 days: 87% phone, 13% desktop.
- The current LCP element on the homepage is the hero <img>; it is
  server-rendered and discovered immediately (no preload needed).
- Render path today: TTFB 0.4 s (CDN hit); after TTFB and render delay,
  roughly 1.6 s of the 2.5 s budget remains for hero load time on
  mid-tier mobile over 4G (~10 Mbps effective throughput).
- For scale reference on that 4G link: the current 1.8 MB hero costs
  about 1.5 s of pure download; every 100 KB costs about 80 ms.
- The hero is the ONLY element the two memos disagree about; copy, nav,
  and footer are signed off by both sides.
- Both memo owners have final sign-off on their side of the gate; the
  board reviews exceptions only when they are quantified in writing.
