---
name: ui-ux-critique
description: >-
  Runs structured design reviews: heuristic evaluation based on Nielsen's ten
  usability heuristics, consistency inspection across screens, implementation
  versus design verification, severity rating on a 0-4 scale, and a standard
  findings report format. Use when auditing an existing product or prototype
  for usability problems, reviewing a build against designs, preparing a
  pre-launch quality review, or producing a prioritized list of UX defects.
license: MIT
metadata:
  domain: ui-ux
  version: "1.1.0"
  author: website-agent-skills
  tags: ux-critique, heuristic-evaluation, usability-audit, severity-rating, design-review, genericness-check
  related: interaction-design, visual-hierarchy, ux-research
---

# UI/UX Critique

This skill produces a professional-grade design review without users: a heuristic evaluation walking the ten usability heuristics, a consistency inspection across screens, an implementation-versus-design verification pass, and a findings report where every issue carries a severity 0–4 rating, evidence, and a recommendation. It complements rather than replaces research — expert review finds different defects than user testing. For interaction-level specs that fixes should conform to, see interaction-design; for layout rules, visual-hierarchy. The full rubric with scoring anchors lives in [references/critique-rubric.md](references/critique-rubric.md).

## When to use

- Pre-launch or pre-handoff review of a feature, page, or whole product.
- A build needs verification against designs (pixel/behavior parity).
- Quick quality gate when no budget exists for user testing.
- Triaging "the app feels off" complaints into concrete, ranked defects.
- Trigger keywords: design review, heuristic evaluation, usability audit, consistency check, severity, findings report, QA critique, expert review.

## When not to use

- Discovering whether users can complete tasks at all — only ux-research (usability testing) answers that; critique finds likely problems, not measured behavior.
- Designing new interaction specs — that is interaction-design work.
- Measuring conversion lift — conversion-design experiments, not inspection.

## Prerequisites

- Scope definition: flows/screens in and out (a full-product audit without scope produces shallow coverage).
- Access: a working build (staging or local), designs (if any exist), and the ability to screenshot.
- The rubric: [references/critique-rubric.md](references/critique-rubric.md) with heuristics table and severity anchors.
- 90–120 minutes of uninterrupted time for a medium scope (5–10 screens); two reviewers double coverage but must debrief to merge findings.

## Procedure

1. **Define scope and tasks**: list 5–8 core tasks for the in-scope flows ("sign up", "invite teammate", "export report"). Every screen reachable during those tasks is in scope; log unreachable screens as out-of-scope, not as findings.
2. **First pass — free exploration** (15 min): walk all tasks cold, no rubric. Note surprises only; this pass catches "feel" problems the structured pass later rationalizes away.
3. **Second pass — heuristic evaluation**: walk each task again, this time checking each of the 10 heuristics per screen (full table in the rubric reference): visibility of system status; match with the real world; user control and freedom; consistency and standards; error prevention; recognition over recall; flexibility and efficiency; aesthetic and minimalist design; help users recognize/recover from errors; help and documentation. Log an issue when a screen violates a heuristic — cite the exact screen state and what you observed.
4. **Third pass — consistency inspection**: build a screen inventory table (element × screens): button styles, page titles, date formats, empty states, spacing patterns, terminology (same object = same word everywhere). Any element with ≥2 variants in equivalent contexts is a finding; prefer the majority pattern as the recommendation.
5. **Fourth pass — implementation vs design verification** (only if designs exist): compare side by side at 1366×768 and 375×667. Classify each difference: intentional adaptation (responsive reflow — acceptable), drift (spacing/type off-token — finding), or omission (state/element missing — finding). Verify all 8 interaction states exist per component (interaction-design matrix).
6. **Rate severity for every finding** using the 0–4 scale with the three factors (anchors in the rubric): frequency (every user / common / rare), impact (blocks task / slows task / cosmetic), persistence (recurring / one-off). Rating = worst of the three factor levels; a blocking-but-rare bug is not severity 4.
7. **Deduplicate and cluster**: merge duplicates found under different heuristics; keep one canonical finding per problem with all heuristic tags. Expect 20–40 raw findings for a 5–10 screen scope, deduplicating to 12–25.
8. **Write the report** in the standard format: header (scope, date, reviewer, method, build version); executive summary (≤5 bullets: overall state + top 3 risks); findings table sorted by severity descending (columns: ID, screen, heuristic(s), severity, description with evidence screenshot ref, recommendation); top-5 priority fixes; appendix (raw notes). Findings with severity ≤1 go in the appendix only.
9. **Calibrate with a second opinion when possible**: one other reviewer rates the top 5 findings; disagreement ≥2 severity levels gets re-rated against the anchors together.
10. **Deliver with a decision ask**: proposed fix order for the top 5, estimated effort band per fix (S <2 h / M <2 d / L >2 d), and what was NOT reviewed — scope honesty prevents false confidence.

### Genericness check (fifth pass)

Walk the screens once more looking only for AI-generic design — work that
looks competent but interchangeable. Flag (adapted from the calibration
lists in anthropics/skills frontend-design, Apache-2.0, and
Leonxlnx/taste-skill copy-lint, MIT):

- Default-looking palettes: cream + terracotta, dark background + acid
  green, purple gradients — the tell is the specific recurring combo, not
  any single color.
- Template chrome: ALL-CAPS eyebrow labels, decorative middle dots, `→`
  arrows in headings, uniform border radius on everything.
- Layout monotony: every section is a 3-column card grid; no single
  element carries visual boldness ("spend your boldness in one place" —
  a design where nothing is bold is usually a template).
- Generic copy: stock phrases ("seamless experience", "empower",
  "unlock the power of"), virtue words asserting sincerity instead of
  showing facts, invented specificity (fake numbers, unnamed
  "customers love us"), and any sentence a competitor could publish
  unchanged (the swap test).
- Font defaults: Inter/Roboto as the only deliberate choice with no
  pairing rationale.

Each genericness finding cites the exact screen and the recurring
pattern; one instance is a Nit, a site-wide pattern is Major (it reads
as untrustworthy to users who see dozens of such sites).

### Worked findings rows

| ID | Screen | Heuristic | Sev | Description + evidence | Recommendation | Effort |
|---|---|---|---|---|---|---|
| F01 | Checkout | H5, H9 | 4 | Double-click submits two orders; no in-flight disable (reproduced 2/2 attempts, screenshots ref) | Disable button during request; add idempotency key | M |
| F02 | All tables | H4 | 2 | Dates shown as "2024/03/05" on 3 screens, "Mar 5" on 2 others | Adopt ISO in data views, locale in prose; add token/rule | S |
| F03 | Onboarding | H1 | 3 | 4-step wizard shows no progress; pilot users asked "how many steps left?" | Add "Step x of 4" + progress indicator | S |

### Pre-flight checklist

- [ ] Scope sentence approved (flows in, flows out)
- [ ] Working build reachable; screenshots possible
- [ ] 5–8 core tasks listed
- [ ] Rubric open: [references/critique-rubric.md](references/critique-rubric.md)
- [ ] Time blocked: 90–120 min for medium scope
- [ ] Second reviewer optional but recommended for the top-5 rating

## Decision guidance

| Finding type | Evidence required | Typical severity | Recommendation style |
|---|---|---|---|
| Task-blocking defect | Steps to reproduce | 4 | Fix now, before any polish work |
| Repeated confusion point | Screen state + what's ambiguous | 3 | Redesign element per interaction-design |
| Inconsistent element | Inventory row with ≥2 variants | 2–3 | Adopt majority pattern; add to design-systems backlog |
| Missing state (empty/error/loading) | Component state matrix gap | 2–3 | Fill matrix; implement |
| Off-token spacing/type drift | Side-by-side measurement | 1–2 | Token fix; lint rule |
| Cosmetic alignment issue | Screenshot annotation | 0–1 | Batch into polish pass |
| A11y violation (contrast, focus, labels) | Tool output + threshold | 2–3, 4 if blocking | Fix per accessibility standards |

| Review condition | Method choice |
|---|---|
| No designs exist | Heuristic + consistency passes only |
| Designs exist, build staged | All four passes including verification |
| Prototype only, no build | Heuristic pass on prototype; defer verification |
| Time <45 min | Top-5 heuristic screeners only (task-blocking, error recovery, missing states) |

## Verification

- Every finding cites a screen state and heuristic; zero findings without evidence references.
- Every severity justified against the rubric anchors (one line each in the appendix).
- Consistency inventory table complete for in-scope screens; ≥2-variant rows all have findings or documented rationale.
- Report follows the standard format; executive summary ≤5 bullets; findings sorted by severity.
- Out-of-scope areas listed explicitly in the header.
- If second reviewer participated: disagreements ≥2 levels re-rated and resolved.

## Failure handling

- Findings flood (50+ for small scope): you are logging observations, not issues — apply the violation bar ("would this slow or block a motivated first-time user?"); re-rating usually lands at 12–25.
- No designs exist for comparison: skip pass 4; consistency inspection becomes the de facto design reference — recommend the majority pattern per element.
- Reviewer fatigue after pass 3: schedule passes in separate sessions (max 2 per sitting); a tired reviewer rates severity 1 items as 3.
- Stakeholders dismiss severity ratings: replay the anchor definitions from the rubric; if the dispute is about impact, run the disputed case with 3 users — measured behavior outranks expert opinion.

## Limitations

- Expert review finds "likely" problems; it cannot measure task success or time — pair with usability testing for high-stakes launches.
- Single-reviewer consistency judgments risk blind spots for product-specific conventions; verify against design-systems docs when they exist.
- The 0–4 scale compresses nuance; use the three severity factors, not a raw number, when communicating urgency.

## Completion criteria

- Report delivered in the standard format with deduplicated, severity-sorted findings.
- Top-5 priority fixes have owners and effort bands; fix order proposed.
- Scope boundaries and unreviewed areas stated in the report header.
- Raw notes and screenshots archived with the report for follow-up verification.

Cross-reference: [../../../standards/ui-ux-standards.md](../../../standards/ui-ux-standards.md) for the conventions critique enforces, and [../../../standards/accessibility-standards.md](../../../standards/accessibility-standards.md) for the accessibility checks embedded in pass 4.
