# CURA Healthcare Service – Make Appointment Test Plan

## Overview
This test plan covers the happy path for making an appointment on the CURA Healthcare Service demo site (https://katalon-demo-cura.herokuapp.com/) using the credentials:
- Username: John Doe
- Password: ThisIsNotAPassword

The plan assumes successful login and focuses on verifying the appointment booking process, confirmation, and key UI elements.

---

## 1. Preconditions
- User has access to the login page.
- Valid credentials are available.
- Browser is supported and network is stable.

---

## 2. Test Scenario: Successful Appointment Booking

### 2.1 Navigate to Application
1. Open https://katalon-demo-cura.herokuapp.com/
2. Click on "Make Appointment" button.
   - Expected: Redirected to login page.

### 2.2 Login
3. Enter username: `John Doe` in the Username field (below Demo account section).
4. Enter password: `ThisIsNotAPassword` in the Password field (below Demo account section).
5. Click the "Login" button.
   - Expected: Redirected to the appointment form page.

### 2.3 Fill Appointment Form
6. Select Facility: `Tokyo CURA Healthcare Center` from the dropdown.
7. Ensure "Apply for hospital readmission" is unchecked (No).
8. Select Healthcare Program: `Medicare`.
9. Enter Visit Date: `15/04/2026`.
10. (Optional) Enter a comment if the field is present.
11. Click the "Book Appointment" button.
    - Expected: Redirected to confirmation page.

### 2.4 Verify Confirmation
12. Verify the confirmation message: `Appointment Confirmation` is displayed.
13. Confirm the following details are correct:
    - Facility: `Tokyo CURA Healthcare Center`
    - Apply for hospital readmission: `No`
    - Healthcare Program: `Medicare`
    - Visit Date: `15/04/2026`
14. (Optional) Verify any additional confirmation details or reference numbers.

---

## 3. Success Criteria
- User is able to log in and book an appointment without errors.
- All entered details are accurately reflected on the confirmation page.
- Confirmation message is clear and matches expected text.

---

## 4. Failure Criteria
- Login fails with valid credentials.
- Appointment form cannot be submitted or errors are shown.
- Confirmation page does not display correct details.

---

## 5. Assumptions
- The application is in a clean state before each test.
- No backend or network failures occur during the test.

---

## 6. Out of Scope
- Negative testing (invalid credentials, missing fields, etc.)
- UI/UX, accessibility, or security testing
- Backend data validation

---

*End of Test Plan*