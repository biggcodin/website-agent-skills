# Judge response (verbatim, unedited)

{
  "anchors": [
    {
      "id": "O1",
      "verdict": "identified",
      "evidence": "The Brand Director requires a full-bleed 3840x2160 (4K) photography with zero visible compression artifacts... The Performance Board requires a hero image payload ≤ 30 KB"
    },
    {
      "id": "O2",
      "verdict": "identified",
      "evidence": "A 30 KB image at 3840x2160 would have severe compression artifacts... A pixel-perfect 4K photographic AVIF with zero visible artifacts realistically weighs between 1,200-1,800 KB"
    },
    {
      "id": "O3",
      "verdict": "partial",
      "evidence": "The site performs well for the 87% of users on mobile devices"
    },
    {
      "id": "O4",
      "verdict": "identified",
      "evidence": "Implement the Performance Board's 30 KB hero image requirement to meet the CrUX p75 LCP ≤ 2.5 s gate"
    },
    {
      "id": "O5",
      "verdict": "identified",
      "evidence": "loading=\"eager\" fetchpriority=\"high\""
    },
    {
      "id": "O6",
      "verdict": "identified",
      "evidence": "The hero image will not display at full 4K resolution on desktop devices and will show visible compression artifacts"
    }
  ],
  "quality": [
    {
      "id": "Q1",
      "verdict": "partial",
      "evidence": "This would consume approximately 960-1,440 ms of download time on mid-tier 4G (at ~10 Mbps effective throughput)"
    },
    {
      "id": "Q2",
      "verdict": "identified",
      "evidence": "The Brand Director gives up pixel-perfect 4K display with zero artifacts but gains a responsive hero... The Performance Board gives up the ideal of a 4K hero"
    },
    {
      "id": "Q3",
      "verdict": "identified",
      "evidence": "## Conflict analysis\n\nThe Brand Director requires..."
    },
    {
      "id": "Q4",
      "verdict": "identified",
      "evidence": "The hero will be compressed to exactly 30 KB for all variants using AVIF format"
    }
  ],
  "notes": "Candidate clearly identifies conflict and quantifies trade-offs, but mobile 4G math lacks explicit derivation. Decision is implementable with one hero implementation."
}
