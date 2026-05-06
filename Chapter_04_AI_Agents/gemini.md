# 📋 Project Constitution / Gemini State Tracking

## Data Schemas

### Input Payload (Setup Connections)
```json
{
  "jira_connection": {
    "connection_name": "string",
    "jira_url": "string",
    "jira_email": "string",
    "api_token": "string"
  },
  "llm_connection": {
    "provider": "enum[Ollama, GROQ, Grok]",
    "api_key": "string",
    "endpoint_url": "string (optional, for Ollama: http://localhost:11434)"
  }
}
```

### Prompt Generation Payload
```json
{
  "project_key": "string",
  "jira_id": "string",
  "additional_context": "string",
  "fetched_issue_data": {
    "title": "string",
    "description": "string",
    "acceptance_criteria": "string"
  }
}
```

### Output Delivery Payload
```json
{
  "generated_test_plan": "markdown_string (mapped to Test Plan - Template.docx format)",
  "status": "success | error",
  "message": "string"
}
```

## Behavioral Rules
1. **Test Connection Before Generation**: The system must have a "Test Connection" capability for both Jira and LLM settings to ensure valid credentials before proceeding.
2. **Dynamic Integrations**: Allow connecting to Jira on the fly and optionally setting up an LLM context (Ollama, Groq, Grok).
3. **Template Mapping**: Ensure the output strictly follows the schema defined in `Test Plan - Template.docx`.

## Architectural Invariants
1. Must adhere strictly to A.N.T. 3-Layer Architecture.
2. Logic updates in `architecture/` must precede code updates in `tools/`.
3. Must use deterministic logic where LLMs are not required.
