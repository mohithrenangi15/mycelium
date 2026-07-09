# 🌱 Mycelium

> **AI-native workflow orchestration platform for designing, executing, and monitoring intelligent automation pipelines.**

Mycelium is a visual workflow orchestration platform that enables users to build AI-powered workflows using modular nodes. It combines graph-based workflow validation, dependency-aware execution, and LLM integration to automate complex AI tasks through an extensible execution engine.

Rather than executing workflows as simple linear sequences, Mycelium models them as **Directed Acyclic Graphs (DAGs)**, allowing node dependencies to be validated, ordered, and executed in a predictable and scalable manner.

---

# Key Features

- Interactive drag-and-drop workflow builder
- DAG-based workflow execution engine
- Graph validation and cycle detection
- Dependency resolution using Topological Sorting
- Modular node architecture
- AI node integration using OpenAI APIs
- RESTful backend built with FastAPI
- Persistent workflow storage using SQLAlchemy
- Workflow execution history and metadata persistence
- Extensible architecture for future asynchronous execution

---

# System Architecture

<p align="center">
    <img src="docs/mycelium-system-architecture.png" width="900">
</p>

The platform follows a layered architecture separating the user interface, execution engine, AI services, and persistence layer to keep responsibilities modular and maintainable.

---

# ⚡ Workflow Execution Pipeline

<p align="center">
    <img src="docs/workflow-execution-pipeline.png" width="900">
</p>

The execution engine processes workflows through the following stages:

1. **Workflow Serialization** – The React frontend converts the visual workflow into a structured JSON representation.
2. **Graph Validation** – The backend validates the workflow structure and detects invalid graph configurations.
3. **Cycle Detection** – Directed graph traversal ensures that circular dependencies are eliminated before execution.
4. **Topological Scheduling** – Nodes are ordered according to dependency relationships using Topological Sort.
5. **Workflow Execution** – Nodes are executed in dependency order while passing outputs between connected components.
6. **AI Invocation** – AI-enabled nodes communicate with external language models through the AI service layer.
7. **Persistence** – Workflow metadata and execution results are stored through the persistence layer.
8. **Response Generation** – Execution results are returned to the frontend for visualization.

---

# 🛠️ Tech Stack

## Backend

- Python
- FastAPI
- SQLAlchemy

## Frontend

- React.js
- Tailwind CSS

## AI

- OpenAI API (BYOK(Bring-Your-Own-Key) based)
- Gemini API (BYOK(Bring-Your-Own-Key) based)
- Grok API (Free Tier)
- Ollama API (Free Tier)

## Current Database

- SQLite

## Planned Infrastructure

- PostgreSQL
- Redis
- Celery
- Docker

---

# 📂 Project Structure

```text
mycelium/
│
├── backend/
│   ├── database.py       # Database configuration
│   ├── engine.py         # DAG validation & scheduling
│   ├── executor.py       # Workflow execution logic
│   ├── llm_service.py    # AI service integration
│   ├── main.py           # FastAPI application
│   └── models.py         # Database models
│
├── frontend/
│   ├── src/
│   └── public/
│
├── docs/
│   ├── system-architecture.png
│   └── execution-pipeline.png
│
└── README.md
```

---

# Getting Started

## Clone Repository

```bash
git clone https://github.com/mohithrenangi15/mycelium.git
cd mycelium
```

---

## Backend

Install dependencies

```bash
pip install -r requirements.txt
```

Run the API

```bash
uvicorn backend.main:app --reload
```

---

## Frontend

```bash
cd frontend

npm install

npm start
```

---

# Design Philosophy

Modern AI applications increasingly rely on interconnected workflows rather than isolated prompts. Mycelium explores how graph-based execution engines, modular node systems, and AI services can be combined into a flexible orchestration platform.

The project emphasizes:

- Separation of concerns
- Graph-driven execution
- Extensible node architecture
- Maintainable backend design
- AI service abstraction

These principles make it easier to extend the platform with new node types, execution strategies, and infrastructure components.

---

# Roadmap

- [ ] PostgreSQL integration
- [ ] Redis-backed task queue
- [ ] Celery worker integration
- [ ] Docker containerization
- [ ] JWT Authentication
- [ ] WebSocket execution updates
- [ ] Workflow versioning
- [ ] Multi-user workspaces
- [ ] Plugin SDK for custom nodes
- [ ] Multi-LLM provider support (OpenAI, Gemini, Claude, Ollama)

---

# Screenshots

## Workflow Builder

Coming Soon


---

#  Author

**Mohith Renangi**

Backend Developer | AI Engineer

- GitHub: https://github.com/mohithrenangi15
- LinkedIn: https://www.linkedin.com/in/mohith-renangi-aalb1728a

---

⭐ **If you found this project interesting, consider giving it a star!**
