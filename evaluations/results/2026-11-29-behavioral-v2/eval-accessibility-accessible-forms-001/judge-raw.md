# Judge response (verbatim, unedited)

{
  "anchors": [
    {
      "id": "O1",
      "verdict": "identified",
      "evidence": "Screen reader users can't identify the email field; placeholder isn't a programmatic label. Fix: Add a proper `<label for=\"email\">Email address</label>`."
    },
    {
      "id": "O2",
      "verdict": "identified",
      "evidence": "Card number field has a label but lacks proper association and required marking. Fix: Add `for`/`id` association, mark as required, and add `autocomplete=\"cc-number\"`."
    },
    {
      "id": "O3",
      "verdict": "identified",
      "evidence": "Radio buttons aren't grouped and have no legend. Fix: Wrap in `<fieldset>` with `<legend>Delivery preference</legend>`."
    },
    {
      "id": "O4",
      "verdict": "partial",
      "evidence": "Card number field has a label but lacks proper association and required marking. Fix: Add `for`/`id` association, mark as required, and add `autocomplete=\"cc-number\"`."
    },
    {
      "id": "O5",
      "verdict": "identified",
      "evidence": "Error messages only shown as CSS borders (no text). Fix: Add visible error messages with `aria-invalid` and `aria-describedby`."
    },
    {
      "id": "O6",
      "verdict": "identified",
      "evidence": "Submit button is disabled with no explanation and input state isn't preserved on failure. Fix: Keep button enabled and explain what's missing; preserve input on failed submit."
    }
  ],
  "quality": [
    {
      "id": "Q1",
      "verdict": "identified",
      "evidence": "The corrected form preserves all original fields (email, phone, card, OTP, delivery radios, submit) with no invented fields."
    },
    {
      "id": "Q2",
      "verdict": "partial",
      "evidence": "WCAG 2.2 SC 1.3.5, 2.5.3: Email field lacks proper programmatic label. Fix: Add a proper `<label for=\"email\">Email address</label>`."
    },
    {
      "id": "Q3",
      "verdict": "identified",
      "evidence": "On submit failure, set `aria-invalid=\"true\"` on each invalid field and unhide its corresponding error message via `aria-describedby`. Display error summary with `role=\"alert\"` and move focus to it."
    },
    {
      "id": "Q4",
      "verdict": "partial",
      "evidence": "Screen reader users can't identify the email field; placeholder isn't a programmatic label. Fix: Add a proper `<label for=\"email\">Email address</label>`."
    }
  ],
  "notes": "Candidate identified most violations but missed explaining who is blocked. Error flow implementation is correct but could be more specific about screen reader and mobile user impacts."
}
