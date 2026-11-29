# Candidate output (verbatim, unedited)

_Model: glm-4-plus | generated 2026-11-29T19:33:15Z_

---

## Violations

- **WCAG 2.2 SC 1.3.5, 2.5.3**: `<input type="email" id="email" name="email" placeholder="you@example.com">` - Screen reader users can't identify the email field; placeholder isn't a programmatic label. Fix: Add a proper `<label for="email">Email address</label>`.

- **WCAG 2.2 SC 1.3.5, 3.3.2**: `<input type="tel" id="phone" name="phone" placeholder="555-0134">` - Phone field lacks a programmatic label. Fix: Add `<label for="phone">Phone number</label>`.

- **WCAG 2.2 SC 1.3.5, 3.3.1, 3.3.2**: `<input type="text" id="card" name="card" inputmode="numeric">` - Card number field has a label but lacks proper association and required marking. Fix: Add `for`/`id` association, mark as required, and add `autocomplete="cc-number"`.

- **WCAG 2.2 SC 1.3.5, 3.3.1**: `<input type="text" id="otp" name="otp" inputmode="numeric" maxlength="6">` - OTP field has hint but no programmatic label. Fix: Add `<label for="otp">SMS verification code</label>` and `autocomplete="one-time-code"`.

- **WCAG 2.2 SC 1.3.5, 3.3.2**: `<input type="text" id="street" name="street" placeholder="Street address">` - Street address field lacks a programmatic label. Fix: Add `<label for="street">Street address</label>` and `autocomplete="street-address"`.

- **WCAG 2.2 SC 1.3.5, 3.3.2**: `<input type="text" id="zip" name="zip" placeholder="Postcode">` - ZIP field lacks a programmatic label. Fix: Add `<label for="zip">ZIP/postcode</label>` and `autocomplete="postal-code"`.

- **WCAG 2.2 SC 1.3.5, 3.3.2**: `<select id="country" name="country">` - Country field lacks a programmatic label. Fix: Add `<label for="country">Country</label>` and `autocomplete="country"`.

- **WCAG 2.2 SC 3.3.1, 3.3.3**: Radio buttons aren't grouped and have no legend. Fix: Wrap in `<fieldset>` with `<legend>Delivery preference</legend>`.

- **WCAG 2.2 SC 3.3.1, 3.3.2**: Error messages only shown as CSS borders (no text). Fix: Add visible error messages with `aria-invalid` and `aria-describedby`.

- **WCAG 2.2 SC 3.3.7**: Submit button is disabled with no explanation and input state isn't preserved on failure. Fix: Keep button enabled and explain what's missing; preserve input on failed submit.

## Corrected form

```html
<form action="/checkout/pay" method="post" novalidate>
  <h2>Payment details</h2>
  
  <div class="field">
    <label for="email">Email address</label>
    <input type="email" id="email" name="email" autocomplete="email" required aria-describedby="email-hint">
    <p id="email-hint" class="hint">We'll send order confirmations here.</p>
  </div>

  <div class="field">
    <label for="phone">Phone number</label>
    <input type="tel" id="phone" name="phone" autocomplete="tel" required aria-describedby="phone-hint">
    <p id="phone-hint" class="hint">For delivery updates and verification.</p>
  </div>

  <div class="field">
    <label for="card">Card number <span class="req">*</span></label>
    <input type="text" id="card" name="card" inputmode="numeric" autocomplete="cc-number" required aria-describedby="card-hint card-error">
    <p id="card-hint" class="hint">Enter the 16-digit number on your card.</p>
    <p id="card-error" hidden class="error-message">Please enter a valid card number.</p>
  </div>

  <div class="field">
    <label for="otp">SMS verification code</label>
    <input type="text" id="otp" name="otp" inputmode="numeric" maxlength="6" autocomplete="one-time-code" required aria-describedby="otp-hint otp-error">
    <p id="otp-hint" class="hint">We texted a 6-digit code to your phone.</p>
    <p id="otp-error" hidden class="error-message">Please enter the 6-digit code.</p>
  </div>

  <h3>Billing address</h3>
  <div class="field">
    <label for="street">Street address</label>
    <input type="text" id="street" name="street" autocomplete="street-address" required aria-describedby="street-hint street-error">
    <p id="street-hint" class="hint">Enter your full street address.</p>
    <p id="street-error" hidden class="error-message">Please enter a valid street address.</p>
  </div>
  <div class="field">
    <label for="zip">ZIP/postcode</label>
    <input type="text" id="zip" name="zip" autocomplete="postal-code" required aria-describedby="zip-hint zip-error">
    <p id="zip-hint" class="hint">Enter your ZIP or postal code.</p>
    <p id="zip-error" hidden class="error-message">Please enter a valid ZIP/postcode.</p>
  </div>
  <div class="field">
    <label for="country">Country</label>
    <select id="country" name="country" autocomplete="country" required aria-describedby="country-hint country-error">
      <option value="">Choose…</option>
      <option value="de">Germany</option>
      <option value="nl">Netherlands</option>
    </select>
    <p id="country-hint" class="hint">Select your billing country.</p>
    <p id="country-error" hidden class="error-message">Please select a country.</p>
  </div>

  <h3>Delivery</h3>
  <fieldset>
    <legend>Delivery preference</legend>
    <label><input type="radio" name="delivery" value="standard"> Standard (free)</label>
    <label><input type="radio" name="delivery" value="express"> Express ($9)</label>
    <label><input type="radio" name="delivery" value="pickup"> Pickup</label>
  </fieldset>

  <p class="fineprint">Payments are processed securely by Example Pay.</p>
  
  <div id="error-summary" class="error-summary" hidden tabindex="-1" role="alert">
    <h2>There is a problem</h2>
    <ul id="error-list"></ul>
  </div>

  <button type="submit" class="btn-primary">Pay now</button>
</form>
```

## Error-flow behavior

- On submit failure, set `aria-invalid="true"` on each invalid field and unhide its corresponding error message via `aria-describedby`.
- Display an error summary at the top of the form with `role="alert"` and `tabindex="-1"`, then move focus to it.
- Populate the error summary with links to each invalid field.
- Keep error messages visible until the field passes validation.
- Re-validate on blur and submit, not on every keystroke.
- Keep the submit button enabled and add text explaining what's missing if validation fails.
- Preserve all user input across failed submissions so users don't need to re-enter data.
- Add a note above the form explaining that required fields are marked with "*".
