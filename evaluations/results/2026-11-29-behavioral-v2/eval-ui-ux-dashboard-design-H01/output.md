# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:33:01Z_

---

## Assumptions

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

## Metric cards (v0)

**1. Daily Completed Jobs**  
*Definition: Count of jobs with status "completed" between 00:00-23:59 UTC*  
*Comparison: Delta vs prior day (+3 / -12)*  
*Serves decision: Whether to adjust service windows based on historical completion rates*  
*Data status: Nightly batch (requires job status updates from warehouse refresh)*  
*Tags: A5, A4*

**2. Jobs Breaching SLA**  
*Definition: Count of jobs not completed within promised timeframe, filtered by job creation date*  
*Comparison: Delta vs prior day (+2 / -5)*  
*Serves decision: Reassign which jobs before they breach SLA*  
*Data status: Nightly batch (requires job status and promised timeframe data)*  
*Tags: A1, A4*

**3. Active Tickets by Priority**  
*Definition: Count of support tickets not resolved, grouped by high/medium/low priority*  
*Comparison: Delta vs prior day (+1 High / -3 Medium)*  
*Serves decision: Which customer accounts to prioritize follow-up with*  
*Data status: Nightly batch (requires ticket status updates from warehouse refresh)*  
*Tags: A1, A2*

**4. Technician Utilization Rate**  
*Definition: (Jobs completed / Total available technician hours) * 100, averaged across all technicians*  
*Comparison: Delta vs prior day (+5% / -8%)*  
*Serves decision: Which technician teams to schedule additional resources for*  
*Data status: Nightly batch (requires job completion and technician schedule data)*  
*Tags: A1, A4*

**5. Signup-to-First-Job Conversion**  
*Definition: (Users who created a job / Total signups) * 100, for the last 7 days*  
*Comparison: Delta vs 7-day prior period (+2% / -4%)*  
*Serves decision: Whether to adjust onboarding process or customer education*  
*Data status: Live event (uses signup and job_created streams)*  
*Tags: A3, A4*

## L0 layout

**Overview-then-detail plan:**  
The L0 overview contains exactly 5 metric cards (within the 5-7 cap) focusing on the dispatcher's core operational decisions. The COO's executive view and support lead's detailed ticket information will be available through L1 detail views accessed via drill-down links on each card.

**Tile arrangement:**  
- Top row: "Daily Completed Jobs" (largest tile, A5) and "Jobs Breaching SLA" (second largest)
- Middle row: "Active Tickets by Priority" and "Technician Utilization Rate"
- Bottom row: "Signup-to-First-Job Conversion" with sparkline

**Second stakeholder needs:**  
- Dana's executive view will be accessible through a drill-down from "Daily Completed Jobs" showing weekly/monthly trends and revenue impact
- Marcus's detailed ticket information will be accessible through a drill-down from "Active Tickets by Priority" showing ticket details, resolution times, and customer history

**Drill-down rules:**  
All drill-downs preserve the date range and filters of the parent view. When clicking "Jobs Breaching SLA," the detail view maintains the same date filter and shows technician assignments, customer details, and resolution options.

## Open questions

**Q1: Which role actually uses this screen daily? (Resolves A1)**  
*Question: Do dispatchers, support staff, or finance officers check this screen most regularly? What specific tasks do they perform with it?*

**Q2: What time of day do users review operations? (Resolves A2)**  
*Question: Is there a specific time (e.g., 9 AM daily) when users review the previous day's operations? Does this determine our data refresh timing?*

**Q3: What specific metrics does Dana consider essential for her "executive view"? (Resolves A3, A5)**  
*Question: Beyond "THE number," which 2-3 additional metrics would Dana want to see on the main screen?*

**Q4: Which specific metrics does Marcus consider essential for "yesterday's ops picture"? (Resolves A3)**  
*Question: Beyond tickets and stuck jobs, what operational metrics does Marcus need to see on the main screen?*

**Q5: Can we derive ticket status from the live event streams, or do we need nightly batch? (Resolves A4)**  
*Question: Are support tickets tracked in the job_created or signup streams, or do they require a separate data source not mentioned in the thread?*

**Q6: How should we handle the real-time vs nightly batch conflict for the core operational metrics? (Resolves A2, A4)**  
*Question: Given that Marcus prioritizes "yesterday be right over today be approximate," should all operational metrics show yesterday's final numbers rather than today's approximations?*
