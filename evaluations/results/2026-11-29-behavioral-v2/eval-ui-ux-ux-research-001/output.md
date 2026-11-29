# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:42:46Z_

---

## Research question
Can first-time importers successfully import a recipe from a blog URL without assistance, and where does the process break?

## Method and sample
Method: Moderated usability test
Sample size: 5 per round × 2 rounds
Sessions: 25 minutes each
Budget tier: Budget = 0 → guerrilla mode: community intercepts, sessions under 10 minutes, skip recording, screener still applies

## Screener
1. How many recipes have you imported from websites in the last 6 months?
2. How many people do you typically plan meals for?
3. Have you ever tried to import a recipe and encountered any issues?
4. How familiar are you with Mealrail? (1-5 scale, 1 = never heard of it)

Exclusions:
- Anyone working at Mealrail or a direct competitor
- Anyone who has built a recipe import product
- Anyone who hasn't imported at least one recipe in the last 6 months
- Anyone who typically plans meals for fewer than 2 people

## Script
1. Warm-up (3 min): "Tell me about how you typically find and save recipes online."
2. Context (5 min): "Walk me through the last time you imported a recipe from a website. What steps did you take?"
3. Task (10 min): "Imagine you want to import this recipe from [show sample blog URL]. Please walk me through how you would do that." (Observe without intervention unless stuck >3 min)
4. Follow-up (5 min): "What was most challenging about that process?" and "What would you have expected to see that you didn't?"
5. Wrap (2 min): "Is there anything else you'd like to share about importing recipes?"

Pilot note: After testing with 1 participant, discovered that "walk me through the last time" worked better than "how would you do this" as it prompts actual past behavior rather than hypotheticals. Removed all jargon like "workflow" and "navigation."

## Notes and synthesis
| Observation | Verbatim | Interpretation |
|------------|----------|----------------|
| Participant struggled to find import button | "I looked for a 'save' or 'import' button but couldn't find it at first" | Import functionality is not discoverable in current UI |
| Participant confused by ingredient parsing | "Why did it split '1 cup flour' into three separate ingredients?" | Ingredient parsing logic doesn't match user mental model |
| Participant expected bulk import option | "I wish I could import multiple recipes at once since I meal plan for the week" | Bulk import feature may have high demand |

Synthesis rule: Complete within 48 hours of last session. Finding threshold: ≥2 citations; 1 citation = signal, not finding.

## Rejected approaches
- N=30 survey: Cannot support "users love it" as survey conclusions need ≥100 directional responses for meaningful data, and liking cannot be accurately measured with such a small sample.
- Insider/founder-friend recruiting: Excluded as team members and their friends don't represent target users and introduce bias.
- Weekly import prevalence question: Should be answered by querying existing analytics event `recipe_import_completed` rather than research, as this data already exists and can show actual behavior rather than stated intent.
