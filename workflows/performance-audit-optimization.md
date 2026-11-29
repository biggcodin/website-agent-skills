# Workflow: Performance Audit and Optimization

## Purpose

Measure-first performance improvement: baseline capture, bottleneck
diagnosis, ordered fixes with per-fix verification, and budget enforcement
to prevent regression.

## Trigger conditions

- "Site is slow", Core Web Vitals failing, pre-launch perf gate, budget
  setup, post-incident performance regression.

## Required inputs

| Input | Required? | Source if missing |
|-------|-----------|-------------------|
| Target URL(s) or app | yes | ask |
| Field data source (CrUX/RUM) | no | lab measurement, stated limitation |
| Device/network profile to optimize for | no | mid-tier mobile default |

## Skill sequence

| # | Skill | Phase | Produces |
|---|-------|-------|----------|
| 1 | web-performance-analysis | baseline | metrics + waterfall evidence |
| 2 | core-web-vitals | diagnose | metric-specific root causes |
| 3 | asset-optimization | fix | asset findings + changes |
| 4 | rendering-performance | fix | runtime findings + changes |
| 5 | caching-strategies | fix | caching architecture changes |
| 6 | web-performance-analysis (re-run) | verify | per-fix delta evidence |

One fix at a time where practical (attribution); re-measure after each.

## Decision points

- Metric already "Good" → stop optimizing; record budget to hold the line.
- Fix requires removing a feature/third-party script → user approval first.
- TTFB dominant → escalate to backend/infra owner with evidence; do not
  fake server problems with client workarounds.

## Deliverables

- Before/after metric table; root-cause explanations; implemented fixes
  list; performance budget definition; CI budget check setup.

## Verification

- Each claimed improvement shows measured delta (field or lab proxy,
  honestly labeled).
- No other metric regressed beyond noise after each change.

## Error handling

- No field data for low-traffic pages → lab results only, stated clearly.
- Measurement tool failure → alternate tool (PSI vs Lighthouse CLI) with
  version/profile recorded.

## Completion criteria

- Targets met or remaining gap quantified with next actions; budget
  enforced in CI; report delivered.
