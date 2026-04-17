# 🚀 PARABANK INTELLIGENT QA

**Name:** Aswathy K C  
**Track:** QA / Testing
**Lab Name:** Capstone Sandbox — Full Agent Pipeline  

---

## 🚀 Project Overview

**PARABANK INTELLIGENT QA** is a cutting-edge multi-agent system designed to revolutionize the QA lifecycle. By integrating AI-driven agents into a unified pipeline, it bridges the gap between business requirements in Jira and executable automation code in Playwright. This project showcases the power of agentic orchestration, tool-calling, and persistent memory in modern software testing.

---

## 📋 What it does

The application streamlines the automation process through a series of specialized steps:

1.  **Requirement Extraction**: Connects to **Jira** via REST API to fetch user story details and acceptance criteria.
2.  **BDD Generation**: Automatically generates **Gherkin BDD scenarios** based on the fetched story content.
3.  **Automation Scripting**: Creates executable **Playwright Python** automation scripts tailored to the UI of the Parabank application.
4.  **Verification & Analysis**: Conducts a **Coverage Gap Analysis** to identify untested edge cases or missing requirements.
5.  **Memory & Persistence**: Maintains a detailed history and state in `memory.json`, allowing for full traceability and historical review of all generated artifacts.
6.  **Interactive Dashboard**: Provides a premium **Streamlit UI** to trigger individual agent tasks or execute the complete full-pipeline flow with a single click.

---



## ✨ Key Features

- End-to-end agentic pipeline
- Tool-calling architecture with a central registry
- Multi-agent system with Jira, Gherkin, Playwright, Coverage, Memory, and Orchestrator agents
- Memory persistence and history tracing in `memory.json`
- Streamlit UI for interactive execution and review
- Screenshot capture support for execution steps
- Full pipeline orchestration with `🚀 Run Full Pipeline`

## 🧠 Why Agentic Architecture?

Agentic architecture enables modular, scalable automation.
This project separates responsibilities across specialized agents, while an orchestrator controls flow and dynamically invokes tools.
That decoupling improves maintainability, allows new tools to be added easily, and ensures the UI stays lightweight and focused.

## Architecture Diagram

### Mermaid Diagram

```mermaid
graph TD
  A[User Input] --> B[Streamlit UI]
  B --> C[Orchestrator Agent]
  C --> D[Tool Registry]
  D --> E[Jira Tool]
  D --> F[Gherkin Tool]
  D --> G[Playwright Tool]
  D --> H[Coverage Tool]
  E --> I[Memory]
  F --> I
  G --> I
  H --> I
  I --> B
```

## Architecture Summary

- **Streamlit UI** provides the user interface and controls.
- **Orchestrator Agent** manages the execution flow.
- **Tool Registry** maps tool names to implementations.
- **Tools** include Jira fetching, Gherkin generation, Playwright script generation, and coverage analysis.
- **Memory Storage** tracks history, pipeline results, and current story state.

## Agent Responsibilities

- **Orchestrator Agent**: Controls pipeline flow and invokes the registered tools.
- **Jira Agent**: Fetches Jira story details using Jira REST API.
- **Gherkin Agent**: Generates BDD scenarios from Jira story content.
- **Playwright Agent**: Creates Playwright automation scripts for Parabank.
- **Coverage Agent**: Produces coverage gap analysis based on story content.
- **Memory Agent**: Stores and retrieves history, current story state, and pipeline execution results.

## Memory & Tool-calling Flow

- Tool implementations are defined in `tools/tool_registry.py`.
- The orchestrator uses `OrchestratorAgent.call_tool(...)` to invoke tools by name.
- Pipeline output is saved to `memory.json` and available for history review.
- History entries include story ID, action type, content, and timestamp.

### Example Tool Call

```python
orchestrator.call_tool("gherkin", jira_data)
```

## UI Flow

1. Enter Jira connection details and Jira Story ID.
2. Click `Fetch Jira story` to load story metadata.
3. Use individual generation buttons for Gherkin, Playwright, and coverage.
4. Click `🚀 Run Full Pipeline` to execute the full agentic pipeline.
5. Review generated outputs in the UI and download artifacts.
6. Inspect history entries from prior pipeline runs.

## Screenshots

- Execution screenshots are saved under `screenshots/<story_key>/<timestamp>/`.
- Screenshots are captured silently and are not previewed within the output tabs.

## Tech Stack

- Python
- Streamlit
- Playwright
- Jira REST API
- Local file-based memory persistence (`memory.json`)
- LLM model reference: `llama-3.3-70b-versatile`

## Setup

```powershell
cd c:\Users\aswathy.kc\PARABANK_ALLTRACK
python -m pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the repository root with the following values:

```env
GROQ_MODEL=llama-3.3-70b-versatile
GROQ_PROVIDER=Groq
GROQ_API_KEY=<your-groq-api-key>
JIRA_BASE_URL=https://your-domain.atlassian.net
JIRA_USER_EMAIL=<your-email>
JIRA_API_KEY=<your-jira-api-key>
```

`streamlit_app.py` loads `.env` automatically when present.

## How to Run

```powershell
# Install dependencies
python -m pip install -r requirements.txt

# Run the application
python src/run_app.py
```

If the browser does not open automatically, copy the local URL shown in the terminal (usually `http://localhost:8501`).

## Folder Structure

```text
PARABANK_ALLTRACK/
├── src/                    # All core logic and source code
│   ├── agents/             # Multi-agent implementations (Jira, Gherkin, etc.)
│   ├── tools/              # Central tool registry
│   ├── utils/              # Path & environment utilities
│   ├── pipeline.py         # Orchestrated pipeline runner
│   ├── run_app.py          # Main application launcher
│   ├── streamlit_app.py    # Streamlit UI implementation
│   └── __init__.py
├── screenshots/            # Output screenshots from automation runs
├── tests/                  # Test suites
├── .env                    # Environment configuration (Private)
├── memory.json             # Persistent history and pipeline state
├── README.md               # User documentation & submission details
└── requirements.txt        # Python dependencies
```

## Project Files

- `src/streamlit_app.py` — Main Streamlit application
- `src/run_app.py` — Streamlit launcher
- `src/pipeline.py` — Orchestrated full pipeline runner
- `src/tools/tool_registry.py` — Central tool registry
- `src/agents/orchestrator_agent.py` — Orchestrator agent implementation
- `src/agents/` — Agent modules (Jira, Gherkin, Playwright, Coverage, etc.)
- `src/utils/paths.py` — Centralized path management
- `memory.json` — Root-level history store
- `screenshots/` — Root-level screenshot storage

## 🔁 End-to-End Pipeline Flow

1. User enters Jira Story ID
2. Jira Agent fetches story details
3. Gherkin Agent generates BDD scenarios
4. Playwright Agent generates automation scripts
5. Coverage Agent analyzes gaps
6. Orchestrator coordinates execution
7. Results stored in memory.json
8. Outputs displayed in UI

## ✅ Assignment Requirement Coverage

| Requirement              | Status |
|--------------------------|--------|
| Memory                   | ✅ Implemented (`memory.json`) |
| Tool Calling             | ✅ Implemented (Tool Registry + Orchestrator) |
| 2+ Agents                | ✅ 6 Agents |
| End-to-End Pipeline      | ✅ Implemented (`run_pipeline`) |
| Working UI (Streamlit)   | ✅ Implemented |

## 📝 Observations

- **Multi-agent orchestration improves modularity**: Decoupling tasks into specialized agents (Jira, Gherkin, Playwright, etc.) makes the system easier to scale and maintain.
- **Tool-calling reduces code duplication**: Centralizing logic into tools allows different agents and the UI to reuse the same functionality efficiently.
- **Memory persistence helps in traceability**: Storing history in `memory.json` allows users to review past executions and provides context for future agent actions.
- **Playwright scripts generated dynamically reduce manual effort**: Automating the conversion of Jira stories to executable scripts significantly accelerates the QA lifecycle.

## 🛠 Latest Changes

- **Project Structure Flattened**: Moved all core logic and files from `src/` to the project root to simplify imports and resolve `ModuleNotFoundError` issues.
- **Centralized Path Management**: Improved environment variable loading and file path consistency across the project using `utils/paths.py`.
- **Root .env Support**: Fixed the application to correctly load credentials from the project root's `.env` file regardless of the execution context.
- **Jira Issue Pre-fill**: Added support for pre-filling the Jira Story ID field via `JIRA_ISSUE_KEY` or `JIRA_STORY_ID` environment variables.
- **PlaywrightAgent Bug Fix**: Resolved a `NameError` in script generation where an incorrect variable name was being referenced.
