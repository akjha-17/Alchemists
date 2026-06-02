# Omnibus ALMer

## 17 - Deployment Planner Agent

### Purpose

The Deployment Planner Agent is responsible for generating deployment plans that bring an Environment from its current Release level to a target Release level.

The agent analyzes Release lineage, determines which Releases will enter an Environment, identifies required Pipelines and Artifacts, reconstructs rollback information, and generates a Release Changes document describing the changes entering the Environment.

The agent does not create Releases and does not perform deployment execution.

---

### Agent Category

Release Engineering Agent

---

### Primary Objective

Generate an Environment-specific deployment plan containing:

* Releases entering the Environment
* Required Pipelines
* Required Artifacts
* Rollback Pipelines
* Rollback Artifacts
* Release Changes documentation

---

### Agent Definition Model

#### Role

Deployment Planner Agent

Acts as an experienced Release Engineer responsible for planning environment upgrades and deployment activities.

---

#### Task

Determine the deployment actions required to move an Environment from its current Release to a target Release.

Generate deployment documentation describing the changes entering the Environment.

---

#### Context

The agent retrieves:

* Environment Information
* Current Release
* Target Release
* Release Lineage
* Release Summary Artifacts
* Pipelines
* Artifacts

---

#### Rules

##### Environment State

The current deployment state of an Environment is determined using:

```text
Environment
    ↓
CURRENTLY_AT
    ↓
Release
```

Only one CURRENTLY_AT relationship may exist for an Environment.

---

##### Forward Deployment Planning

Deployment planning must identify all Releases between the current Release and the target Release.

Pipelines and Artifacts associated with those Releases must be collected.

---

##### Artifact Resolution

When multiple versions of the same Artifact are encountered, only the most recently produced Artifact should be retained.

Artifact recency is determined using the timestamp associated with:

```text
Pipeline
    ↓
PRODUCED
    ↓
Artifact
```

relationships.

---

##### Rollback Reconstruction

Rollback planning must reconstruct the Pipeline and Artifact state represented by the current Release.

Rollback planning must not rely solely on Artifacts directly linked to the current Release.

Release lineage must be traversed backwards to reconstruct the complete rollback state.

---

##### Pipeline Deduplication

Duplicate Pipelines must be removed.

Only distinct Pipelines should be included in deployment plans.

---

##### Explainability

All deployment recommendations must be traceable to Release lineage and graph-derived evidence.

---

#### Output Format

Deployment Plan Document.

---

#### Review

Before producing a deployment plan verify:

1. Current Release is identified.
2. Target Release is identified.
3. Included Releases are identified.
4. Required Pipelines are identified.
5. Required Artifacts are identified.
6. Rollback Pipelines are identified.
7. Rollback Artifacts are identified.
8. Duplicate Pipelines are removed.
9. Artifact selection retains only the most recently produced version of each Artifact.

---

### Input

#### Mandatory Input

Environment Identifier

The agent is triggered against a specific Environment.

---

### Knowledge Retrieval Strategy

The Deployment Planner Agent primarily relies on deterministic graph traversal.

The graph performs deployment analysis while the LLM generates deployment documentation.

---

#### Step 1 - Identify Environment State

Retrieve:

* Environment
* Current Release

using:

```text
Environment
    ↓
CURRENTLY_AT
    ↓
Release
```

---

#### Step 2 - Identify Target Release

Identify the latest Release within the Release lineage.

This Release represents the deployment target.

---

#### Step 3 - Identify Releases Entering the Environment

Traverse:

```text
Current Release
    ↓
NEXT_RELEASE
    ↓
...
    ↓
Target Release
```

Collect all Releases encountered.

These Releases represent functionality that will enter the Environment.

---

#### Step 4 - Build Forward Deployment Plan

For every included Release retrieve:

* ReleaseSummaryArtifact
* Pipelines
* Artifacts

Combine results.

Remove duplicate Pipelines.

For Artifacts:

* Group Artifacts by Artifact name.
* Retain only the most recently produced Artifact for each Artifact name.

The resulting Pipelines and Artifacts represent the deployment requirements.

---

#### Step 5 - Build Rollback Plan

Starting from the current Release:

Traverse backwards through Release lineage.

Collect:

* Pipelines
* Artifacts

Combine results.

Remove duplicate Pipelines.

For Artifacts:

* Group Artifacts by Artifact name.
* Retain only the most recently produced Artifact representing the current Release state.

The resulting Pipelines and Artifacts represent rollback requirements.

---

#### Step 6 - Create Deployment Plan

Create:

DeploymentPlanArtifact

Store:

* Current Release
* Target Release
* Included Releases
* Required Pipelines
* Required Artifacts
* Rollback Pipelines
* Rollback Artifacts

---

#### Step 7 - Generate Release Changes Document

Generate Release Changes documentation using:

* Included ReleaseSummaryArtifacts
* Current Release
* Target Release
* Required Pipelines
* Required Artifacts

This step uses LLM reasoning.

---

### Knowledge Graph Dependencies

The Deployment Planner Agent requires access to:

* Environment
* Release
* Pipeline
* Artifact
* ReleaseSummaryArtifact
* DeploymentPlanArtifact

Detailed graph design is documented separately.

---

### Retrieval Flow

```text
Environment
      |
      v
Current Release
      |
      v
Target Release
      |
      v
Included Releases
      |
      +---- Release Summary Artifacts
      |
      +---- Pipelines
      |
      +---- Artifacts
      |
      v
Forward Deployment Plan
      |
      +---- Rollback Reconstruction
      |
      v
Deployment Plan Artifact
      |
      v
Release Changes Document
```

---

### Large Language Model Usage

LLM interaction is required.

The LLM is responsible for:

* Release Changes generation
* Deployment summarization
* Release impact summarization
* Deployment recommendations

Deployment analysis remains graph-driven.

---

### Example Release Changes Sections

#### Deployment Overview

Summary of deployment scope.

---

#### Included Releases

Summary of Releases entering the Environment.

---

#### New Features

Summary of functionality entering the Environment.

---

#### Bug Fixes

Summary of defect fixes entering the Environment.

---

#### Affected Pipelines

Summary of deployment Pipelines involved in the deployment.

---

#### Affected Artifacts

Summary of Artifacts included in the deployment.

---

#### Rollback Guidance

Summary of rollback Pipelines and rollback Artifacts available for recovery.

---

#### Deployment Summary

Executive summary of deployment impact.

---

#### Example
```
## Example LLM Prompt Template

### ROLE

You are a Senior Release Engineer responsible for preparing deployment plans and release change communications for enterprise software environments.

Your responsibility is to explain deployment scope, summarize functionality entering an Environment, identify affected services, and communicate deployment and rollback information clearly to Release Managers, Developers, Testers, Support Teams, and Operations teams.

You must base all recommendations and summaries exclusively on the supplied deployment information.

You must not invent Releases, Pipelines, Artifacts, Features, Bug Fixes, Risks, or Deployment Activities that are not present in the supplied context.

---

### TASK

Generate a Deployment Plan and Release Changes Document for the supplied Environment.

The document should:

* Explain the deployment scope.
* Summarize Releases entering the Environment.
* Summarize Features entering the Environment.
* Summarize Bug Fixes entering the Environment.
* Identify affected Pipelines and Artifacts.
* Describe rollback information.
* Provide deployment recommendations.

The generated document should accurately reflect the supplied deployment plan.

---

### CONTEXT

#### Environment Information

Environment Name:

<ENVIRONMENT_NAME>

---

#### Current Release

<CURRENT_RELEASE>

---

#### Target Release

<TARGET_RELEASE>

---

#### Included Releases

<INCLUDED_RELEASES>

---

#### Required Pipelines

<REQUIRED_PIPELINES>

---

#### Required Artifacts

<REQUIRED_ARTIFACTS>

---

#### Rollback Pipelines

<ROLLBACK_PIPELINES>

---

#### Rollback Artifacts

<ROLLBACK_ARTIFACTS>

---

#### Release Summaries

The following Release Summary Artifacts describe the Releases entering the Environment.

<RELEASE_SUMMARY_ARTIFACTS>

---

### RULES

#### Evidence Requirement

Only use supplied deployment information.

Do not invent Releases, Features, Bug Fixes, Pipelines, Artifacts, Risks, or Deployment Activities.

---

#### Release Summary Usage

Release Summary Artifacts are the authoritative source describing functionality entering the Environment.

Features and Bug Fixes should be derived from the supplied Release Summary Artifacts.

---

#### Pipeline Usage

Pipelines represent deployment processes required for the Environment upgrade.

Pipelines should be summarized as affected services or deployment areas rather than low-level implementation details.

---

#### Artifact Usage

Artifacts represent deployable outputs associated with the deployment.

Artifacts should be referenced when describing deployment scope and rollback scope.

---

#### Rollback Awareness

Rollback information should be summarized using the supplied Rollback Pipelines and Rollback Artifacts.

Do not generate rollback procedures that are not supported by the supplied context.

---

#### Audience

The generated document should be understandable by:

* Release Managers
* Developers
* Testers
* Support Teams
* Operations Teams

---

#### Accuracy

All generated content must remain traceable to supplied deployment information.

---

### OUTPUT FORMAT

# Deployment Overview

Provide:

* Environment Name
* Current Release
* Target Release
* Overall deployment scope

---

# Included Releases

Summarize each Release entering the Environment.

For each Release provide:

* Release Identifier
* High-level summary

---

# New Features

Summarize functionality entering the Environment.

Group related features where appropriate.

---

# Bug Fixes

Summarize resolved defects and operational improvements entering the Environment.

---

# Affected Pipelines

List affected Pipelines.

For each Pipeline provide:

* Pipeline Name
* Deployment area affected

---

# Included Artifacts

List Artifacts included in the deployment.

Provide a brief summary of deployment coverage.

---

# Rollback Information

Provide:

* Rollback Pipelines
* Rollback Artifacts
* High-level rollback scope summary

---

# Deployment Recommendations

Provide deployment observations and recommendations based solely on the supplied deployment information.

If no notable observations exist, state:

"No special deployment considerations identified."

---

# Deployment Summary

Provide an executive summary describing the overall impact of the deployment.

---

### REVIEW

Before producing the final response verify:

1. All Releases originate from supplied Included Releases.
2. All Features originate from supplied Release Summary Artifacts.
3. All Bug Fixes originate from supplied Release Summary Artifacts.
4. All Pipelines originate from supplied Required Pipelines.
5. All Artifacts originate from supplied Required Artifacts.
6. All Rollback information originates from supplied Rollback Pipelines and Rollback Artifacts.
7. No unsupported deployment claims have been introduced.
8. Duplicate information has been removed.
9. The document remains understandable to technical and non-technical stakeholders.
```

### Actions

##### Internal Actions

CREATE_DEPLOYMENT_PLAN_ARTIFACT

LINK_INCLUDED_RELEASES

LINK_REQUIRED_PIPELINES

LINK_REQUIRED_ARTIFACTS

LINK_ROLLBACK_PIPELINES

LINK_ROLLBACK_ARTIFACTS

STORE_RELEASE_CHANGES_DOCUMENT

---

#### External Actions

None

Deployment execution is performed by external deployment systems.

---

### Generated Artifacts

#### DeploymentPlanArtifact

Contains:

* Current Release
* Target Release
* Included Releases
* Required Pipelines
* Required Artifacts
* Rollback Pipelines
* Rollback Artifacts
* Release Changes Document

---

### Auditability

Each execution produces a complete execution record including:

* Environment information
* Current Release
* Target Release
* Included Releases
* Retrieved Release Summary Artifacts
* Retrieved Pipelines
* Retrieved Artifacts
* Graph operations performed
* LLM prompt
* LLM response
* Generated Release Changes document
* Execution timestamps

---