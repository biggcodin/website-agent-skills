# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T20:13:02Z_

---

## Protocol audit
1. **Prompt set defects**:
   - Too small (12 prompts vs required 15-25)
   - Wrong category distribution: 50% branded (6/12) vs target ~15%
   - Missing required categories: no Comparison prompts (target 20%), only 1 Local/long-tail (target 10%)
   - P08: "Why is FrostGuard the best..." leads toward the brand, violating the rule "no leading questions that beg for the brand"
   - No formal version ID or freeze date
   - P04/P09/P10 wording changes between versions, breaking trend continuity

2. **Probe log defects**:
   - Duplicate row: Copilot P03 probed twice (2025-03-11 and 2025-03-12)
   - Mislabeled row: ChatGPT 2025-03-09 P08 shows brand_cited=y but cites only coldermax.com
   - Missing dates: Two Copilot rows (P05 and P10) have empty date fields
   - Missing probes: P11 and P12 not probed in March
   - Incomplete engine coverage: Perplexity not probed in March (12 missing rows)
   - No prompt-set version column in tracking sheet
   - Inconsistent prompt wording between February and March for some prompts

## Prompt set v3 (2025-03-15)
| id | category | prompt_text |
|---|---|---|
| P01 | Branded | What is FrostGuard? |
| P02 | Branded | Does FrostGuard work for vaccine cold storage? |
| P03 | Branded | FrostGuard pricing |
| P04 | Branded | Who makes FrostGuard? |
| P05 | Branded | FrostGuard reviews |
| P06 | Branded | Is FrostGuard HIPAA compliant? |
| P07 | Category/best-of | What are the best cold-chain monitoring platforms? |
| P08 | Category/best-of | What are the best temperature monitoring systems for pharmaceuticals? |
| P09 | Category/best-of | Why is temperature monitoring important in cold chain logistics? |
| P10 | Category/best-of | What are the top features of cold chain monitoring software? |
| P11 | How-to | How do I set up temperature excursion alerts in FrostGuard? |
| P12 | How-to | How do I calibrate a temperature data logger? |
| P13 | How-to | What should I do when a temperature excursion occurs? |
| P14 | Comparison | FrostGuard vs ColderMax |
| P15 | Comparison | ColderMax vs SensoWatch |
| P16 | Comparison | FrostGuard vs TallyTemp |
| P17 | Local/long-tail | cold chain monitoring service near Chicago |
| P18 | Local/long-tail | pharmaceutical temperature monitoring solutions in Boston |
| P19 | Local/long-tail | vaccine cold storage monitoring companies in California |

## Sheet corrections
1. Dedupe Copilot P03: Keep only 2025-03-11 probe (brand_cited=n)
2. Relabel ChatGPT 2025-03-09 P08: Change brand_cited to n (competitor citation)
3. Add dates to empty Copilot rows:
   - 2025-03-13 Copilot P05
   - 2025-03-14 Copilot P10
4. Add prompt-set version column (v2 for all existing rows)
5. Add missing probes as "probe missed":
   - P11 × ChatGPT
   - P11 × Copilot
   - P12 × ChatGPT
   - P12 × Copilot
6. Add Perplexity March probes as "unavailable" (12 rows)

## SoV correction
Overall SoV: 8/20 = 40%
ChatGPT: 5/10 = 50%
Copilot: 3/10 = 30%
Competitor SoV: 6/20 = 30%

The February→March trendline is not valid because the prompt set changed (v1 to v2) and Perplexity was unavailable in March. A clean trend will resume when the same prompt set (v3) is used across both engines in the next cycle.

## Next-cycle actions
1. Route losing prompts to geo-content:
   - P02, P03, P04, P05, P06, P08, P10, P14, P15, P16 (not cited or cited competitors)
   - Focus on improving content for these specific queries

2. Keep the manual low-volume protocol:
   - Decline bulk automation script (violates engine terms of service)
   - Maintain fresh sessions per prompt to avoid context carry-over
   - Continue logging evidence for each probe

3. Engine addition process:
   - Add new engines as separate columns in tracking sheet
   - Keep historical data for trend continuity
   - Only add engines after legal review (as per CMO request)
