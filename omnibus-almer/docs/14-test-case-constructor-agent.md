# Omnibus ALMer

## 14 - Test Case Constructor Agent

### Purpose

The Test Case Constructor Agent generates manual test scenarios for a Work Item using business requirements, acceptance criteria, documentation context, historical testing patterns, and historical defect knowledge.

The agent is intended to support Quality Engineering teams by producing requirement-driven test suites before implementation begins.

The agent focuses on validating business behavior and does not use implementation code as a primary input.

This ensures generated test scenarios remain aligned to requirements rather than implementation details.

---

### Agent Category

Quality Engineering Agent

---

### Primary Objective

Generate comprehensive manual test scenarios that validate:

* Business requirements
* Acceptance Criteria
* Functional workflows
* Edge cases
* Negative scenarios
* Historical defect areas

The generated test suite should provide sufficient coverage to validate successful implementation of the Work Item.

---

### Agent Definition Model

#### Role

Test Case Constructor Agent

Acts as an experienced Quality Engineer responsible for designing requirement-driven test scenarios.

---

#### Task

Generate a structured manual test suite for a Work Item.

The test suite should validate both explicit requirements and commonly impacted behaviors identified from historical testing and defect data.

---

#### Context

The agent retrieves:

* Work Item Details
* Acceptance Criteria
* Documentation Sections
* Historical Test Case Patterns
* Historical Defect Patterns

---

#### Rules

##### Requirement Priority

Work Item requirements and Acceptance Criteria are the primary source of truth.

Generated tests must directly validate the intended business behavior.

---

##### Documentation Usage

Documentation provides contextual understanding of the business capability and surrounding workflows.

Documentation does not override Acceptance Criteria.

---

##### Historical Testing Awareness

Historical test cases should be analyzed to identify recurring testing patterns.

Historical test cases should not be copied directly into the generated test suite.

---

##### Historical Defect Awareness

Historical defects should be analyzed to identify frequently missed scenarios and recurring risk areas.

The generated test suite should intentionally include coverage for historically problematic areas when relevant.

---

##### Traceability Requirement

Every generated test case should be traceable to:

* Work Item
* Acceptance Criterion
* Historical Pattern (when applicable)
* Historical Defect Area (when applicable)

---

#### Output Format

Structured Manual Test Plan.

---

#### Review

Before producing a final test suite the agent must verify:

* Every Acceptance Criterion is covered.
* Positive scenarios are present.
* Negative scenarios are present.
* Edge cases are present where appropriate.
* Historical defect areas have been considered.
* Duplicate scenarios are removed.

---

### Input

#### Mandatory Input

Work Item Identifier

The agent is triggered against a specific Work Item.

---

### Knowledge Retrieval Strategy

The Test Case Constructor Agent combines Knowledge Graph retrieval with LLM reasoning.

The graph provides business context, historical testing patterns, and historical defect information.

The LLM generates the final test suite.

---

#### Step 1 - Retrieve Work Item Context

Retrieve:

* Title
* Description
* Acceptance Criteria

This forms the primary testing objective.

---

#### Step 2 - Retrieve Documentation Context

Retrieve documentation sections associated with the business capability represented by the Work Item.

Documentation provides additional workflow and business context.

---

#### Step 3 - Retrieve Historical Testing Information

Identify historical Work Items associated with the same documentation areas.

Retrieve:

* Associated Test Suites
* Associated Test Cases

The objective is to identify recurring testing themes and patterns.

Historical test cases may be supplied directly to the LLM when retrieval volume remains within configured thresholds.

When retrieval volume exceeds configured thresholds, summarization may be performed before test generation.

---

#### Step 4 - Retrieve Historical Defects

Retrieve historical defects associated with the same business area.

The objective is to identify:

* Frequently missed scenarios
* Common failure patterns
* Historically fragile workflows

Historical defects may be supplied directly to the LLM when retrieval volume remains within configured thresholds.

When retrieval volume exceeds configured thresholds, summarization may be performed before test generation.

---

#### Step 5 - Generate Test Suite

Generate a comprehensive manual test suite using:

* Requirements
* Acceptance Criteria
* Documentation Context
* Historical Testing Patterns
* Historical Defect Patterns

This step requires LLM reasoning.

---

### Knowledge Graph Dependencies

The Test Case Constructor Agent requires access to:

* WorkItem
* Document
* DocumentSection
* TestSuite
* TestCase
* Bug
* TestPlanArtifact

Detailed graph design is documented separately.

---

### Retrieval Flow

```text
Current Work Item
        |
        v
Documentation Sections
        |
        +---- Historical Work Items
        |           |
        |           +---- Test Suites
        |                   |
        |                   +---- Test Cases
        |
        +---- Historical Defects
        |
        v
Test Generation
        |
        v
Test Plan Artifact
```

---

### Large Language Model Usage

LLM interaction is mandatory for this agent.

The LLM is responsible for:

* Pattern extraction
* Defect analysis
* Scenario generation
* Coverage analysis
* Test suite construction

When context size exceeds configured thresholds, summarization may be performed before final test generation.

#### Example
```
## Example LLM Prompt Template

### ROLE

You are a Senior Quality Engineer responsible for designing comprehensive manual test scenarios for enterprise software applications.

Your responsibility is to validate business requirements and acceptance criteria through well-structured test scenarios.

You should think like an experienced QA engineer who is unfamiliar with the implementation details but is responsible for ensuring that business requirements are correctly implemented.

You should focus on identifying:

* Positive scenarios
* Negative scenarios
* Edge cases
* Boundary conditions
* Workflow validations
* Historically problematic areas

---

### TASK

Generate a comprehensive manual test suite for the supplied Work Item.

The generated test suite should:

* Validate all Acceptance Criteria
* Cover expected business behavior
* Cover invalid and unexpected user actions
* Cover edge cases and boundary conditions
* Consider historical testing patterns
* Consider historical defect patterns

The goal is to maximize confidence that the Work Item has been implemented correctly.

---

### CONTEXT

#### Work Item

Title:
<WORK_ITEM_TITLE>

Description:
<WORK_ITEM_DESCRIPTION>

Acceptance Criteria:

<ACCEPTANCE_CRITERIA>

---

#### Documentation Context

The following documentation sections are related to the business capability represented by the Work Item.

<DOCUMENTATION_CONTEXT>

---

#### Historical Testing Information

The following historical testing information was identified from related Work Items in the same business area.

<HISTORICAL_TEST_CASES_OR_SUMMARIZED_PATTERNS>

---

#### Historical Defect Information

The following historical defects were identified within the same business area.

<HISTORICAL_DEFECTS_OR_SUMMARIZED_PATTERNS>

---

### RULES

#### Requirement Priority

Acceptance Criteria are the primary source of truth.

Every Acceptance Criterion must be validated by one or more generated test scenarios.

---

#### Documentation Usage

Documentation provides additional business context and workflow understanding.

Documentation must not override Acceptance Criteria.

---

#### Historical Testing Awareness

Historical testing information should be used to identify recurring testing patterns.

Do not copy historical test cases directly.

Instead, identify themes, testing strategies, and commonly validated behaviors.

---

#### Historical Defect Awareness

Historical defects should be used to identify commonly missed scenarios and historically fragile areas of functionality.

Generate additional test scenarios where appropriate to reduce the likelihood of defect recurrence.

When historical defects indicate previously missed test coverage, generate explicit test scenarios that validate the defect condition.

---

#### Implementation Independence

Do not make assumptions about source code, files, methods, APIs, database structures, or implementation details.

Generate tests from a business and user perspective.

---

#### Completeness

The generated test suite should include:

* Positive scenarios
* Negative scenarios
* Edge cases
* Boundary conditions
* Validation scenarios
* Workflow scenarios

where applicable.

---

### OUTPUT FORMAT

# Test Suite Overview

Provide a brief summary of:

* Business capability being tested
* Primary testing objectives
* High-risk areas

---

# Acceptance Criteria Coverage Matrix

For every Acceptance Criterion provide:

| Acceptance Criterion | Covered Test Cases |
| -------------------- | ------------------ |

---

# Test Scenarios

For each scenario provide:

* Test Case Name
* Preconditions
* Test Steps
* Expected Results

---

# Testing Risks

Identify any risks, assumptions, or areas requiring manual review.

---

### REVIEW

Before producing the final response verify the following:

1. Every Acceptance Criterion has at least one corresponding test case.
2. Positive scenarios have been generated.
3. Negative scenarios have been generated.
4. Edge cases have been generated where applicable.
5. Historical defect areas have been considered.
6. Duplicate scenarios have been removed.
7. Generated tests remain implementation-independent.
8. Acceptance Criteria Coverage Matrix is complete.
```

---

### Output

The agent generates a Manual Test Plan.

Representative sections include:

#### Test Suite Overview

Summary of testing objectives and coverage areas.

---

#### Positive Test Scenarios

Validation of expected business behavior.

---

#### Negative Test Scenarios

Validation of error handling and invalid inputs.

---

#### Edge Case Scenarios

Validation of boundary and uncommon conditions.

---

#### Historical Defect Coverage

Scenarios specifically designed to prevent recurrence of previously observed defects.

---

#### Acceptance Criteria Coverage Matrix

Mapping between Acceptance Criteria and generated test scenarios.

---

### Actions

#### Internal Actions

STORE_TEST_PLAN

Stores the generated test plan artifact within Omnibus ALMer.

CREATE_TEST_CASES

Stores the generated test suites and test cases within Omnibus ALMer.

---

#### External Actions

CREATE_TEST_CASES

Optionally creates generated test cases in Azure DevOps.

External actions are governed through Omnibus Sentinel before execution.

---

### Auditability

Each execution produces a complete execution record including:

* Work Item information
* Documentation context
* Historical test information
* Historical defect information
* LLM prompt
* LLM response
* Generated test plan
* Generated actions
* Execution timestamps

---
