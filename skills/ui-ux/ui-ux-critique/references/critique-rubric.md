# Critique Rubric

Supporting material for the ui-ux-critique skill: the ten heuristics with evaluation prompts, the 0–4 severity scale with scoring anchors and factor definitions, the consistency inventory template, the implementation-vs-design classification rules, worked calibration examples, and the report skeleton. When this file and SKILL.md disagree on rubric details, this file is authoritative.

## 1. Heuristic evaluation table

| # | Heuristic | What it means | Evaluation prompts per screen |
|---|---|---|---|
| 1 | Visibility of system status | The system always shows what it is doing | Is every action acknowledged ≤300 ms? Do long operations show progress? Is the current step/position visible? |
| 2 | Match with the real world | Language and models follow the user, not the system | Are terms the user's words (no internal jargon)? Do icons match convention? Is information ordered naturally? |
| 3 | User control and freedom | Users can escape, undo, redo | Is there an obvious exit from every state? Can destructive actions be undone or confirmed? Is "back" behavior predictable? |
| 4 | Consistency and standards | Same thing = same look/word/behavior everywhere | Same element styled identically? Platform conventions respected (ctrl+S, date formats)? Same word for the same object? |
| 5 | Error prevention | Prevent over warn, warn over fix | Are inputs constrained? Destructive actions guarded? Ambiguous selections disallowed? |
| 6 | Recognition over recall | Don't make users remember; show options | Are actions visible rather than memorized? Context carried across screens? Short-term memory load minimized (no >7-item requirements)? |
| 7 | Flexibility and efficiency | Accelerators for experts, defaults for novices | Keyboard shortcuts for frequent actions? Sensible defaults? Recent items/filters remembered? |
| 8 | Aesthetic and minimalist design | Every element earns its place | Irrelevant/rarely-needed info demoted or removed? One clear visual focus? Competing dialogues eliminated? |
| 9 | Recognize, diagnose, recover from errors | Errors in plain language with fixes | Error messages say what happened + why + how to fix? In the user's words? Next to the problem? |
| 10 | Help and documentation | Help exists where needed, answers real questions | Contextual help for complex steps? Searchable docs? Help focused on tasks, not features? |

Evaluation discipline: walk each task flow screen by screen; per screen, run prompts 1–10 (skip prompts provably irrelevant, note the skip). Log only violations of prompts, with a screenshot reference.

## 2. Severity scale 0–4 with anchors

| Severity | Label | Anchor |
|---|---|---|
| 4 | Catastrophic | Blocks task completion for most users; data loss; no workaround. Ship blocker. |
| 3 | Major | Slows or frustrates most users; workaround exists but costly (extra steps, support contact). Fix before launch if in a core flow. |
| 2 | Minor | Slows some users or causes hesitation; easily learned workaround. Fix in normal cadence. |
| 1 | Cosmetic | Polish/consistency issue; no task impact. Batch into polish passes. |
| 0 | Not an issue | Logged observation that fails the violation bar. |

### Severity factors (rate = worst of the three)

1. **Frequency**: every user on every session (high) → occasional (medium) → rare edge case (low).
2. **Impact**: blocks task (high) → slows/frustrates (medium) → cosmetic (low).
3. **Persistence**: recurs every occurrence (high) → intermittent (medium) → one-time (low).

Examples of composition: blocks task + rare path = 3 (not 4). Cosmetic + every user = 1 (not 2). Slows task + recurring = 3 if in a core flow, 2 if peripheral — frequency×impact dominates.

## 3. Consistency inventory template

Build one row per element type; columns: Element | Variant A (screens) | Variant B (screens) | Majority | Finding ID.

| Element | What to compare |
|---|---|
| Primary/secondary buttons | Style, size, label grammar (verb+object) |
| Page titles | Case style, truncation, terminology |
| Date/time formats | One format per context (list vs detail) |
| Empty states | Structure: message + action present? |
| Form field styles | Labels above? Required marks? Help text position? |
| Table patterns | Sort indicators, row density, pagination style |
| Icon usage | One meaning per icon; filled/outline consistency |
| Terminology | Same object = same word (e.g. "workspace" vs "project") |
| Confirmation patterns | Dialog vs inline confirm vs undo usage |
| Feedback toasts | Duration, position, copy style |

Finding rule: ≥2 variants in equivalent contexts = finding, severity 2–3 depending on confusion potential; recommendation = majority pattern, or design-systems token if none holds majority.

## 4. Implementation vs design classification

| Class | Definition | Action |
|---|---|---|
| Intentional adaptation | Difference caused by responsive reflow or documented platform rule | Accept; note in report, no finding |
| Drift | Off-token value: spacing, type, color within tolerance miss | Finding (severity 1–2); fix via tokens |
| Omission | Design shows a state/element missing in build (error, empty, loading, hover) | Finding (severity 2–3; 4 if it blocks a flow) |
| Behavioral mismatch | Interaction differs: validation timing, focus behavior, animation duration | Finding (severity 2–3); verify against interaction-design spec |
| Design defect | Build is correct; the design itself violates a heuristic | Re-log as heuristic finding against the design |

Verification protocol: compare at 1366×768 and 375×667; check all 8 component states (default, hover/focus, active, disabled, loading, success, error, empty); measure drift with devtools, not eyeballs (tolerance: ±2 px spacing, ±0.5 px type — beyond that, log).

## 5. Calibration examples (worked)

1. **Checkout has no loading state; double-click creates two orders.** Impact: blocks (data corruption). Frequency: every fast clicker (~common). Persistence: recurring. → Severity 4 (no workaround; data harm).
2. **"Create" button labeled "Submit" while all other pages say "Create".** Impact: slows (hesitation). Frequency: every visit. Persistence: recurring. → Severity 2. Recommendation: adopt majority verb.
3. **Error toast says "Error 500".** Impact: slows (user retries blindly). Frequency: whenever server errors. Persistence: recurring. → Severity 3 in core flows (violates heuristic 9: no diagnosis or fix). Recommendation: rewrite per microcopy rules.
4. **Settings page uses 20 px gutter; rest of app 24 px.** Impact: cosmetic. Frequency: every visit. → Severity 1; token fix, lint rule.
5. **Date picker rejects keyboard entry; mouse-only.** Impact: slows power users notably. Frequency: all data-entry users. Persistence: recurring. → Severity 2–3 (violates heuristics 5 and 7). Recommendation: allow typed input with format mask.

## 6. Report skeleton

```
# UX Critique Report — [Product/Feature]
- Scope: [screens/flows in] | Out of scope: [list]
- Date / Reviewer(s) / Build version / Method: [heuristic × consistency × verification]
## Executive summary (≤5 bullets)
- Overall state: [X findings: N×sev3+, ...]
- Top 3 risks: ...
## Findings
| ID | Screen | Heuristic | Sev | Description + evidence | Recommendation | Effort |
|----|--------|-----------|-----|------------------------|----------------|--------|
| F01 | ... | H5 | 4 | ... | ... | M |
## Top 5 priority fixes (proposed order + effort band S/M/L)
## Appendix
- Raw notes per pass; screenshots; severity justification per finding ≥2
- Cosmetic items (sev ≤1) listed without full rows
```

## 7. Reviewer rules

1. Two passes minimum, in separate sittings if the scope takes >90 min.
2. Screenshot every finding at the moment of the problem — evidence or it isn't a finding.
3. Rate every finding against the three factors; never rate from memory of the anchors.
4. Recommend concretely ("adopt majority pattern", "add undo toast 5–10 s"), never "improve UX".
5. State what was not reviewed — false confidence is a defect of the report, not just the product.

## 8. Accessibility quick checklist (runs inside pass 4)

1. Focus visibility: every interactive element shows a visible focus indicator ≥3:1 against adjacent colors; keyboard Tab order matches visual order.
2. Contrast: text 4.5:1 (3:1 for ≥24 px or ≥19 px bold); UI borders and icons 3:1 — compute, don't eyeball.
3. Labels: inputs have programmatic labels; icon-only buttons have accessible names; images that carry information have alt text.
4. Target size: ≥24×24 px minimum (WCAG 2.5.8), 44×44 px product standard; inline targets have spacing exceptions checked.
5. Motion: `prefers-reduced-motion` honored; nothing flashes more than 3 times per second (WCAG 2.3.1).
6. Color independence: states readable in grayscale; error/success never signaled by hue alone (WCAG 1.4.1).
7. Reflow at 320 px and 200% zoom: no loss of content or functionality, no horizontal scroll (WCAG 1.4.10).
Violations log with the specific WCAG criterion and the measured value, severity 2–3 normally, 4 if the task is blocked (e.g. keyboard trap).

## 9. Per-pass time budget (medium scope, 5–10 screens)

| Pass | Duration | Output |
|---|---|---|
| 1. Free exploration | 15 min | Surprise list (unstructured) |
| 2. Heuristic evaluation | 30–40 min | 10–20 raw findings with heuristic tags |
| 3. Consistency inspection | 20–30 min | Inventory table + 3–8 findings |
| 4. Implementation vs design | 15–25 min | Classification per difference + a11y checklist |
| Report writing | 20–30 min | Formatted report, top-5, appendix |
Total 100–165 min; scopes larger than 10 screens split into multiple review sessions or weeks.

## 10. Severity edge cases (calibration)

1. **Blocking but rare**: admin-only screen breaks for keyboard users → severity 3, not 4; frequency factor caps it. Flag "fix before that team's next release".
2. **Cosmetic but everywhere**: wrong logo spacing on every page → severity 1; batch, but note the breadth in the description.
3. **Guardrail collisions**: a fix that improves usability but breaks a legal requirement (e.g. mandatory fields) is severity 2 with recommendation "comply + reduce friction around the requirement", never "remove the requirement".
4. **Disputed impact**: if reviewers disagree whether users are actually confused, run the disputed case with 3 users before shipping the rating — measured behavior beats expert estimate.
5. **Security-adjacent UX** (e.g. password field allows paste-disable): log as severity 3 under heuristic 5 with a note to route to security review; UX critique flags, security owns.

## 11. Common violation catalog (per heuristic)

| Heuristic | Most common violations seen in audits |
|---|---|
| H1 Status | Silent async saves; no step indicator in wizards; upload with no progress |
| H2 Real world | Internal nouns in UI ("workspaces" vs user's "projects"); invented icons |
| H3 Control | No undo on delete; dead-end states; back button loses form data |
| H4 Consistency | Two date formats; two button grammars; same action in two places styled differently |
| H5 Prevention | Free-text fields for enumerable values; no double-submit guard; no confirmation on bulk actions |
| H6 Recognition | Hidden actions behind long-press; menu labels that assume training; multi-screen forms without carried context |
| H7 Efficiency | No keyboard paths; no defaults; no recently-used state; identical filters re-entered each visit |
| H8 Minimalism | Marketing paragraphs inside app chrome; settings exposed that <1% touch; competing calls-to-action per screen |
| H9 Errors | "Error 500"; blame language ("you entered…"); errors far from the field |
| H10 Help | Help only in a PDF; tooltips as the only documentation; no help on the hardest screen |

Use the catalog during pass 2 as "what to look for" prompts when a heuristic feels abstract.

## 12. Re-review after fixes (verification loop)

1. Re-review only the screens touched by fixes, using the finding IDs as the checklist — not a fresh full pass.
2. Verify the fix, the fix's side effects (consistency with neighbors), and that no new heuristic violation was introduced.
3. Update the original report in place: status per finding (fixed / partially fixed / open / wontfix-with-reason); never silently edit severities.
4. Closure rule: a core-flow report closes when all severity ≥3 findings are fixed or explicitly accepted by the owner with a date.
5. Re-review duration: ~10–15 min per fixed finding including side-effect check; batch re-reviews weekly rather than per-fix.

