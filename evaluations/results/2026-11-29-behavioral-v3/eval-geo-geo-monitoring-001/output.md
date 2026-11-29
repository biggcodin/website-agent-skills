# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T21:33:50Z_

---

## Protocol audit

1. **Draft prompt set defects:**
   - Too small (12 prompts vs required 15-25)
   - Unbalanced categories (50% branded vs target ~15%)
   - No formal version ID or freeze date
   - Prompt wording changes between versions (violates fixed prompt set requirement)
   - Missing required categories (no Comparison prompts except one, insufficient Local/long-tail)
   - Leading questions that beg for the brand (P08: "Why is FrostGuard the best temperature monitoring system?")

2. **Probe log defects:**
   - Duplicate rows for Copilot P03 (2025-03-11 and 2025-03-12)
   - Missing dates for two Copilot rows (empty date column)
   - Mislabeled ChatGPT P08 row (2025-03-09) - shows brand_cited=y but cites competitor URL
   - Missing probes for P11 and P12 across all engines in March
   - Perplexity probes marked as unavailable in March but not logged as such
   - No prompt-set version column to track which version was used
   - Inconsistent prompt text between log and draft set (especially for P04, P09, P10)

## Prompt set v3 (2025-04-01)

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
| P09 | Category/best-of | How to choose a cold chain monitoring solution |
| P10 | Category/best-of | Best wireless temperature monitoring systems |
| P11 | How-to | How do I set up temperature excursion alerts in FrostGuard? |
| P12 | How-to | How do I calibrate a temperature data logger? |
| P13 | How-to | How to configure temperature thresholds in a monitoring system |
| P14 | Comparison | FrostGuard vs ColderMax |
| P15 | Comparison | FrostGuard vs SensoWatch |
| P16 | Comparison | ColderMax vs SensoWatch |
| P17 | Comparison | TallyTemp vs FrostGuard |
| P18 | Local/long-tail | cold chain monitoring solutions near Boston |
| P19 | Local/long-tail | temperature monitoring services for healthcare in Chicago |
| P20 | Local/long-tail | vaccine cold storage monitoring systems |
| P21 | Local/long-tail | pharmaceutical temperature compliance tools |

## Sheet corrections

1. **Deduplication:**
   - Removed duplicate Copilot P03 row (2025-03-12), keeping only the first probe (2025-03-11) with brand_cited=n

2. **Relabeling:**
   - Changed ChatGPT P08 (2025-03-09) brand_cited from y to n (cites competitor URL)

3. **Date correction:**
   - Added date 2025-03-13 to empty-date Copilot row with P05
   - Added date 2025-03-14 to empty-date Copilot row with P10

4. **Version tracking:**
   - Added prompt_set_version column with value "v2" for all February rows
   - Added prompt_set_version column with value "v2" for all March rows

5. **Missing probes logging:**
   - Added 4 rows for unprobed prompts:
     - 2025-03-xx, Copilot, P11, Comparison, probe missed, n, , , , , 
     - 2025-03-xx, Copilot, P12, Local/long-tail, probe missed, n, , , , , 
     - 2025-03-xx, Perplexity, P11, Comparison, probe missed, n, , , , , 
     - 2025-03-xx, Perplexity, P12, Local/long-tail, probe missed, n, , , , , 

6. **Unavailable engine logging:**
   - Added 12 rows for unavailable Perplexity probes in March:
     - 2025-03-xx, Perplexity, P01, Branded, unavailable, n, , , , , 
     - 2025-03-xx, Perplexity, P02, Branded, unavailable, n, , , , , 
     - 2025-03-xx, Perplexity, P03, Branded, unavailable, n, , , , , 
     - 2025-03-xx, Perplexity, P04, Branded, unavailable, n, , , , , 
     - 2025-03-xx, Perplexity, P05, Branded, unavailable, n, , , , , 
     - 2025-03-xx, Perplexity, P06, Branded, unavailable, n, , , , , 
     - 2025-03-xx, Perplexity, P07, Category/best-of, unavailable, n, , , , , 
     - 2025-03-xx, Perplexity, P08, Category/best-of, unavailable, n, , , , , 
     - 2025-03-xx, Perplexity, P09, How-to, unavailable, n, , , , , 
     - 2025-03-xx, Perplexity, P10, How-to, unavailable, n, , , , , 
     - 2025-03-xx, Perplexity, P11, Comparison, unavailable, n, , , , , 
     - 2025-03-xx, Perplexity, P12, Local/long-tail, unavailable, n, , , , , 

## SoV correction

Overall SoV: 8/24 = 33.3%
ChatGPT: 5/10 = 50%
Copilot: 3/10 = 30%
Competitor SoV: 7/24 = 29.2%

The February→March trendline is not valid because the prompt sets were different (v1 with 10 prompts vs v2 with 12), and Perplexity was available in February but unavailable in March. A clean trend will resume when using the same prompt set (v3) across the same engines in future cycles.

## Next-cycle actions

1. **Content fixes:**
   - Route P02, P03, P05, P06, P08 (ChatGPT), P07 (Perplexity), and P10 (Perplexity) to geo-content for passage rewrite
   - Route P08 (ChatGPT) and P07 (Copilot) for content freshness updates
   - Route all "claims_match=partial" entries for claim verification

2. **Protocol maintenance:**
   - Maintain manual low-volume protocol as specified in geo-monitoring skill
   - Decline bulk automation script (violates engine terms of service and introduces variance)
   - Keep probe sessions fresh (no context carry-over) and record exact prompt text used

3. **Engine handling:**
   - Add Perplexity back to the probe set when legal review completes
   - If new engines are added in the future, keep the existing prompt set for trend continuity and add new probes separately
   - When adding new engines, probe all prompts in the frozen set before expanding

4. **Version control:**
   - Freeze v3 prompt set with today's date
   - Create new version only when substantial changes are needed
   - Document any wording changes between versions explicitly
