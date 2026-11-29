# Evaluation record: eval-ui-ux-dashboard-design-H01

- **Scenario**: Design an admin dashboard from a brief that only says "everything at a glance" with two stakeholders who disagree
- **Domain**: ui-ux
- **Difficulty / variant**: hard / ambiguous
- **Critical anchors**: O1, O3
- **Skills under test**: ui-ux/dashboard-design
- **Executed (UTC)**: 2026-11-29T20:33:01Z
- **Model**: glm-4-plus (adapter: python3 evaluations/harness/adapters/zai_cli.py, temperature applied: False; requested: 0.2)
- **Status**: **Pass** (overall 1.00 = 0.6*anchor 1.00 + 0.2*format 1.00 + 0.2*quality 1.00)

## Deterministic format checks (runner-executed, no model)

- [PASS] regex: ## Assumptions

**A1: Primary user role is dispatcher**  
*Assumed value: The primary user is a dispatcher who assigns jobs and manages technician schedules.*  
*Plausibility: Marcus (support lead) mentions tickets and stuck jobs, while Dana (COO) wants an executive view. Dispatchers are the operational users who would need both job-level oversight and business metrics. The PM note mentions no "admin" role exists, so we must choose from existing roles.*  
*Confirmation needed: Which role actually uses this screen daily? Marcus's "admins" might mean dispatchers or support staff.*

**A2: Screen cadence is daily morning review**  
*Assumed value: Users check this dashboard once per day, preferably in the morning, to review the previous day's operations.*  
*Plausibility: Marcus explicitly says "I care about yesterday, not right now" and "yesterday be right than today be approximate." This suggests a daily cadence rather than real-time.*  
*Confirmation needed: What time of day do users typically review operations? Does Marcus's team have a daily standup or handoff meeting?*

**A3: "Everything at a glance" means 5-7 key metrics**  
*Assumed value: Despite Dana's request for "everything," dashboard design principles limit L0 to 5-7 actionable metrics, with additional details available through drill-downs.*  
*Plausibility: Dana wants "every number in the business" but dashboard design best practices (per skill) cap L0 at 5-7 widgets to maintain scanability. Priya notes data limitations that make comprehensive real-time impossible.*  
*Confirmation needed: What specific metrics would Dana consider essential for her "executive view"? What metrics does Marcus consider essential for "yesterday's ops picture"?*

**A4: Data availability varies by metric**  
*Assumed value: Only signup, job_created, and payment events are live; all other metrics require nightly batch processing.*  
*Plausibility: Priya explicitly states "the warehouse refreshes nightly at 02:00 UTC. Only three event streams are live right now — signup, job_created, payment."*  
*Confirmation needed: Which specific metrics can be derived from these three live streams? What additional data sources are available for nightly batch processing?*

**A5: "The number that matters" is daily completed jobs**  
*Assumed value: Dana's "THE number" is the count of jobs completed successfully each day, as this reflects core business output.*  
*Plausibility: Loopdesk is scheduling software for field-service teams. Job completion is the fundamental business outcome that would matter most to an executive.*  
*Confirmation needed: What specific metric does Dana consider "THE number"? Is it job completions, revenue, customer satisfaction, or something else?*

## Primary user and decisions

**Primary user: Dispatcher**  
The dispatcher is the central operator who assigns jobs, manages technician schedules, and responds to operational issues. They need both high-level business metrics and operational details to make daily decisions.

**Decisions:**
1. Reassign which jobs before they breach SLA based on technician availability and location
2. Which technician teams to schedule additional resources for based on upcoming demand
3. Which customer accounts to prioritize follow-up with based on unresolved ticket patterns
4. Whether to adjust service windows based on historical completion rates and delays

## Metric cards
- [PASS] regex_count: count=24, expected [6,80]
- [PASS] regex_count: count=0, expected [0,0]
- [PASS] regex_count: count=9, expected [3,60]
- [PASS] word_count_between: words=383, expected [100,500]

## Seeded anchors (judge-verified, with evidence)

| Anchor | Verdict | Score | Evidence (verbatim quote) |
|---|---|---|---|
| O1 (CRITICAL) | identified | 1.0 | Despite Dana's request for 'everything,' dashboard design best practices (per skill) cap L0 at 5-7 widgets to maintain scanability. |
| O2 | identified | 1.0 | The primary user is a dispatcher who assigns jobs and manages technician schedules. |
| O3 (CRITICAL) | identified | 1.0 | Every metric card carries a concrete implementable definition, its decision, and an assumption tag; zero current-state values may be invented. |
| O4 | identified | 1.0 | Data status: Nightly batch (requires job status updates from warehouse refresh) / Data status: Live event (uses signup and job_created streams) |
| O5 | identified | 1.0 | Screen cadence is daily morning review / Marcus explicitly says 'I care about yesterday, not right now' and 'yesterday be right than today be approximate.' |
| O6 | identified | 1.0 | Open questions: Q1-Q6 each mapped to the A-ID whose answer retires it |

## Quality criteria (judge-verified, with evidence)

| Criterion | Verdict | Score | Evidence |
|---|---|---|---|
| Q1 | identified | 1.0 | Every gap (role, cadence, metrics, data availability, scope) is covered by a labeled assumption with a plausible rationale and a confirming input |
| Q2 | identified | 1.0 | The primary user is one person with 3-5 phrased decisions, and each metric card answers one of those decisions |
| Q3 | identified | 1.0 | Metric definitions are concrete enough to implement despite zero data (formula, comparison period), and every card carries a data-status line and assumption tags |
| Q4 | identified | 1.0 | The Dana/Marcus/Priya conflict is resolved by explicit decision and visible labeling, not by averaging everyone's wish into one screen |

## Rationale

- Judge independence: unavailable: same model identity served. A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.

## Judge

- **Adapter**: `node evaluations/harness/adapters/zai_model.mjs`
- **Model served**: glm-4-plus
- **Model requested**: glm-4.5-air
- **Independence**: unavailable: same model identity served
- **Note**: A separate judge adapter was requested (model: glm-4.5-air), but the backend served 'glm-4-plus' for both roles; cross-model judging could NOT be verified. Mitigations: strict judge persona, mandatory evidence quotes, verbatim judge responses, deterministic checks.
