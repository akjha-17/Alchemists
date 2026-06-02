# Omnibus ALMer

## 02 - Backend Architecture

### Purpose

This document describes the backend architecture of the Omnibus ALMer Hackathon POC.

The backend serves as the orchestration layer of the platform and is responsible for coordinating:

* Agent execution
* Knowledge graph access
* LLM interactions
* Action governance
* Policy evaluation
* Action execution
* Audit logging
* External system integrations

The backend is intentionally designed to remain lightweight and implementation-focused for the hackathon while preserving the architectural foundations of the larger Omnibus ALMer vision.

---

## Design Principles

The backend implementation follows several guiding principles.

### Shared Runtime

Agents should not be implemented as independent services.

Instead, all agents execute within a common runtime and differ only in:

* Context retrieval strategy
* Prompt templates
* Output schemas
* Action definitions

This minimizes implementation effort while maximizing consistency.

---

### Governance First

Agent outputs must not directly modify internal repositories or external enterprise systems.
All agent-generated actions pass through the Action Dispatcher before execution.

The Action Dispatcher is responsible for:

1. Policy Evaluation
2. Authorization Decisions
3. Action Execution
4. Audit Logging

This ensures that agents never directly modify internal repositories or external enterprise systems.

---

### Graph-Centric Context Retrieval

Agents do not perform direct enterprise data lookups.

Instead, required context is retrieved from the Omnibus Oracle Knowledge Graph.

This ensures:

* Consistent context retrieval
* Traceability
* Explainability
* Reusability

across all agents.

---

### Auditability by Default

Every significant operation performed by an agent must be observable.

The backend is responsible for capturing:

* Retrieved context
* Prompt construction
* LLM interactions
* Policy evaluations
* Executed actions
* External system interactions

### Agent Execution Record

Each agent execution generates a complete execution record containing:

- Trigger input
- Executed Cypher query
- Retrieved graph context
- Prompt
- LLM response
- Token utilization
- Generated actions
- Policy evaluation request
- Policy evaluation result
- External interactions
- Action execution result
- Execution timestamps

---

## High-Level Backend Architecture

```text
API Layer
    |
    v
Agent Runtime
    |
    +---------------------+
    |                     |
    v                     v
Graph Service       LLM Service
    |                     |
    +----------+----------+
               |
               v
         Action Creation
               |
               v
       Action Dispatcher
               |
               +---- Policy Service
               |
               +---- Internal Actions
               |
               +---- External Actions
               |
               v
         Audit Service
```

---

## Backend Project Structure

```text
backend/

├── main.py
├── config.py
│
├── api/
│   ├── agents.py
│   ├── logs.py
│   └── policies.py
|
├── agents/
│   ├── base_agent.py
│   ├── registry.py
│   ├── wi_constructor.py
│   ├── prompt_engineer.py
│   ├── functional_reviewer.py
│   ├── security_reviewer.py
│   ├── test_case_constructor.py
│   ├── release_manager.py
│   ├── deployment_planner.py
│   ├── documentor.py
│   └── log_analyzer.py
│
├── core/
│   ├── graph_service.py
│   ├── llm_service.py
│   ├── policy_service.py
│   ├── action_dispatcher.py
│   └── audit_service.py
│
├── integrations/
│   ├── azure_devops.py
│   └── opa.py
│
├── data/
│   ├── cypher_queries.py
│   └── prompt_templates.py
│
└── models.py
```

---

## API Layer

### Purpose

The API layer exposes backend capabilities to the frontend.

Responsibilities include:

* Agent execution requests
* Audit log retrieval
* Policy visibility
* Artifact retrieval

The API layer contains no business logic.

Business logic remains within the runtime and service layers.

---

## Agent Runtime

### Purpose

The Agent Runtime provides the common execution framework shared by all agents.

Rather than implementing each agent as a separate application, Omnibus ALMer treats agents as specialized configurations running within a shared execution engine.

---

### Responsibilities

* Agent initialization
* Context retrieval
* Prompt generation
* LLM invocation
* Action creation
* Audit generation

---

### Base Agent

All agents inherit from a common base implementation.

The Base Agent defines the standard execution lifecycle used throughout the platform.

This ensures:

* Consistent behavior
* Consistent governance
* Consistent logging
* Reduced code duplication

---

### Agent Registry

The Agent Registry provides a centralized catalog of supported agents.

Responsibilities include:

* Agent discovery
* Agent registration
* Agent metadata
* Runtime lookup

---

## Core Services

Core Services contain the majority of platform logic.

---

### Graph Service

Provides access to the Omnibus Oracle Knowledge Graph.

Responsibilities include:

* Cypher execution
* Context retrieval
* Relationship discovery
* Traceability support

---

### LLM Service

Provides interaction with Large Language Models.

Responsibilities include:

* Prompt submission
* Response handling
* Token tracking
* Model abstraction

---

### Policy Service

Provides governance evaluation.
The Policy Service is primarily consumed by the Action Dispatcher and is not invoked directly by agents.

Responsibilities include:

* OPA communication
* Policy evaluation
* Authorization decisions
* Compliance enforcement

---

### Action Dispatcher

Provides a standardized execution layer for agent actions.
Agents do not directly execute actions.
Instead, agents generate action objects which are submitted to the Action Dispatcher.

The Action Dispatcher is responsible for:

1. Evaluating applicable policies
2. Determining authorization outcomes
3. Action routing
4. Executing approved actions
5. Recording execution results

The Action Dispatcher acts as the primary enforcement point of the Omnibus Sentinel Governance Plane.

---

### Audit Service

Provides observability and execution tracking.

Responsibilities include:

* Execution logging
* Prompt logging
* Policy logging
* Action logging
* Usage metrics

---

## Integrations

Integrations provide controlled access to external systems.

---

### Azure DevOps Integration

Provides access to Azure DevOps APIs.

Responsibilities include:

* Work item operations
* Pull request operations
* Pipeline operations
* Release operations

---

### OPA Integration

Provides communication with Open Policy Agent.

Responsibilities include:

* Policy submission
* Decision retrieval
* Governance evaluation

---

## Shared Data Assets

The backend contains centralized repositories for reusable assets.

---

### Cypher Query Repository

Stores reusable graph retrieval queries.

Centralizing queries improves:

* Reusability
* Consistency
* Maintainability

---

### Prompt Template Repository

Stores reusable prompt templates used by agents.

Centralizing prompts improves:

* Prompt consistency
* Ease of iteration
* Maintainability

---

## Internal Action Model

All actions share a common structure consisting of:

- Action Type
- Action Payload
- Source Agent
- Execution Metadata

Policies evaluate actions rather than raw agent outputs, providing a consistent governance model across all agents.

Actions generated by agents are categorized as:

### Internal Actions

Actions affecting Omnibus ALMer-owned artifacts.

Examples include:

* Generated prompts
* Test plans
* Release notes
* Deployment plans
* Release changes documents
* Analytical reports

---

### External Actions

Actions affecting enterprise systems.

Examples include:

* Work item creation
* Pull request comments
* Work item updates
* Pipeline interactions

All actions are evaluated through governance controls before execution.

---

## Execution Lifecycle

Every agent execution follows the same lifecycle.

```text
User Request
      |
      v
Agent Runtime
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
Action Creation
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
      |       |
      |       v
      | Action Execution
      |       |
      +-------+
      |
      v
Audit Logging
      |
      v
Response Generation
```

This lifecycle ensures consistency, explainability, and governance across all Omnibus ALMer agents.

---

## Future Evolution

The backend architecture intentionally prioritizes simplicity for the hackathon implementation.

Future iterations may introduce:

* Dynamic agent registration
* Event-driven execution
* Distributed workers
* GraphQL interfaces
* MCP interfaces
* Multi-agent orchestration
* Additional enterprise integrations

These capabilities are outside the scope of the hackathon POC.
