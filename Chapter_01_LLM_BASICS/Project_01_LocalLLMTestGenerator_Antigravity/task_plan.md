# Task Plan & Blueprint

## Blueprint Overview
**Project Name**: Local LLM Test Case Generator
**Goal**: Generate functional and non-functional API and Web App test cases in Jira format based on Jira requirements input.
**Tech Stack**: Node.js backend (TypeScript), React frontend.
**LLM Integrations**: Ollama, LM Studio, Groq, OpenAI, Claude, Gemini.

## Phases, Goals, and Checklists

### Phase 1: Initialization & Discovery
- [x] Create initialization files (task_plan, findings, progress, context)
- [x] Ask discovery questions to understand the project
- [x] Analyze Design Mockup configurations
- [ ] Draft Blueprint and present for approval (Current)

### Phase 2: Setup & Architecture
- [ ] Initialize Node.js + TypeScript Backend
- [ ] Initialize React Frontend
- [ ] Setup API routes for LLM providers

### Phase 3: Frontend Development
- [ ] Build Main Layout (Sidebar for History, Main Chat/Input Area, Output Area)
- [ ] Build Settings Page (Inputs for Ollama, LM Studio, Groq, OpenAI, Claude, Gemini configs)
- [ ] Build 'Test Connection' and 'Save' actions in Settings

### Phase 4: Backend & LLM Integration
- [ ] Implement adapter pattern for LLM API Providers
- [ ] Create endpoint for processing User Prompts (Jira Requirements)
- [ ] Implement prompt engineering to enforce Jira format output (functional and non-functional test cases)
