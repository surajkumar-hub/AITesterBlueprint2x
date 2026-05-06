# SOP: Jira Integration

## Goal
Establish a deterministic connection to the Jira API to fetch user story details.

## Inputs
- Jira URL (`JIRA_URL`)
- Email (`JIRA_EMAIL`)
- API Token (`JIRA_API_TOKEN`)
- Project Key or Jira ID

## Logic
1. Validate environmental credentials before execution.
2. Hit the `/rest/api/2/issue/{issueId}` endpoint.
3. Extract `summary` and `description`.
4. Drop excessive payload keys (we only return defined JSON data schema).

## Edge Cases
- **401 Unauthorized**: Token expired or invalid. Raise specific error to User.
- **404 Not Found**: Provide clear warning that Jira ID does not exist in project.
