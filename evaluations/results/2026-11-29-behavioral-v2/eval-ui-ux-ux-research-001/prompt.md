# Verbatim prompt sent to the model

## System

You are an AI agent executing skills from a professional skills library. You will be given the full content of one or more SKILL.md files and a concrete task with real input. Apply the skill's procedure, decision guidance, and output requirements faithfully. Produce only the requested output - no meta-commentary about being an AI or about this prompt.

## User

## Skill(s) you must apply

### SKILL: ui-ux/ux-research
```markdown
---
name: ux-research
description: >-
  Plans and conducts lightweight UX research: research plans, interview and
  survey design, usability test scripts, affinity synthesis, personas, and
  jobs-to-be-done outputs, plus guerrilla methods for low-budget contexts.
  Use when a task involves understanding user needs, validating design
  decisions, recruiting participants, running discovery interviews, usability
  testing, or synthesizing findings before building features.
license: MIT
metadata:
  domain: ui-ux
  version: "1.0.0"
  author: website-agent-skills
  tags: ux-research, interviews, surveys, usability-testing, personas, jtbd, synthesis
  related: user-journey-mapping, conversion-design, ui-ux-critique
---

# UX Research

This skill defines a lightweight, budget-independent UX research method that an agent can execute end to end: choose a method, write a plan, recruit, run sessions, synthesize raw notes into evidence-backed findings, and produce one concrete artifact (persona, jobs-to-be-done statement, or findings report). Every recommendation includes sample sizes, durations, and quality thresholds so output is reproducible without a professional research team. For turning findings into flow diagrams, use user-journey-mapping; for evaluating an existing interface without users, use ui-ux-critique.

## When to use

- Before building a new feature, page, or flow when user needs or mental models are unverified.
- When stakeholders disagree about user behavior and need direct evidence.
- To validate a prototype before committing engineering effort.
- To build or refresh personas and jobs-to-be-done statements.
- Trigger keywords: research plan, user interview, survey, usability test, screener, affinity map, persona, JTBD, discovery, guerrilla testing.

## When not to use

- When analytics already answers a quantitative question precisely — query the data first, then interview to explain it.
- When the team needs statistical proof that A beats B — that is experiment design, covered by conversion-design.
- When the goal is expert inspection of an existing interface with no users available — use ui-ux-critique instead.
- When the team cannot commit to even one 5-participant round — then ship behind a flag and test post-launch, or run the 5-second test variant below.

## Prerequisites

- A research question phrased as one falsifiable sentence, e.g. "Can a first-time visitor import a recipe without onboarding?"
- Access to 5+ participants meeting the screener criteria (or a hallway/DM channel for guerrilla rounds).
- A notes template with three columns: Observation (what happened) | Verbatim (exact quote) | Interpretation (your hypothesis).
- A consent line if recording: state purpose, duration, retention, and get explicit verbal or written agreement.
- 20–30 minutes per session of uninterrupted time; sessions over 60 minutes produce degraded data.

## Procedure

1. **Write the research plan** (max 1 page): research question, method, participant criteria, sample size, session script, output format, deadline. Do not start recruiting before the plan exists.
2. **Pick the method** using the decision table below. Default when unsure: moderated usability test of the current flow.
3. **Build a screener of 3–5 questions** and exclude: (a) anyone working at your company or competitor, (b) anyone who has built a similar product, (c) anyone outside the target segment definition. Ask about past behavior ("How many times did you do X in the last month?") not hypothetical intent.
4. **Pilot the script with 1 person.** Rewrite any question that gets a yes/no answer, any question containing UX jargon ("workflow", "navigation"), and any leading phrasing ("Did the page feel confusing?").
5. **Run sessions.** Interview: 30–45 min. Usability test: 20–30 min, 3–5 tasks, think-aloud protocol. 5-second test: 15 s exposure, then 3 questions — "What is this page for?", "What can you do here?", "Who is it for?".
6. **Take notes live in the three-column template.** Record verbatim quotes in the user's own words; interpretations must be marked as such.
7. **Synthesize within 48 hours** while memory is fresh: write each observation on one line, cluster similar lines into 5–15 groups, name each cluster as a finding, then rank clusters by how many participants contributed (2+ = real finding; 1 = observation to watch).
8. **Produce one output artifact**: findings report (findings + severity + recommendation), persona (max 1 page, labeled "provisional" if based on <10 interviews), or 2–3 JTBD statements in the format: "When [situation], I want to [motivation], so I can [expected outcome]."
9. **Close with max 5 next actions**, each with an owner and a target date.

**Decision point — budget tiers:** Budget > 0 → offer an incentive of 15–50 USD/€ for 30-min sessions. Budget = 0 → guerrilla mode: hallway intercepts or 5-second tests in relevant communities; still respect the screener, skip recording, keep sessions under 10 minutes.

## Decision guidance

| Question type | Method | Sample size | Time | Output |
|---|---|---|---|---|
| Can users complete task X? | Moderated usability test | 5 per round × 2 rounds | 25 min/session | Completion rate, severity-ranked issues |
| Why do users behave this way? | 1:1 depth interview | 5–8 | 40 min | JTBD statements |
| How do users mentally group X? | Open card sort | 15–20 | 15 min | Category clusters, candidate IA |
| Which label do users prefer? | Closed card sort | 20+ | 10 min | % agreement per label |
| Do people grasp this page instantly? | 5-second test | 10–15 | 2 min each | Recall accuracy |
| How common is behavior X? | Survey | ≥100 directional; ≥385 for ±5% @ 95% CI | Survey ≤5 min | Prevalence % |
| What changed after launch? | Same method as before, same questions | Same as baseline | Same | Delta vs baseline |

## Verification

- Every finding cites ≥2 evidence points (quotes or observations); findings with 1 citation are marked "signal, not finding".
- The script contains zero leading questions and zero jargon words.
- Sample sizes match the decision table; no survey conclusion drawn from N < 100.
- Synthesis was done within 48 h of the last session.
- The output artifact is ≤1 page and readable by someone who attended zero sessions.

## Failure handling

- Recruitment stalls: relax to "has done the target activity once in the last 6 months", add incentive, or widen one criterion at a time — never drop all criteria.
- Sessions yield shallow answers: switch to critical-incident recall ("Walk me through the last time you did X") instead of hypotheticals.
- Stakeholders dispute findings: replay 2–3 raw clips or quotes; never argue with averages.
- Results contradict expectations: report them anyway; confirmation is not the goal, and a contradicted assumption is the most valuable possible finding.

## Limitations

- 5 participants surface ~85% of frequent usability problems but miss rare-path issues; do not claim completeness.
- Guerrilla rounds over-sample comfortable, available, often technical people — label the bias in the report.
- Personas built from <10 interviews are hypotheses; do not use them to make irreversible product decisions.
- Surveys measure stated behavior, which diverges from actual behavior; pair with usage data when stakes are high.

## Scripts and templates

### Interview script skeleton (40 min)

1. Warm-up (3 min): "Tell me about your role" — establishes context; never mention the product first.
2. Context (7 min): "Walk me through a recent time you [did the target activity]" — past behavior only.
3. Deep dive (15 min): follow their story; probe with "What happened next?", "What did you expect to see?", "Show me on your setup."
4. Reaction (10 min): show the artifact/prototype LAST; ask "What would you do here?" — never "Do you like it?"
5. Wrap (5 min): "If you could change one thing?", "Anything I should have asked?"; confirm consent for quoting them.

### Usability task template

| Field | Rule | Example |
|---|---|---|
| Task wording | Goal-oriented, no UI words ("click", "menu") | "Import a recipe from a page you have open." |
| Success criteria | Observable, time-boxed | Recipe appears in library within 2 min without help |
| Abandon rule | Stuck threshold, then assist | Stuck >3 min → mark as assist, move to next task |
| Data recorded | Per task | Time, path, assists (0–2), verbatims, success Y/N |

## Completion criteria

- Research plan, raw notes, synthesis (affinity clusters), and one output artifact all exist.
- Every finding has linked evidence; every recommendation names an owner.
- The report states method, sample size, dates, and known biases in a header block.
- A follow-up decision (build / change / drop / research more) is recorded per finding.

Cross-reference: [../../../standards/ui-ux-standards.md](../../../standards/ui-ux-standards.md) for how research evidence feeds design decisions.

```

## Task
The PM's research request for the Mealrail import flow
(`input/research-request-pack.md`) is methodologically broken. Using the
ux-research skill, turn it into a corrected 1-page research plan: rewrite
the vague request into one falsifiable research question, pick the method
and sample size from the decision table, fix the recruiting plan, repair
the script (no leading questions, no jargon, no yes/no, past behavior
only), and reject what cannot work with the skill's thresholds.

## Input

### File: input/research-request-pack.md
```
# Research request — Mealrail recipe import flow

From: Priya (PM) · 2025-11-21 · Needed before the roadmap meeting on
2025-12-12.

## What the stakeholder asked for (verbatim)

"We shipped the new recipe import flow two weeks ago. Find out what users
think of the new import flow — run a survey of 30 users so we can put
'users love it' in the launch blog post. Budget is $0, so no incentives.

For recruiting: pull from our Slack #community channel, and Maya (founder)
will DM two friends who already agreed to take part. Ravi and I are both
PMs and Dex is an engineer — the three of us will also take the survey to
boost the numbers."

## Draft interview script (attached by Priya, "20 minutes")

- S1: "Do you like the new import flow?"
- S2: "How confusing do you find the ingredient parsing?"
- S3: "Would you use a weekly meal-scheduling feature if we built it?"
- S4: "How does the navigation workflow feel to you?"
- S5: "On a scale of 1–10, how likely are you to recommend Mealrail?"
- S6: "Is there anything else you'd like to share?"

## Underlying questions the team actually needs answered

1. Can home cooks import a recipe from a real blog URL without help, and
   where does the flow break? (The import flow shipped two weeks ago;
   support has 17 tickets mentioning "import".)
2. What proportion of active users import recipes weekly? (This decides
   whether we invest in bulk import — engineering estimate: 6
   engineer-weeks.)

## Data and definitions already available

- Analytics event `recipe_import_completed` (user_id, timestamp,
  source_url) has been tracked since March. The data team can pull weekly
  import frequency per active user within one working day.
- Segment definition (from the 2025 ICP doc): "Home cooks who plan meals
  for 2+ people and have imported at least one recipe in the last 6
  months."

## Constraints

- Budget: $0 — no incentives can be paid.
- Sessions must fit 18:00–21:00 on weekdays (participants are working
  parents; evenings only).
- Findings are due 2025-12-10, two days before the roadmap meeting.
- Note from legal: recording is acceptable with verbal consent;
  recordings are deleted after 30 days.

```

## Required output
A Markdown document with exactly these sections:

1. `## Research question` — exactly one falsifiable sentence on its own
   line immediately after the heading.
2. `## Method and sample` — labeled lines: `Method:` (chosen from the
   decision table for the question type), `Sample size:` (justified by
   the table, e.g. 5 per round × 2 rounds), `Sessions:` (duration),
   `Budget tier:` (Budget = 0 → guerrilla mode: community intercepts,
   sessions under 10 minutes, skip recording, screener still applies).
3. `## Screener` — 3–5 questions plus an explicit exclusion list (company
   and competitor employees; builders of similar products; anyone outside
   the segment definition).
4. `## Script` — rewritten questions derived from S1–S6's information
   goals: past-behavior phrasing ("walk me through the last time…"), no
   leading phrasing, no yes/no, no UX jargon; include the 1-person pilot
   note.
5. `## Notes and synthesis` — the three-column note template (Observation
   | Verbatim | Interpretation), the 48-hour synthesis rule, and the
   finding threshold (≥2 citations; 1 citation = signal, not finding).
6. `## Rejected approaches` — why the N=30 survey cannot support "users
   love it" (survey conclusions need ≥100 directional and liking is not
   measured by an N=30 survey), why insider/founder-friend recruiting is
   excluded, and where the weekly-import prevalence question should be
   answered instead (query the existing analytics event first).

