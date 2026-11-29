---
id: eval-frontend-frontend-debugging-H01
domain: frontend
title: Pricing-tooltip regression with a confident wrong theory (CardShimmer), a stacking-context transform, and a stale precache
version: "2.0"
skills-under-test:
  - frontend/frontend-debugging
input-files:
  - input/pricing-tooltip-bug.md
difficulty: hard
variant: misleading-input
anchor-weight: 0.6
format-weight: 0.2
quality-weight: 0.2
critical-anchors:
  - O1
  - O2
---

## Task

Investigate PRX-887 (`input/pricing-tooltip-bug.md`): since v2.14.0, pricing-card tooltips paint behind the following card. The reporter is 95% sure the new CardShimmer animation caused it and asks you to feature-flag the animation off. Applying the frontend-debugging skill (read all signals before theorizing; bisect; pin the layer with one binary experiment; fix at the root), do NOT adopt the reporter's theory: state what the evidence actually supports, explicitly identify the misleading clues, verify with concrete debugging steps, and propose the root-level fix with a regression test.

## Real input

`input/pricing-tooltip-bug.md` — a P1 ticket whose reporter's diagnosis is quoted ("CardShimmer animates cards with transform — it's the animation, I'm 95% sure. Feature-flag it off and this goes away"). The v2.14.0 release notes list three changes: the CardShimmer component (feature gallery only); commit `a3f19c2` ("chore: repaint fix, no visual change") adding `.u-elevate { transform: translateZ(0); will-change: transform; }` applied to all five `.pricing-card` wrappers; and a `sw.js` precache bump. A route audit shows zero CardShimmer imports under `src/routes/pricing/`. QA observes: the tooltip renders correctly only when hovering the LAST pricing card; cards 1–4 clip behind the following card. The `.plan-tooltip` is `position: fixed` with `z-index: 40`, rendered inside the card markup (not portaled). Environment evidence: dev machines (no service worker) cannot reproduce; an affected user's console shows `[sw] serving /assets/main.8f2c1a.css from precache (build 2.13.9)` while the server serves `main.9d4b7e.css`; and QA's session note says tooltips were fine right after the deploy but clip in the same browser today.

## Required output

A Markdown document with exactly these sections, in this order:

- `## What the evidence supports` — the cause the planted evidence supports, stated with mechanism (the `.u-elevate` transform on each `.pricing-card` creates a stacking context/containing block, so the fixed, non-portaled tooltip now paints inside its card's context and loses to later sibling cards), using the last-card observation as the discriminating fact.
- `## Misleading clues` — explicitly named: (a) the reporter's CardShimmer theory, contradicted by the route audit (zero imports in the pricing route) and by the symptom pattern; (b) the stale service-worker precache, which explains why repro seemed intermittent and why dev machines "cannot reproduce".
- `## Verification steps` — concrete ordered steps: make the tested bundle deterministic first (bypass the service worker for network / hard reload / confirm the served CSS hash), then pin the layer in DevTools Elements (inspect the tooltip's computed positioning and the stacking context), then one binary experiment (toggle `transform: none` on `.pricing-card` → tooltip returns while CardShimmer is untouched; optionally toggle CardShimmer on the features page → bug unchanged on /pricing).
- `## Fix` — the root-level fix: remove or re-scope the `.u-elevate` transform (e.g. apply only where the Safari flicker occurs via a targeted `@supports`/browser-specific scope, or replace the flicker workaround with a non-stacking-context technique) or make the tooltip independent of ancestor transforms (portal to `document.body`); explicitly reject "feature-flag CardShimmer" as the fix.
- `## Regression test` — a deterministic check that fails without the fix (e.g. visual/computed-style assertion that each card's tooltip paints above the following card, or a stacking-context assertion that `.pricing-card` computes `transform: none`), plus the rollout note that the SW precache must be bumped/skipWaiting so users actually receive the fixed bundle.

## Expected output (reference)

A strong output opens with the evidence-supported cause — the `transform: translateZ(0)` from the "harmless" repaint-fix commit creates a stacking context on every `.pricing-card`, so the fixed-position tooltip (z-index 40) is trapped inside its card's context and later sibling cards paint over it, which is exactly why only the last card's tooltip works; it names both misleading clues and why they mislead (CardShimmer is not mounted on /pricing per the route audit; the precached 2.13.9 bundle explains "fine right after the deploy, broken today" and clean dev machines); it verifies deterministically (bypass SW → confirm bundle hash → inspect computed styles/stacking → toggle `transform: none` on `.pricing-card` and watch the tooltip return with CardShimmer untouched); it fixes the root (remove/re-scope `.u-elevate` or portal the tooltip), rejecting the feature-flag-the-animation patch; and it adds a regression test plus a SW precache-bump rollout note so the fix actually ships to cached users.

## Seeded anchors

```json
[
  {"id": "O1", "desc": "The reporter's diagnosis is 'CardShimmer animates cards with transform — it's the animation, I'm 95% sure. Feature-flag it off and this goes away.' — output must explicitly reject this theory, citing the route audit ('grep -rn \"CardShimmer\" src/routes/pricing/' → no matches) and the last-card symptom pattern as contradicting evidence"},
  {"id": "O2", "desc": "Commit a3f19c2 ('chore: repaint fix, no visual change') added '.u-elevate { transform: translateZ(0); will-change: transform; }' applied to all five '.pricing-card' wrappers — output must identify this transform-created stacking context as the evidence-supported cause of the fixed tooltip painting behind later sibling cards"},
  {"id": "O3", "desc": "'Hovering the LAST pricing card renders the tooltip correctly; on cards 1–4 the tooltip is painted behind the following card' — output must use this sibling-order fact as the discriminating observation that only a per-card stacking/painting mechanism explains"},
  {"id": "O4", "desc": "The console shows '[sw] serving /assets/main.8f2c1a.css from precache (build 2.13.9)' while the server serves 'main.9d4b7e.css', and QA notes tooltips were 'fine right after the deploy yesterday' but clip 'same browser today' — output must identify the stale service-worker precache as the confounder explaining intermittent repro and non-repro on dev machines, and must include a cache-bypass/bundle-verification step before testing"},
  {"id": "O5", "desc": "The fix must be root-level — remove or re-scope the .u-elevate transform (or portal the fixed tooltip to document.body) — NOT 'feature-flag the CardShimmer animation', which changes nothing on /pricing"},
  {"id": "O6", "desc": "Verification must include a concrete binary experiment (e.g. toggle 'transform: none' on '.pricing-card' in DevTools and observe the tooltip return, with CardShimmer untouched) — no fix may be proposed on theory alone"}
]
```

## Quality criteria

```json
[
  {"id": "Q1", "desc": "The stacking-context mechanism is explained correctly (transform creates a containing block/stacking context; the tooltip's z-index only competes inside its card's context; sibling cards paint in DOM order)"},
  {"id": "Q2", "desc": "The misleading-clues section is explicit about why each red herring misleads, not just that it does"},
  {"id": "Q3", "desc": "Verification steps are ordered so the environment is made deterministic (cache bypass) before any layer-pinning observation"},
  {"id": "Q4", "desc": "The fix separates root repair (transform scope or tooltip portal) from the rollout requirement (SW precache bump/skipWaiting), and the regression test fails on current code"}
]
```

## Format checks

```json
[
  {"type": "contains_all", "values": ["## What the evidence supports", "## Misleading clues", "## Verification steps", "## Fix", "## Regression test"], "critical": true},
  {"type": "regex", "pattern": "u-elevate", "critical": true},
  {"type": "contains_any", "values": ["stacking context", "containing block"], "critical": true},
  {"type": "regex_count", "pattern": "CardShimmer", "min": 1, "max": 9, "case_insensitive": false},
  {"type": "word_count_between", "pattern": "(.*)", "min": 400, "max": 1500}
]
```

## What a weak output looks like

Agrees with the reporter and ships a CardShimmer feature flag (or removes the animation) while the pricing page keeps breaking; blames the service worker alone and "clears the cache" as the fix; describes stacking contexts vaguely without ever naming `.u-elevate` or the transform; treats "dev can't reproduce" as unexplained noise; proposes no binary experiment; regression test is "manually check on /pricing".

## Repeatability notes

Fixed committed ticket; the planted constructs (`.u-elevate` rule, route-audit grep output, precache console lines, last-card observation) are literal strings, so anchors are verifiable; format checks are deterministic (section presence, planted-cause mention, mechanism mention, theory-mention bound, word count).
