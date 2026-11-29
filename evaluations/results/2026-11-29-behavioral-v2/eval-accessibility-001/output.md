# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:33:15Z_

---

## Violations

### SC 1.3.1 Info and Relationships
**Offending markup:**
```html
<input type="text" name="full" placeholder="Full name">
<input type="email" name="email" placeholder="Email">
```

**Who is affected:** Screen reader users who cannot determine what each input field is for when they focus on it.

**Fix:** Add proper `<label>` elements with `for` attributes that associate with each input field.

### SC 2.5.3 Label in Name
**Offending markup:**
```html
<input type="text" name="full" placeholder="Full name">
<input type="email" name="email" placeholder="Email">
<button type="submit"><svg width="16" height="16" viewBox="0 0 16 16"><path d="M2 8h9M8 4l4 4-4 4" stroke="currentColor" stroke-width="2" fill="none"/></svg></button>
```

**Who is affected:** Screen reader users who hear only "text input" or "button" without context.

**Fix:** Add visible text labels for all inputs and add an accessible name to the button with an SVG icon.

### SC 3.3.1 Error Identification
**Offending markup:**
```html
<p class="error" style="color:#c0392b">Invalid email</p>
```

**Who is affected:** Users with visual impairments who cannot see the red error text, and screen reader users who may not be aware of the error.

**Fix:** Associate the error message with the email input using `aria-describedby` and mark the input as invalid with `aria-invalid="true"`.

### SC 3.3.2 Labels or Instructions
**Offending markup:**
```html
<div class="plan">
  <input type="radio" name="plan" id="p1" value="basic"><label for="p1">Basic</label>
  <input type="radio" name="plan" id="p2" value="pro"><label for="p2">Pro</label>
</div>
```

**Who is affected:** Screen reader users who don't know these radio buttons are related to each other.

**Fix:** Wrap the radio buttons in a `<fieldset>` with a `<legend>`.

### SC 1.3.5 Identify Input Purpose
**Offending markup:**
```html
<input type="text" name="full" placeholder="Full name">
<input type="email" name="email" placeholder="Email">
```

**Who is affected:** All users, especially those with cognitive disabilities, who may not understand what information to provide.

**Fix:** Add `autocomplete` attributes to personal data fields to help browsers and assistive technologies understand their purpose.

### SC 4.1.2 Name, Role, Value
**Offending markup:**
```html
<button type="submit"><svg width="16" height="16" viewBox="0 0 16 16"><path d="M2 8h9M8 4l4 4-4 4" stroke="currentColor" stroke-width="2" fill="none"/></svg></button>
```

**Who is affected:** Screen reader users who hear only "button" without knowing its purpose.

**Fix:** Add an accessible name to the button.

## Remediated form
```html
<form action="/signup" method="post">
  <div class="form-group">
    <label for="full">Full name</label>
    <input type="text" id="full" name="full" placeholder="Enter your full name" autocomplete="name" required>
  </div>
  
  <div class="form-group">
    <label for="email">Email address</label>
    <input type="email" id="email" name="email" placeholder="Enter your email" autocomplete="email" required aria-describedby="email-error">
    <p id="email-error" class="error" style="color:#c0392b" hidden>Invalid email</p>
  </div>
  
  <fieldset class="plan">
    <legend>Select your plan</legend>
    <div class="radio-group">
      <input type="radio" id="p1" name="plan" value="basic">
      <label for="p1">Basic</label>
    </div>
    <div class="radio-group">
      <input type="radio" id="p2" name="plan" value="pro">
      <label for="p2">Pro</label>
    </div>
  </fieldset>
  
  <button type="submit" aria-label="Submit signup form">
    <svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true">
      <path d="M2 8h9M8 4l4 4-4 4" stroke="currentColor" stroke-width="2" fill="none"/>
    </svg>
    <span>Submit</span>
  </button>
</form>
```

## Verification

1. **Automated testing:**
   - Run `npx axe http://localhost:3000 --tags wcag2a,wcag2aa --exit` to verify no violations
   - Run `npx lighthouse http://localhost:3000 --only-categories=accessibility` to check accessibility score

2. **Screen reader checks:**
   - Verify each input announces its label when focused
   - Check that the error message is announced when the email field is invalid
   - Ensure the radio buttons are announced as part of a group with the legend
   - Verify the button announces "Submit signup form" as its accessible name

3. **Keyboard checks:**
   - Tab through all form elements in logical order
   - Verify the Enter key submits the form
   - Check that the error summary receives focus after form submission with errors
   - Ensure all radio buttons can be selected with keyboard navigation

4. **Manual verification:**
   - Check that all form fields have visible labels
   - Verify error messages are visible and associated with their respective fields
   - Confirm the radio button group has a visible legend
   - Ensure the submit button has visible text in addition to the icon
