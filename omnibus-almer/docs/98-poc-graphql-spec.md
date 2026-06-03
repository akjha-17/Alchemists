# Omnibus-Oracle GraphQL Consumer API Specification (POC)

## Purpose

This document defines the GraphQL consumer API for the Omnibus-Oracle Proof of Concept.

The purpose of this API is NOT to expose the entire Neo4j graph.

The purpose is to demonstrate that Omnibus-Oracle can act as an AI-consumption-ready enterprise knowledge platform.

External consumers should be able to retrieve rich contextual knowledge through a single GraphQL query without requiring knowledge of:

* Neo4j
* Cypher
* Knowledge Graph implementation details
* Enterprise source systems

The GraphQL API should expose business-friendly knowledge queries rather than graph internals.

---

# Technology Stack

## Backend

Python FastAPI

## GraphQL Framework

Preferred:

```text
Strawberry GraphQL
```

Alternative:

```text
Graphene
```

## Database

Neo4j Community Edition

## Data Access

Neo4j Python Driver

---

# Design Principles

## Principle 1

Expose knowledge, not graph structure.

Bad:

```graphql
query {
  methods {
    methodName
  }
}
```

Good:

```graphql
query {
  workItem(id:"WI-100") {
    impactedFlows {
      flowName
    }
  }
}
```

---

## Principle 2

Return graph-shaped contextual responses.

The value of Omnibus-Oracle is contextual retrieval.

Each query should return a rich neighborhood of connected knowledge.

---

## Principle 3

Hide Cypher from consumers.

Consumers interact only through GraphQL.

Cypher remains an internal implementation detail.

---

## Principle 4

Optimize for demo value.

The API does not need to expose all node types.

The API only needs to demonstrate the value of Omnibus-Oracle.

---

# GraphQL Endpoint

Single endpoint:

```http
POST /graphql
```

No authentication required for POC.

GraphQL Playground should be enabled.

---

# Root Queries

Expose exactly five root queries.

---

## workItem

### Input

```graphql
workItem(id: String!)
```

### Purpose

Retrieve a Work Item together with all relevant contextual knowledge.

### Response

```text
WorkItem
├── Related Documentation
├── Related Bugs
├── Implementation Methods
├── Impacted Flows
├── Pull Requests
└── Related Incidents
```

### Example

```graphql
query {

  workItem(id:"WI-100") {

    workItemId

    title

    state

    relatedDocuments {
      title
      similarityScore
    }

    implementationMethods {
      methodName
      className
    }

    impactedFlows {
      flowName
    }

    relatedIncidents {
      incidentId
      title
      severity
    }
  }
}
```

---

## incident

### Input

```graphql
incident(id: String!)
```

### Purpose

Retrieve operational context surrounding an Incident.

### Response

```text
Incident
├── Environment
├── Current Release
├── Related Documentation
├── Related Work Items
├── Impacted Flows
└── Recent Flow Metrics
```

### Example

```graphql
query {

  incident(id:"INC-100") {

    incidentId

    title

    severity

    environment {
      environmentName
    }

    currentRelease {
      releaseName
    }

    relatedDocuments {
      title
      similarityScore
    }

    impactedFlows {

      flowName

      latestMetric {
        riskScore
        fragilityScore
        criticalityScore
      }
    }
  }
}
```

---

## flow

### Input

```graphql
flow(id: String!)
```

### Purpose

Retrieve business flow context.

### Response

```text
Flow
├── Methods
├── Recent Metrics
├── Exceptions
├── Related Work Items
├── Related Bugs
└── Related Incidents
```

### Example

```graphql
query {

  flow(id:"FLOW-100") {

    flowName

    methods {
      methodName
    }

    latestMetric {
      riskScore
      fragilityScore
      criticalityScore
    }

    exceptions {
      exceptionName
      count
    }

    relatedWorkItems {
      title
    }

    relatedIncidents {
      title
    }
  }
}
```

---

## release

### Input

```graphql
release(id: String!)
```

### Purpose

Retrieve release intelligence.

### Response

```text
Release
├── Iteration
├── Artifacts
├── Pipelines
├── Affected Flows
└── Deployment History
```

### Example

```graphql
query {

  release(id:"REL-100") {

    releaseName

    iteration {
      iterationName
    }

    artifacts {
      artifactName
      version
    }

    pipelines {
      pipelineName
    }

    affectedFlows {
      flowName
    }

    deploymentHistory {
      environmentName
      deploymentTimestamp
      deploymentStatus
    }
  }
}
```

---

## search

### Input

```graphql
search(query: String!)
```

### Purpose

Demonstrate GraphRAG-style semantic retrieval.

### Response

```text
Search Result
├── Work Items
├── Bugs
├── Incidents
└── Documentation Sections
```

### Example

```graphql
query {

  search(query:"customer search performance issue") {

    workItems {
      title
    }

    bugs {
      title
    }

    incidents {
      title
    }

    documents {
      title
      similarityScore
    }
  }
}
```

---

# Neo4j Query Strategy

Resolvers should execute handcrafted Cypher queries.

Do NOT expose arbitrary Cypher execution through GraphQL.

Each root query should internally perform graph traversals and return enriched contextual responses.

The objective is to demonstrate Omnibus-Oracle knowledge retrieval capabilities rather than graph database capabilities.

---

# GraphQL Schema Philosophy

The GraphQL schema should be consumer-centric.

Consumers should think in terms of:

* Work Items
* Incidents
* Releases
* Flows
* Search

Consumers should NOT think in terms of:

* Nodes
* Relationships
* Cypher
* Graph Database Internals

---

# Demo Objective

The GraphQL API should enable the following statement during the demonstration:

> Omnibus-Oracle exposes AI-consumption-ready enterprise knowledge through GraphQL APIs. External AI systems such as Azure AI Foundry, Microsoft Copilot Studio, LangGraph, CrewAI, Semantic Kernel, or custom agents can consume rich contextual enterprise knowledge through a single endpoint without integrating individually with Azure DevOps, SharePoint, SonarQube, Trivy, JFrog, monitoring platforms, or Neo4j itself.

The GraphQL endpoint should clearly demonstrate Omnibus-Oracle's role as a centralized enterprise knowledge platform rather than merely a graph database.
