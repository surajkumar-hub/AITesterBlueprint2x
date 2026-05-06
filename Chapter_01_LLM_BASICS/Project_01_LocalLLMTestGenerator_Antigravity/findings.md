# Findings

## Research, Discoveries, and Constraints

### Design Mockup Discovery
- **Main Interface**: Contains a 'History' sidebar, an input field/chat for "Ask here is here TC for Requirement", and a large output area for generated test cases.
- **Settings Interface**: Contains inputs for LLM settings (Ollama, Groq, OpenAI API keys, etc.), a 'Save' button, and a 'Test Connection' button.

### User Requirements
- **Inputs**: Jira requirements (copy-pasted via chat).
- **Outputs**: Functional and non-functional test cases (both API and Web App) formatted in a Jira-friendly layout/format.
- **LLM Context Options**: Need to support multiple providers (Ollama, LM Studio, Groq, OpenAI, Claude, Gemini) gracefully from the single settings interface.
- **Tech Stack**: Strict adherence to Node.js (TypeScript) for backend and React for Frontend UI.
