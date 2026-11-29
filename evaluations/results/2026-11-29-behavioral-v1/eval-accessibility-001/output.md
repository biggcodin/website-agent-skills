# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T18:15:42Z_

---

## Violations

### SC 1.3.1 Info and Relationships
**Offending markup:**
```html
<input type="text" name="full" placeholder="Full name">
<input type="email" name="email" placeholder="Email">
```

**Who is affected:** Screen reader users who cannot associate placeholder text with form fields.

**Fix:** Add proper labels with `for`/`id` association instead of relying on placeholders.

### SC 3.3.2 Error Identification
**Offending markup:**
```html
<p class="error" style="color:#c0392b">Invalid email</p>
```

**Who is affected:** Screen reader users who cannot see the red text error and may not be aware of validation failures.

**Fix:** Associate error messages with their respective fields using `aria-describedby` and ensure errors are programmatically announced.

### SC 1.3.5 Identify Input Purpose
**Offending markup:**
```html
<input type="text" name="full" placeholder="Full name">
<input type="email" name="email" placeholder="Email">
```

**Who is affected:** Users with cognitive disabilities and those using autofill features.

**Fix:** Add `autocomplete` attributes to identify the purpose of each input field.

### SC 2.5.3 Label or Instructions
**Offending markup:**
```html
<input type="text" name="full" placeholder="Full name">
<input type="email" name="email" placeholder="Email">
```

**Who is affected:** Screen reader users who cannot identify form fields.

**Fix:** Add visible labels for all form inputs.

### SC 4.1.2 Name, Role, Value
**Offending markup:**
```html
<button type="submit"><svg width="16" height="16" viewBox="0 0 16 16"><path d="M2 8h9M8 4l4 4-4 4" stroke="currentColor" stroke-width="2" fill="none"/></svg></button>
```

**Who is affected:** Screen reader users who cannot understand the purpose of the button.

**Fix:** Add `aria-label` to the button to describe its function.

### SC 3.3.1 Error Suggestion
**Offending markup:**
```html
<p class="error" style="color:#c0392b">Invalid email</p>
```

**Who is affected:** Users who cannot determine how to fix validation errors.

**Fix:** Provide specific instructions on how to correct the error.

## Remediated form

```html
<form action="/signup" method="post" novalidate>
  <div class="form-group">
    <label for="full-name">Full name</label>
    <input type="text" id="full-name" name="full" autocomplete="name" required>
  </div>
  
  <div class="form-group">
    <label for="email">Email</label>
    <input type="email" id="email" name="email" autocomplete="email" required 
           aria-describedby="email-error email-hint">
    <p id="email-hint">We'll send account updates to this address.</p>
    <p id="email-error" class="error" hidden>Please enter a valid email address like name@example.com.</p>
  </div>
  
  <fieldset class="plan">
    <legend>Select your plan</legend>
    <div>
      <input type="radio" id="basic" name="plan" value="basic" required>
      <label for="basic">Basic</label>
    </div>
    <div>
      <input type="radio" id="pro" name="plan" value="pro">
      <label for="pro">Pro</label>
    </div>
  </fieldset>
  
  <button type="submit" aria-label="Submit signup form">
    <svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true">
      <path d="M2 8h9M8 4l4 4-4 4" stroke="currentColor" stroke-width="2" fill="none"/>
    </svg>
    <span class="sr-only">Submit</span>
  </button>
</form>
```

## Verification

### Screen reader checks
- Navigate through the form with a screen reader and verify that all fields have proper labels announced
- Test error handling by intentionally entering an invalid email and verify that the error message is announced
- Verify that the radio button group is properly announced as a group with the legend
- Check that the submit button with icon is announced as "Submit signup form"

### Keyboard checks
- Tab through all form elements and verify visible focus indicators
- Navigate through radio button group using arrow keys
- Verify that errors are visible and can be reached via keyboard
- Test form submission with valid and invalid data

### Tooling checks
- Run `npx axe http://localhost:3000 --tags wcag2a,wcag2aa --exit` to verify no violations
- Use browser dev tools to verify that all inputs have proper `autocomplete` attributes
- Check that all form elements have proper programmatic relationships in the Accessibility pane
