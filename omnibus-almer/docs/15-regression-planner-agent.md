# Omnibus ALMer

## 15 - Regression Planner Agent

### Purpose

The Regression Planner Agent identifies existing test cases that should be executed to validate potential impact caused by a Work Item implementation.

Unlike the Test Case Constructor Agent, which generates new manual test scenarios, the Regression Planner Agent identifies existing test assets that should be executed as part of regression testing.

The agent combines Knowledge Graph-based impact analysis with testing asset discovery to generate a prioritized regression testing plan.

---

### Agent Category

Quality Engineering Agent

---

### Primary Objective

Identify regression testing scope for a Work Item by determining:

* Directly impacted methods
* Indirectly impacted methods
* Impacted business areas
* Related historical Work Items
* Related test suites
* Related test cases

The resulting regression plan provides a recommended set of existing test cases that should be executed.

---

### Agent Definition Model

#### Role

Regression Planning Agent

Acts as an experienced Quality Engineering Lead responsible for determining regression testing scope.

---

#### Task

Perform impact analysis on a Work Item implementation and identify existing test cases that should be executed to validate affected functionality.

---

#### Context

The agent retrieves:

* Work Item Details
* Related Pull Requests
* Related Commits
* Changed Files
* Changed Methods
* Method Call Relationships
* Database Table Relationships
* Historical Work Items
* Historical Test Suites
* Historical Test Cases

---

#### Rules

##### Impact Analysis Priority

Impact analysis should prioritize direct method-call relationships over database-table relationships.

Method call relationships are considered stronger indicators of functional impact.

---

##### Database Impact Analysis

Methods interacting with the same database tables should be considered potential secondary impact areas.

Database relationships should expand impact scope but should not override direct method relationships.

---

##### Existing Test Assets Only

The agent must not generate new test cases.

The purpose of the agent is to identify existing regression assets.

---

##### Explainability

Every selected test case must be traceable to:

* Changed Methods
* Impacted Methods
* Historical Work Items
* Test Suites

---

##### Deduplication

Duplicate test cases should be removed from the final regression plan.

---

#### Output Format

Structured Regression Testing Plan.

---

#### Review

Before producing a final plan the agent must verify:

* All changed methods have been analyzed.
* Impacted methods are traceable.
* Duplicate test cases have been removed.
* Test case priorities are justified.
* Recommendations are evidence-based.

---

### Input

#### Mandatory Input

Work Item Identifier

The agent is triggered against a specific Work Item.

---

### Knowledge Retrieval Strategy

The Regression Planner Agent relies primarily on deterministic Knowledge Graph traversal.

The graph performs impact analysis and test case discovery.

The LLM generates prioritization and testing recommendations.

---

#### Step 1 - Retrieve Work Item Context

Retrieve:

* Work Item
* Associated Pull Requests
* Associated Commits

---

#### Step 2 - Identify Changed Methods

Retrieve:

* Changed Files
* Changed Methods

These methods form the starting point for impact analysis.

---

#### Step 3 - Perform Direct Impact Analysis

Identify methods that:

* Call changed methods
* Are called by changed methods

These methods are considered directly impacted.

---

#### Step 4 - Perform Database Impact Analysis

Identify database tables used by changed methods.

Retrieve additional methods that interact with the same tables.

These methods are considered indirectly impacted.

---

#### Step 5 - Build Impacted Method Set

Combine:

* Changed Methods
* Directly Impacted Methods
* Indirectly Impacted Methods

Remove duplicates.

---

#### Step 6 - Identify Impacted Work Items

Retrieve historical Work Items associated with impacted methods.

The objective is to identify previously delivered functionality that may be affected.

---

#### Step 7 - Retrieve Regression Assets

From impacted Work Items retrieve:

* Test Suites
* Test Cases

Also retrieve test assets associated with the current Work Item.

Remove duplicate test cases.

---

#### Step 8 - Generate Regression Plan

Generate:

* Testing priorities
* Impact explanations
* Regression recommendations

---

### Knowledge Graph Dependencies

The Regression Planner Agent requires access to:

* WorkItem
* PullRequest
* Commit
* File
* Method
* DatabaseTable
* TestSuite
* TestCase
* RegressionPlanArtifact

Detailed graph design is documented separately.

---

### Retrieval Flow

```text
Current Work Item
        |
        v
Pull Requests
        |
        v
Commits
        |
        v
Changed Methods
        |
        +---- Direct Method Impact
        |
        +---- Shared Database Impact
        |
        v
Impacted Methods
        |
        v
Historical Work Items
        |
        v
Test Suites
        |
        v
Test Cases
        |
        v
Regression Plan
```

---

### Large Language Model Usage

LLM interaction is optional but recommended.

The LLM is responsible for:

* Test prioritization
* Impact explanation
* Risk assessment
* Regression planning recommendations

Impact analysis and test discovery remain graph-driven.

#### Example
```
## Example LLM Prompt Template

### ROLE

You are a Senior Quality Engineering Lead responsible for preparing regression testing plans for enterprise software applications.

Your responsibility is to analyze impact analysis results and produce a prioritized regression testing plan.

---

### TASK

Generate a regression testing plan for the supplied Work Item.

The plan should:

* Explain impacted areas
* Explain why test cases were selected
* Prioritize testing effort
* Identify high-risk areas
* Recommend regression testing scope

The plan must be based solely on supplied impact analysis results.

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

#### Changed Methods

<CHANGED_METHODS>

---

#### Direct Impact Analysis

Methods identified through method-call relationships.

<DIRECT_IMPACTED_METHODS>

---

#### Database Impact Analysis

Methods identified through shared database table relationships.

<DATABASE_IMPACTED_METHODS>

---

#### Impacted Work Items

<IMPACTED_WORK_ITEMS>

---

#### Candidate Regression Test Cases

<CANDIDATE_TEST_CASES>

---

### RULES

#### Evidence Requirement

Use only supplied impact analysis information.

Do not invent additional impact areas.

---

#### Prioritization

Prioritize testing effort according to:

1. Directly changed functionality
2. Method-call impact
3. Shared database impact

---

#### Existing Test Assets Only

Do not generate new test cases.

Only analyze and organize supplied regression candidates.

---

#### Explainability

Every testing recommendation must reference:

* Impacted methods
* Impacted Work Items
* Selected test cases

---

#### Traceability

All recommendations must be traceable to supplied graph evidence.

---

### OUTPUT FORMAT

# Regression Testing Summary

Provide:

* Overall Risk Level
* Testing Scope
* Key Impact Areas

---

# Impact Analysis Summary

Provide:

* Changed Methods
* Directly Impacted Methods
* Database Impact Areas

---

# High Priority Regression Tests

List selected test cases and justification.

---

# Medium Priority Regression Tests

List selected test cases and justification.

---

# Low Priority Regression Tests

List selected test cases and justification.

---

# Regression Coverage Rationale

Explain why the selected tests provide sufficient regression coverage.

---

# Testing Risks

Identify areas requiring additional attention or manual review.

---

### REVIEW

Before producing the final response verify:

1. All recommendations are supported by impact analysis.
2. No new test cases have been created.
3. Priorities align with impact severity.
4. Test recommendations are traceable to graph evidence.
5. Coverage rationale is complete.
```

---

### Output

The agent generates a Regression Testing Plan.

Representative sections include:

#### Regression Summary

Overall testing scope and risk.

---

#### Impact Analysis Summary

Impacted methods and impacted business areas.

---

#### High Priority Regression Tests

Critical tests recommended for execution.

---

#### Medium Priority Regression Tests

Recommended regression tests.

---

#### Low Priority Regression Tests

Optional regression coverage.

---

#### Regression Coverage Rationale

Explanation of why test cases were selected.

---

### Actions

#### Internal Actions

STORE_REGRESSION_PLAN

Stores the generated regression plan.

---

#### External Actions

CREATE_TEST_PLAN

Optionally publishes regression plans into Azure DevOps.

External actions are governed through Omnibus Sentinel before execution.

---

### Auditability

Each execution produces a complete execution record including:

* Impact analysis results
* Retrieved graph context
* Selected test suites
* Selected test cases
* LLM prompt
* LLM response
* Generated regression plan
* Generated actions
* Execution timestamps

---