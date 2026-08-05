# 🤖 CodeForge AI

> An Autonomous Multi-Agent Software Engineering Platform built with **LangGraph**, **FastAPI**, and **Groq / Llama 3.3**.

CodeForge AI automates the end-to-end software development lifecycle: from requirement analysis and impact assessment to code generation, iterative validation, automated linting & testing, git commit, and GitHub Pull Request creation.

---

## 🌟 Key Features

- 🎯 **Requirement & Impact Analysis**: Automatically parses technical specifications, assesses module impact, evaluates project feasibility, and flags potential security/architectural risks.
- 🏗️ **Structured Planning & Coding**: Generates step-by-step technical blueprints and writes syntactically valid code tailored to workspace guidelines.
- 🔄 **Self-Healing Iterative Loop**: Automatically catches linting/test failures and re-routes code back to the `coding_agent` for self-healing (up to 3 automated retries).
- 🐙 **Automated Git & GitHub Integration**: Creates isolated git feature branches, commits verified changes, and automatically opens Pull Requests on GitHub.
- 🚀 **REST API Interface**: FastAPI powered endpoints with interactive OpenAPI / Swagger UI documentation.

---

## 🏗️ Multi-Agent Architecture

CodeForge AI uses a dynamic, graph-directed workflow orchestrated by **LangGraph**:

```mermaid
flowchart TD
    Start([START]) --> WorkspaceAgent[Workspace Agent]
    WorkspaceAgent --> RequirementAgent[Requirement Agent]
    RequirementAgent --> ImpactAgent[Impact Agent]
    ImpactAgent --> FeasibilityAgent[Feasibility Agent]
    
    FeasibilityAgent -->|Feasible| RiskAgent[Risk Agent]
    FeasibilityAgent -->|Not Feasible| EndNode([END])
    
    RiskAgent --> PlanningAgent[Planning Agent]
    PlanningAgent --> CodingAgent[Coding Agent]
    CodingAgent --> ValidationAgent[Validation Agent]
    
    ValidationAgent -->|Passed| TestingAgent[Testing Agent]
    ValidationAgent -->|Failed & Retry < 3| CodingAgent
    ValidationAgent -->|Failed & Max Retries| EndNode
    
    TestingAgent -->|Passed| GitAgent[Git Agent]
    TestingAgent -->|Failed & Retry < 3| CodingAgent
    TestingAgent -->|Failed & Max Retries| EndNode
    
    GitAgent --> GitHubPRAgent[GitHub PR Agent]
    GitHubPRAgent --> EndNode
```

### 🧠 Agent Roles

| Agent | Description |
| :--- | :--- |
| **Workspace Agent** | Clones and prepares the target repository workspace. |
| **Requirement Agent** | Parses requirements and technical specs from issue descriptions. |
| **Impact Agent** | Identifies files, functions, and modules impacted by the change. |
| **Feasibility Agent** | Evaluates constraints and determines if the task can be safely fulfilled. |
| **Risk Agent** | Flags security vulnerabilities, breaking changes, and high-risk operations. |
| **Planning Agent** | Constructs step-by-step implementation plans and code modifications. |
| **Coding Agent** | Generates, updates, or refactors project source code. |
| **Validation Agent** | Verifies code syntax, imports, and basic structural validity. |
| **Testing Agent** | Executes linters (`flake8`, `black`) and automated test suites (`pytest`). |
| **Git Agent** | Creates topic branches and commits verified changes locally. |
| **GitHub PR Agent** | Pushes branches and opens Pull Requests on GitHub with detailed descriptions. |

---

## 📁 Directory Structure

```text
CodeForge AI/
├── app/
│   ├── agents/          # Multi-agent implementations (Coding, Validation, Git, etc.)
│   ├── api/             # FastAPI REST endpoints & request handlers
│   ├── config/          # Environment configuration & LLM settings
│   ├── core/            # Core system logic & utilities
│   ├── database/        # Storage & persistence layer
│   ├── graph/           # LangGraph state machine & workflow routing logic
│   ├── indexing/        # Repository indexing & vector embeddings
│   ├── prompts/         # LLM system prompts & templates
│   ├── schemas/         # Pydantic data models & request/response schemas
│   ├── services/        # External services (Git, GitHub, Jira, Markdown)
│   ├── tools/           # Custom agent tools (linter, runner, file parser)
│   └── main.py          # FastAPI application entry point
├── tests/               # Unit & integration test suites
├── workspace/           # Temporary clone area for target repositories
├── .env                 # Environment variables configuration
├── .gitignore           # Git ignore settings
├── requirements.txt     # Python package dependencies
└── README.md            # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites

- **Python**: 3.10+
- **Git**: Installed and configured on your system

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/codeforge-ai.git
cd codeforge-ai
```

### 2. Set Up Virtual Environment

```bash
python -m venv .venv
# On Windows (PowerShell):
.venv\Scripts\Activate.ps1
# On Linux/macOS:
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create or update your `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key
MODEL_NAME=llama-3.3-70b-versatile

# Jira Integration (Optional)
JIRA_BASE_URL=https://your-domain.atlassian.net
JIRA_EMAIL=your_email@domain.com
JIRA_API_TOKEN=your_jira_api_token

# GitHub Integration
GITHUB_TOKEN=your_github_personal_access_token
GITHUB_REPOSITORY=username/repository
```

---

## 🏃 Running the Application

Start the FastAPI development server with Uvicorn:

```bash
uvicorn app.main:app --reload --port 8000
```

Once running, access the interactive OpenAPI documentation at:
- 🌐 **Swagger UI**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- 🔍 **ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 🧪 Running Tests

Execute unit and integration tests using `pytest`:

```bash
pytest tests/
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request or open an Issue.

---

## 📜 License

This project is licensed under the MIT License.
