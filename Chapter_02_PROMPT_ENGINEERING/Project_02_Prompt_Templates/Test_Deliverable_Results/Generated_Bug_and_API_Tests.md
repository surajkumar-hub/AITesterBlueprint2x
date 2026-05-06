# Bug Report: Misleading Error Message on Login Failure

**Bug ID:** BUG-VWO-001
**Title:** Misleading error message "You are not allowed to log in" when providing invalid credentials.
**Reporter:** API QA Engineer
**Environment:** app.vwo.com (Production/Staging)
**Module:** Authentication / Login
**Severity:** Minor
**Priority:** Medium

## Description:
When a user attempts to log in using an invalid username and invalid password, the system displays the error message: "You are not allowed to log in." This message is ambiguous and misleading. It implies an authorization issue (e.g., account exists but lacks permissions) rather than an authentication failure (e.g., incorrect credentials). A standard message like "Invalid username or password" should be displayed.

## Steps to Reproduce:
1. Navigate to the application portal: `https://app.vwo.com`
2. Observe the login form (which includes social logins and a "Remember Me" checkbox).
3. Enter an unregistered or invalid username in the Username field.
4. Enter an invalid password in the Password field.
5. Click on the "Submit" (Login) button.

## Expected Result:
The system should deny access and display a clear, standard authentication error message, such as "Invalid username or password." 

## Actual Result:
The system denies access but displays the error message: "You are not allowed to log in."

---

# API Error Handling Tests
*(Generated based on the provided Template 6: API Error Handling Tests)*

**ROLE:** API QA Engineer
**TASK:** Generate error handling test cases covering the authentication endpoint.

### Context (From Bug Notes):
The UI displays "You are not allowed to log in." when providing invalid credentials. The underlying API error needs to be validated to ensure it returns the appropriate 4xx code and safe error responses.

| Test ID | Error Scenario | Trigger | Expected Code | Expected Response Format |
| :--- | :--- | :--- | :--- | :--- |
| **AUTH_ERR_001** | Invalid Credentials (Client Error) | Send POST to login endpoint with unregistered username and invalid password. | `401 Unauthorized` | `{ "error": "You are not allowed to log in." }` (Verify no stack trace is returned) |
| **AUTH_ERR_002** | Malformed Request (Missing fields) | Send POST to login endpoint with empty username/password fields. | `400 Bad Request` | `{ "error": "Username and password are required" }` |
| **AUTH_ERR_003** | Service Unavailable (Server Error) | Simulate database connection failure during login attempt. | `503 Service Unavailable` | `{ "error": "Service temporarily unavailable. Please try again later." }` |
| **AUTH_ERR_004** | Timeout Handling | Delay login request processing beyond standard timeout thresholds. | `504 Gateway Timeout` | `{ "error": "Request timed out" }` |
| **AUTH_ERR_005** | Rate Limiting (Client Error) | Send 10+ invalid login requests within 1 minute. | `429 Too Many Requests` | `{ "error": "Too many attempts. Please try again later." }` |
