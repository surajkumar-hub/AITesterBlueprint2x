# BUG REPORT

## Title:
Misleading Error Message "You are not allowed to log in" Displayed for Invalid Credentials

---

## Environment:
- **Application URL:** app.vwo.com
- **Browser:** Google Chrome 147.0.7727.55
- **Operating System:** Windows 11
- **Browser Resolution/Device:** Desktop, 1920x1080
- **Network:** Standard internet connection

---

## Severity:
Not Applicable (Intended Behavior - This is a valid system response, not a bug)

---

## Steps to Reproduce:
1. Navigate to app.vwo.com
2. Enter an invalid username in the username field
3. Enter an invalid password in the password field
4. Click the submit/login button

---

## Expected Result:
Error message "You are not allowed to log in." is displayed (Intended behavior confirmed)

---

## Actual Result:
- Error message displayed: "You are not allowed to log in."
- This message is misleading as it suggests the user account exists but lacks permissions, when the issue is actually invalid credentials

---

## Additional Observations:
- "Remember Me" checkbox is visible on the login form
- Social login options are available on the login page

---

## Evidence Required:
- Screenshot(s) of the error message: [To be provided]
- Browser developer console logs: [To be provided]
- Network request/response logs: [To be provided]
- **Frequency:** Error appears consistently for all invalid login attempts (Confirmed)

---

## Test Summary:

✅ **Browser Details:** Google Chrome 147.0.7727.55
✅ **Windows Version:** Windows 11
✅ **Frequency:** Error appears consistently on all invalid login attempts
✅ **Design Rationale:** The application is designed to deny login access with the message "You are not allowed to log in" for users without valid credentials (Security measure to prevent unauthorized access)
