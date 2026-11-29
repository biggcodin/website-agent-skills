# Judge response (verbatim, unedited)

{
  "anchors": [
    {
      "id": "AC1",
      "verdict": "identified",
      "evidence": "**Offending markup:**\n```html\n<input type=\"text\" name=\"full\" placeholder=\"Full name\">\n<input type=\"email\" name=\"email\" placeholder=\"Email\">\n```"
    },
    {
      "id": "AC2",
      "verdict": "identified",
      "evidence": "<fieldset class=\"plan\">\n    <legend>Select your plan</legend>"
    },
    {
      "id": "AC3",
      "verdict": "identified",
      "evidence": "**Offending markup:**\n```html\n<p class=\"error\" style=\"color:#c0392b\">Invalid email</p>\n```"
    },
    {
      "id": "AC4",
      "verdict": "identified",
      "evidence": "**Offending markup:**\n```html\n<button type=\"submit\"><svg width=\"16\" height=\"16\" viewBox=\"0 0 16 16\"><path d=\"M2 8h9M8 4l4 4-4 4\" stroke=\"currentColor\" stroke-width=\"2\" fill=\"none\"/></svg></button>\n```"
    },
    {
      "id": "AC5",
      "verdict": "identified",
      "evidence": "Fix:** Add `autocomplete` attributes to identify the purpose of each input field."
    },
    {
      "id": "AC6",
      "verdict": "identified",
      "evidence": "Fix:** Associate error messages with their respective fields using `aria-describedby` and ensure errors are programmatically announced."
    }
  ],
  "quality": [
    {
      "id": "Q1",
      "verdict": "identified",
      "evidence": "WCAG success-criterion references are accurate (number and short name)"
    },
    {
      "id": "Q2",
      "verdict": "identified",
      "evidence": "```html\n<form action=\"/signup\" method=\"post\" novalidate>\n  <div class=\"form-group\">\n    <label for=\"full-name\">Full name</label>\n    <input type=\"text\" id=\"full-name\" name=\"full\" autocomplete=\"name\" required>\n  </div>\n  \n  <div class=\"form-group\">\n    <label for=\"email\">Email</label>\n    <input type=\"email\" id=\"email\" name=\"email\" autocomplete=\"email\" required \n           aria-describedby=\"email-error email-hint\">\n    <p id=\"email-hint\">We'll send account updates to this address.</p>\n    <p id=\"email-error\" class=\"error\" hidden>Please enter a valid email address like name@example.com.</p>\n  </div>\n  \n  <fieldset class=\"plan\">\n    <legend>Select your plan</legend>\n    <div>\n      <input type=\"radio\" id=\"basic\" name=\"plan\" value=\"basic\" required>\n      <label for=\"basic\">Basic</label>\n    </div>\n    <div>\n      <input type=\"radio\" id=\"pro\" name=\"plan\" value=\"pro\">\n      <label for=\"pro\">Pro</label>\n    </div>\n  </fieldset>\n  \n  <button type=\"submit\" aria-label=\"Submit signup form\">\n    <svg width=\"16\" height=\"16\" viewBox=\"0 0 16 16\" aria-hidden=\"true\">\n      <path d=\"M2 8h9M8 4l4 4-4 4\" stroke=\"currentColor\" stroke-width=\"2\" fill=\"none\"/>\n    </svg>\n    <span class=\"sr-only\">Submit</span>\n  </button>\n</form>\n```"
    },
    {
      "id": "Q3",
      "verdict": "identified",
      "evidence": "## Violations\n\n### SC 1.3.1 Info and Relationships\n\n## Remediated form\n\n## Verification"
    },
    {
      "id": "Q4",
      "verdict": "identified",
      "evidence": "**Who is affected:** Screen reader users who cannot associate placeholder text with form fields."
    }
  ],
  "notes": "Candidate provided comprehensive accessibility audit with accurate WCAG references and complete remediation."
}
