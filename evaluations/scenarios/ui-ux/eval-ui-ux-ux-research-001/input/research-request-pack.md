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
