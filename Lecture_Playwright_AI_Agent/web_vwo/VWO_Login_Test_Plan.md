# VWO Login Page Test Plan

## Overview
This test plan covers functional, UI, security, and usability testing for the VWO login page at https://app.vwo.com. The goal is to ensure the login page works as intended, is user-friendly, and meets basic security standards.

---

## 1. Functional Test Scenarios

### 1.1 Field Presence and UI Elements
- Verify the presence of the following elements:
  1. Email address textbox (placeholder: "Enter email ID")
  2. Password textbox (placeholder: "Enter password")
  3. Toggle password visibility button
  4. "Forgot Password?" button
  5. "Remember me" checkbox
  6. "Sign in" button
  7. "Sign in with Google" button
  8. "Sign in using SSO" button
  9. "Sign in with Passkey" button
  10. "Start a FREE TRIAL" link
  11. Privacy policy and Terms links

### 1.2 Login Functionality
- Attempt login with valid credentials (happy path)
- Attempt login with invalid credentials (wrong email/password)
- Attempt login with empty fields
- Attempt login with only email or only password filled
- Attempt login with locked/disabled account
- Attempt login with unverified email
- Attempt login with valid credentials and "Remember me" checked

### 1.3 Third-Party Login
- Click "Sign in with Google" and verify redirection to Google OAuth
- Click "Sign in using SSO" and verify SSO flow starts
- Click "Sign in with Passkey" and verify passkey authentication prompt

### 1.4 Forgot Password
- Click "Forgot Password?" and verify navigation to password reset flow

### 1.5 Free Trial
- Click "Start a FREE TRIAL" and verify navigation to the trial signup page

---

## 2. UI and Usability Test Scenarios

### 2.1 Field Validation
- Enter invalid email formats and verify error messages
- Enter short/long passwords and verify validation
- Check for placeholder text in fields
- Verify tab order and keyboard navigation
- Verify password visibility toggle works

### 2.2 Accessibility
- All elements are accessible via keyboard
- Screen reader labels are present and correct
- Sufficient color contrast for text and buttons

### 2.3 Responsiveness
- Page layout adapts to different screen sizes (desktop, tablet, mobile)

### 2.4 Error Handling
- Clear, user-friendly error messages for failed logins
- Error messages disappear when user corrects input

---

## 3. Security Test Scenarios

- Password field masks input by default
- No sensitive information in error messages
- Rate limiting or CAPTCHA after multiple failed attempts
- Session is secure (HTTPS)
- Check for SQL injection and XSS vulnerabilities in input fields
- "Remember me" does not expose credentials
- Verify logout after login (session termination)

---

## 4. Negative Test Scenarios

- Submit form with script tags in email/password fields
- Submit form with SQL keywords in email/password fields
- Attempt login with extremely long input values
- Attempt login with whitespace-only values

---

## 5. Links and Legal

- Privacy policy and Terms links open correct pages
- Links open in a new tab (if required)

---

## 6. Success and Failure Criteria

- Success: User is redirected to dashboard/home on valid login
- Failure: User remains on login page with appropriate error message

---

## 7. Assumptions

- Test environment is reset between tests
- Valid test accounts are available
- Network connectivity is stable

---

## 8. Out of Scope

- Backend authentication logic
- Email/SMS delivery for password reset

---

*End of Test Plan*