# SOP: LLM Orchestrator

## Goal
Provide a uniform boundary for LLM Completions (Ollama, Groq, Grok).

## Inputs
- Selected Provider (`LLM_PROVIDER`)
- Prompt Context (Jira User Story + Test Plan Template context)
- User Additions (`additional_context`)

## Logic
1. Dynamically select endpoint based on `LLM_PROVIDER`.
2. For Ollama: Direct REST call to `http://localhost:11434/api/generate`.
3. For Groq/Grok: Authenticated API call via `requests` module using explicit headers.
4. Return strictly Markdown structured content.

## Edge Cases
- **Connection Refused**: Specifically for local Ollama - ensure agent catches connection errors gracefully and suggests checking if Ollama is running.
