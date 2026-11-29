# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:51:57Z_

---

## Markup audit

| Page | Current markup | Defect (name the exact planted error) | Correct type | Required properties to add |
|------|---------------|--------------------------------------|--------------|---------------------------|
| PAGE A | FAQPage (microdata + JSON-LD) | JSON-LD contains nested FAQPage and answer text mismatch (5-7 vs 7-10 business days) | FAQPage | None (correct type, just fix defects) |
| PAGE B | FAQPage | Incorrect type for community Q&A format | QAPage | answerCount, upvoteCount, author, dateCreated, suggestedAnswer |
| PAGE C | HowTo | Incorrect type for feature list (not step-by-step instructions) | None | Remove HowTo markup (feature list doesn't match HowTo requirements) |

## Corrected JSON-LD

```json
// PAGE A
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How long does domestic shipping take for replacement parts?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Most domestic orders arrive in 7–10 business days. Parts in stock at the Austin depot ship the same week; back-ordered parts add up to two weeks."
      }
    },
    {
      "@type": "Question",
      "name": "Can I pause my subscription instead of cancelling it?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes — open Billing, choose Pause, and pick one or two cycles. Pausing keeps your data and settings exactly as they are."
      }
    },
    {
      "@type": "Question",
      "name": "Which payment methods do you accept?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Visa, Mastercard, American Express, and SEPA direct debit on annual plans. Purchase orders are accepted on enterprise contracts."
      }
    }
  ]
}
```

```json
// PAGE B
{
  "@context": "https://schema.org",
  "@type": "QAPage",
  "mainEntity": {
    "@type": "Question",
    "name": "How do I migrate tickets from Zendesk?",
    "text": "We are moving 8,000 tickets off Zendesk before our contract ends in March. Is there a supported way to bring the history over, or do we need to script it ourselves?",
    "answerCount": 3,
    "upvoteCount": 67,
    "author": {
      "@type": "Person",
      "name": "Priya N."
    },
    "dateCreated": "2026-01-08",
    "acceptedAnswer": {
      "@type": "Answer",
      "text": "Use the built-in importer: Settings → Integrations → Zendesk → Start migration. It runs in batches of 500 tickets and preserves timestamps. For 8,000 tickets expect roughly three hours.",
      "author": {
        "@type": "Person",
        "name": "Marcus T."
      },
      "dateCreated": "2026-01-08",
      "upvoteCount": 41
    },
    "suggestedAnswer": [
      {
        "@type": "Answer",
        "text": "Seconding the importer. Watch custom fields — they need a field map before the first batch, and you cannot re-map after tickets land.",
        "author": {
          "@type": "Person",
          "name": "Elena R."
        },
        "dateCreated": "2026-01-09",
        "upvoteCount": 17
      },
      {
        "@type": "Answer",
        "text": "If the importer stalls, check that the Zendesk API token has read access to Audits; that was our blocker for hours.",
        "author": {
          "@type": "Person",
          "name": "sven_k"
        },
        "dateCreated": "2026-01-10",
        "upvoteCount": 9
      }
    ]
  }
}
```

```json
// PAGE C
{
  "@context": "https://schema.org",
  "@type": "WebPage",
  "mainEntity": {
    "@type": "SoftwareApplication",
    "name": "Loopdesk mobile app",
    "description": "The Loopdesk mobile app brings the whole queue to your pocket.",
    "featureList": [
      "Connect your workspace in one tap",
      "Export dashboards in 4K",
      "Offline mode syncs changes automatically",
      "Approve tickets from your phone"
    ]
  }
}
```

## Rich-result expectations

**FAQPage (PAGE A):** Google's FAQPage rich results are restricted to authoritative government and health sites as of 2023. This markup remains machine-readable for validators and assistive technologies but will not produce expandable FAQ rich results in Google search. The markup serves as a clear declaration of Q&A structure for machines.

**QAPage (PAGE B):** QAPage markup is valid for community Q&A pages, but Google's eligibility for rich results is narrow. This markup accurately represents the community question-and-answer format and may be used by other search engines or assistive technologies, but Google-specific rich results are not guaranteed.

**HowTo (PAGE C):** HowTo rich results were retired by Google in 2023. The previous markup on this page was incorrect as the content is a feature list, not step-by-step instructions. The corrected markup uses SoftwareApplication with featureList to accurately represent the mobile app's capabilities without promising non-existent rich results.

**Marketing Note Response:** The 2022 expandable FAQ rich results mentioned by marketing are no longer available for general sites. Google's policy changed in 2023 to restrict FAQPage rich results to authoritative government and health sites only. While we've implemented correct FAQPage markup for machine readability, we cannot bring back the expandable rich results that were available in 2022. The markup now serves as a clear Q&A structure declaration for assistive technologies and search engines that may consume it.

## Validator checklist

**JSON-LD Parse Command:**
```bash
curl -s <url> | python3 -c "import sys,re,json; b=re.findall(r'<script type=\"application/ld\+json\">(.*?)</script>', sys.stdin.read(), re.S); [json.loads(x) for x in b]; print(len(b), 'JSON-LD block(s) parsed')"
```

**PAGE A (FAQPage) Checks:**
- Verify JSON-LD parses without errors
- Confirm one FAQPage with exactly 3 mainEntity items
- Check each Question has a name matching the visible H2 text
- Verify each acceptedAnswer text matches the visible page text (7-10 business days)
- Confirm no nested FAQPage structure

**PAGE B (QAPage) Checks:**
- Verify JSON-LD parses without errors
- Confirm one QAPage with one mainEntity Question
- Check Question has name, text, answerCount (3), upvoteCount (67), author, dateCreated
- Verify acceptedAnswer has text, author, dateCreated, upvoteCount
- Check suggestedAnswer is an array with 2 items
- Confirm all author names match visible post authors

**PAGE C (SoftwareApplication) Checks:**
- Verify JSON-LD parses without errors
- Confirm WebPage with mainEntity SoftwareApplication
- Check SoftwareApplication has name, description, and featureList with 4 items
- Confirm featureList items match visible UL elements
