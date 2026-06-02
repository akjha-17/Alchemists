# Omnibus ALMer

## 01 - Hackathon POC Architecture

### Purpose

This document describes the implementation architecture of the Omnibus ALMer Proof of Concept (POC) developed for the TIC-Novate Hackathon.

The objective of the POC is to demonstrate the core architectural concepts of Omnibus ALMer:

* Knowledge Graph-driven Application Lifecycle Management
* Agent-assisted software delivery
* Explainable AI
* Policy-driven governance
* End-to-end lifecycle traceability

The architecture described in this document represents the implementation that will be built for the hackathon demonstration and intentionally simplifies aspects of the long-term platform vision.

---

### POC Scope

The POC focuses on demonstrating:

* Knowledge Graph-based context retrieval
* Agent execution workflows
* AI-assisted lifecycle activities
* Policy-driven governance
* Controlled enterprise system interactions
* Auditability and observability
* Azure DevOps integration

The following capabilities are intentionally excluded from the POC:

* Real-time data ingestion
* Event-driven synchronization
* Webhook processing
* Multi-tenant deployment
* Distributed execution
* Autonomous agent collaboration
* Production-scale operational concerns

The POC operates on a curated and pre-populated enterprise knowledge graph specifically prepared for demonstration scenarios.

---

### Architectural Overview

The POC consists of four primary runtime components and one external enterprise integration.:

```text
+---------------------------------------------------+
|                 User Interface                    |
|                 React Dashboard                   |
+-------------------------+-------------------------+
                          |
                          v
+----------------------------------------------------+
|                 FastAPI Backend                    |
|                                                    |
|  Agent Runtime                                     |
|  Action Dispatcher                                 |
|  Audit Service                                     |
|  Policy Service                                    |
|  Azure DevOps Integration                          |
+-----------+------------------+---------------------+
        |              |                  |
        |              |                  |
        v              v                  v
  +-----------+  +-----------+      +------------------------+
  |   Neo4j   |  |    OPA    |      | Azure DevOps, Jfrog,   |
  | Knowledge |  |  Policies |      | SonarQube, SharePoint, |
  |   Graph   |  |   Rego    |      | BMC-Helix, Grafana ... |
  +-----------+  +-----------+      +------------------------+
```

---

### Repository Structure

The hackathon implementation uses a single source repository.

```text
omnibus-almer/

├── frontend/
│
├── backend/
│
├── neo4j/
│
├── opa/
│
├── docs/
│
├── docker-compose.yml
│
└── README.md
```

---

## Frontend

### Technology

* React
* TypeScript
* Vite

### Purpose

The frontend serves as the primary interaction layer for users.

Its responsibilities include:

* Agent execution
* Generated artifact review
* Governance visibility
* Audit trail visualization
* Operational insight visualization

The frontend contains no business logic and acts solely as a presentation and interaction layer.

---

## Backend

### Technology

* Python
* FastAPI

### Purpose

The backend acts as the orchestration layer of Omnibus ALMer.

All agent execution, graph access, policy evaluation, audit logging, and external system interactions are coordinated through the backend.

---

### Core Components

#### Agent Runtime

Provides the common execution framework used by all agents.

Responsibilities include:

* Agent lifecycle management
* Context assembly
* Prompt construction
* LLM invocation
* Result processing

---

#### Graph Service

Provides controlled access to the enterprise knowledge graph.

Responsibilities include:

* Context retrieval
* Graph traversal
* Relationship discovery
* Traceability support

---

#### LLM Service

Provides access to Large Language Models used by agents.

Responsibilities include:

* Prompt submission
* Response handling
* Model abstraction
* Token accounting

---

#### Policy Service

Provides governance enforcement through OPA and Rego policies. Governance evaluation capabilities are used by the Action Dispatcher. Rather than being invoked directly by agents, the Policy Service evaluates generated actions before execution.

Responsibilities include:

* Policy evaluation
* Authorization decisions
* Governance controls
* Compliance validation

---

#### Action Dispatcher

Provides a standardized execution layer between agent outputs and downstream systems.
Agents do not directly modify internal repositories or external enterprise systems. Instead, all actions are routed through the Action Dispatcher.

Responsibilities include:
1. Receiving generated actions
2. Evaluating applicable policies
3. Determining authorization outcomes
4. Executing approved actions
5. Recording execution results

The Action Dispatcher acts as the primary enforcement point of the Omnibus Sentinel Governance Plane.

---

#### Audit Service

Provides observability and traceability for every agent execution.

Responsibilities include:

* Execution logging
* Prompt logging
* Policy logging
* Action logging
* Usage analytics

---

#### Azure DevOps Integration

Provides controlled access to Azure DevOps APIs.

Responsibilities include:

* Work item operations
* Pull request operations
* Pipeline operations
* Release operations

---

## Knowledge Graph

### Technology

* Neo4j Community Edition

### Purpose

The Neo4j graph serves as the shared enterprise memory used by all agents.

The graph contains interconnected software delivery artifacts spanning requirements, development, testing, release management, security, and operations.

For the hackathon POC, the graph is manually curated and pre-populated.

No live ingestion is performed.

Detailed graph design is documented separately.

---

## Governance Layer

### Technology

* Open Policy Agent (OPA)
* Rego Policies

### Purpose

The Governance Layer acts as a control plane between AI agents and downstream actions.

No internal or external action may be executed before policy evaluation. Policy evaluation is performed as part of the Action Dispatcher workflow, ensuring that all generated actions pass through a single governance enforcement point before execution.

The Governance Layer ensures that all agent actions remain explainable, auditable, and compliant with organizational controls.

---

### Governance Responsibilities

* Policy evaluation
* Action authorization
* Compliance enforcement
* Human approval enforcement
* Operational guardrails

---

## Agent Runtime Model

All agents share a common execution framework.

Agents differ only in:

* Context retrieval strategy
* Prompt templates
* Output schemas
* Action definitions

This approach enables consistent governance, observability, and maintainability across the platform.

---

## Agent Execution Flow

```text
User
  |
  v
Agent Trigger
  |
  v
Cypher Query
  |
  v
Graph Context Retrieval
  |
  v
Prompt Construction
  |
  v
LLM Invocation
  |
  v
Action Dispatcher
  |
  v
Policy Evaluation
  |
  +---- DENY
  |
  +---- ALLOW
  |         |
  |         +---- Internal Actions
  |         |        |
  |         |        +--> Store Prompt
  |         |        +--> Store Test Plan
  |         |        +--> Store Release Notes
  |         |        +--> Store Analysis
  |         |        +--> ...
  |         |        +--> All other agent generated artifacts
  |         | 
  |         +---- External Actions
  |                  |
  |                  +--> Azure DevOps
  |                  +--> Future Integrations  
  |
  v
Audit Logging
```

---

## Auditability and Observability

Every agent execution produces a complete execution record.

Captured information includes:

* Agent identity
* User input
* Retrieved context
* Prompt
* LLM response
* Token utilization
* Generated action
* Policy evaluation request
* Policy evaluation result
* External system interactions
* Execution timestamps

This information is exposed through the platform to support explainability, governance, troubleshooting, and operational visibility.

---

## Local Deployment

The POC is designed to run entirely on a developer workstation.

Runtime containers:

* Frontend
* Backend
* Neo4j
* OPA

Startup command:

```bash
docker compose up
```

This launches the complete Omnibus ALMer platform locally.

---

## Future Evolution

The POC architecture intentionally prioritizes demonstrability over completeness.

Future platform evolution may introduce:

* Automated data ingestion
* Event-driven synchronization
* Webhook processing
* GraphQL APIs
* MCP-compatible interfaces
* Additional enterprise integrations
* Multi-agent orchestration
* Distributed execution models
* Multi-tenant deployment support

These capabilities are outside the scope of the hackathon implementation and are documented separately as part of the long-term platform architecture.
