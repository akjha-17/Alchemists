# Omnibus ALMer

> **Knowledge Graph–powered ALM platform with governed AI agents across the software delivery lifecycle.**

TIC-Novate 2026 Hackathon Entry

## Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 20+ (for local frontend dev)
- Python 3.11+ (for local backend dev)

### Run with Docker Compose

```bash
# Clone and start all services
cd omnibus-almer
docker-compose up --build
```

Services:
- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **Neo4j Browser**: http://localhost:7474 (neo4j / omnibus2026)
- **OPA**: http://localhost:8181

### Seed the Knowledge Graph

After Neo4j is running, open http://localhost:7474 and run the contents of `neo4j/seed/001_seed_data.cypher`.

Or via command line:
```bash
cat neo4j/seed/001_seed_data.cypher | docker exec -i omnibus-neo4j cypher-shell -u neo4j -p omnibus2026
```

### Local Development (without Docker)

**Backend:**
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

## Architecture

```
┌─────────────────────────────────────────────┐
│          React Dashboard (Vite)             │
└─────────────────────┬───────────────────────┘
                      │ REST API
                      ▼
┌─────────────────────────────────────────────┐
│           FastAPI Backend                    │
│  ┌─────────┐ ┌──────────────┐ ┌─────────┐  │
│  │ Agents  │→│ Action       │→│ OPA     │  │
│  │ (8)     │ │ Dispatcher   │ │ Policy  │  │
│  └─────────┘ └──────────────┘ └─────────┘  │
│        ↕              ↕              ↕      │
│   ┌─────────┐  ┌───────────┐  ┌────────┐  │
│   │ Neo4j   │  │ Audit Svc │  │ ADO    │  │
│   │ Graph   │  │           │  │ API    │  │
│   └─────────┘  └───────────┘  └────────┘  │
└─────────────────────────────────────────────┘
```

## Three Planes

1. **ALMEer** — Application & Agent Plane (8 AI agents)
2. **Omnibus Oracle** — Knowledge & Data Plane (Neo4j graph)
3. **Omnibus Sentinel** — Governance & Control Plane (OPA/Rego)

## Agents

| Agent | Purpose | LLM? |
|-------|---------|------|
| WI Constructor | Generate work items from descriptions | Yes |
| Prompt Engineer | Assemble coding prompts from graph | No |
| Functional Reviewer | Map AC coverage in PRs | Yes |
| Security Reviewer | Analyze findings, recommend fixes | Yes |
| Test Case Constructor | Generate test plans | Yes |
| Documentor | Sprint reports & release notes | Yes |
| Release Planner | Deployment plans | Yes |
| Log Analyzer | Flow fragility analysis | Yes |
