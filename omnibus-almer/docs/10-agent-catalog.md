# Omnibus ALMer

## 10 - Agent Catalog

### Purpose

This document provides a high-level catalog of AI agents implemented within Omnibus ALMer.

Detailed implementation, architecture, data requirements, and operational behavior are documented separately for each agent.

---

### Agent Definition Framework

All Omnibus ALMer agents are designed using a common six-part definition framework.

The framework provides a consistent method for specifying agent behavior regardless of whether the agent performs deterministic processing, Knowledge Graph retrieval, Large Language Model interactions, or external system actions.

#### 1. Role

Defines the responsibility and persona of the agent.

Examples:

* Prompt Engineering Agent
* Functional Review Agent
* Security Review Agent
* Release Manager Agent
* Deployment Planner Agent

The Role describes who the agent is within the Application Lifecycle Management process.

---

#### 2. Task

Defines the primary objective of the agent.

Examples:

* Generate implementation-ready prompts
* Review code changes against requirements
* Generate release documentation
* Analyze production logs

The Task describes what the agent is expected to accomplish.

---

#### 3. Context

Defines the information available to the agent while performing its task.

Context may include:

* Knowledge Graph data
* Documentation
* Work Items
* Source Code
* Test Assets
* Security Findings
* Operational Logs
* Historical Incidents

The Context describes what information the agent can use to perform its task.

---

#### 4. Rules

Defines constraints, governance requirements, processing logic, and operational guidance.

Examples:

* Acceptance Criteria take precedence over historical implementations.
* Historical defects should not be reintroduced.
* Production deployments require approval.
* Prompt summarization may occur when configured thresholds are exceeded.

Rules describe how the agent should perform its task.

---

#### 5. Output Format

Defines the expected structure of the agent output.

Examples:

* Coding Prompt
* Review Report
* Test Suite
* Release Notes
* Deployment Plan
* Operational Analysis Report

Output Format ensures consistency and interoperability across agents.

---

#### 6. Review

Defines validation steps performed before the agent completes execution.

Examples:

* Completeness validation
* Threshold validation
* Policy evaluation
* Audit record generation
* Action verification

Review ensures that outputs satisfy quality, governance, and operational requirements before being returned or acted upon.

---

Every detailed agent specification in Omnibus ALMer should define these six elements explicitly.

This framework promotes consistency across agents while allowing each agent to implement domain-specific retrieval, reasoning, and action patterns.

---

### Business Analysis Agents

#### Work Item Constructor Agent

Generates new work items from organizational knowledge sources such as meeting transcripts, operational incidents, recurring support issues, and technical debt findings.

#### Documentor Agent

Generates sprint reports, executive delivery summaries, and portfolio-level reporting artifacts.

---

### Development Agents

### Prompt Engineer Agent

Generates implementation-ready coding prompts by combining work item details, documentation context, historical implementations, defect history, and related test assets.

#### Functional Reviewer Agent

Reviews code changes against requirements and acceptance criteria to validate functional completeness.

#### Security Reviewer Agent

Reviews code changes, dependency updates, and security scan findings to identify security concerns and remediation opportunities.

---

### Quality Engineering Agents

#### Test Case Constructor Agent

Generates test cases and test suites aligned to requirements, acceptance criteria, implementation details, and historical testing patterns.

#### Regression Planner Agent

Identifies regression test coverage requirements based on change impact analysis and dependency relationships.

---

### Release Engineering Agents

#### Release Manager Agent

Creates Release entities from completed Iterations, identifies affected Pipelines and Artifacts, and generates Release Notes.

#### Deployment Planner Agent

Generates environment-specific deployment plans, rollback plans, and Release Changes documentation.

---

### Operations Agents

#### Log Analyzer Agent

Analyzes application logs to identify usage patterns, operational bottlenecks, exception trends, and application health indicators.

#### Support Agent

Assists support teams by correlating incidents, documentation, historical defects, and implementation artifacts to accelerate investigation and root-cause analysis.
