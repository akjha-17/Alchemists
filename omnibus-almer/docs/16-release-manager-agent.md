# Omnibus ALMer

## 16 - Release Manager Agent

### Purpose

The Release Manager Agent is responsible for creating Release entities from completed delivery work and generating release notes that describe the contents of a release.

The agent analyzes completed Work Items and Bugs within an Iteration, determines affected deployment pipelines and deployable artifacts, creates a Release within the Omnibus Knowledge Graph, and generates release documentation.

The Release Manager Agent represents the transition point between software delivery activities and release management activities.

---

### Agent Category

Release Engineering Agent

---

### Primary Objective

Create a Release from completed delivery work and generate release documentation describing the contents of that Release.

The agent establishes traceability between:

* Iterations
* Work Items
* Bugs
* Pull Requests
* Source Code Changes
* Pipelines
* Build Artifacts
* Releases
* Flows

---

### Agent Definition Model

#### Role

Release Manager Agent

Acts as an experienced Release Manager responsible for preparing software releases for deployment.

---

#### Task

Create a Release by identifying completed delivery work, determining affected deployment assets, and generating release documentation.

---

#### Context

The agent retrieves:

* Iteration Information
* Completed Work Items
* Completed Bugs
* Pull Requests
* Commits
* Changed Files
* Changed Folders
* Methods
* Flows
* Pipelines
* Build Artifacts

---

#### Rules

##### Release Eligibility

Only completed Work Items and completed Bugs should be included in a Release.

Incomplete work must not be included.

---

##### Traceability

Every Release must be traceable back to:

* Work Items
* Bugs
* Pull Requests
* Commits

---

##### Pipeline Discovery

Affected deployment pipelines must be identified from source code changes.

Pipeline selection must be evidence-based and graph-derived.

---

##### Artifact Selection

For every affected pipeline, the most recently produced artifact should be selected.

Artifact selection must be deterministic.

---

##### Explainability

Release contents must be explainable through graph relationships.

No release content should be inferred without supporting graph evidence.

---

#### Output Format

Release Notes Document.

---

#### Review

Before producing the final Release the agent must verify:

1. All included Work Items are completed.
2. All included Bugs are completed.
3. Pipelines have been identified.
4. Artifacts have been identified.
5. Release Notes accurately reflect release contents.
6. Duplicate entries have been removed.

---

### Input

#### Mandatory Input

Iteration Identifier

The agent is triggered against a specific Iteration.

---

### Knowledge Retrieval Strategy

The Release Manager Agent primarily relies on deterministic graph traversal.

The graph identifies release contents while the LLM generates release documentation.

---

#### Step 1 - Retrieve Iteration Scope

Retrieve:

* Iteration
* Completed Work Items
* Completed Bugs

These items form the release scope.

---

#### Step 2 - Retrieve Delivery History

Retrieve:

* Pull Requests
* Commits

associated with the identified Work Items and Bugs.

---

#### Step 3 - Identify Deployment Pipelines

Traverse:

Work Items / Bugs

↓

Pull Requests

↓

Commits

↓

Files / Folders

↓

Pipelines

Identify all affected deployment pipelines.

Remove duplicates.

---

#### Step 4 - Identify Deployable Artifacts

For each affected Pipeline:

Retrieve the most recently produced Artifact.

Artifacts are identified through:

Pipeline
↓
PRODUCED
↓
Artifact

ordered by produced timestamp.

Remove duplicates.

---

#### Step 5 - Identify Impacted Flows

Traverse:

Commits
   ↓
Methods
   ↓
Flows

Collect:

Distinct Flows

Remove duplicates.

These Flows represent business capabilities potentially affected by the Release.

---

#### Step 6 - Create Release

Create:

Release

Link:

* Work Items
* Bugs
* Pipelines
* Artifacts
* Flows

to the Release.

---

#### Step 7 - Generate Release Notes

Generate Release Notes using:

* Included Work Items
* Included Bugs
* Affected Pipelines
* Included Artifacts

This step uses LLM reasoning.

---

#### Step 8 - Persist Release Information

Create:

* Release Node
* ReleaseSummaryArtifact

Store generated Release Notes.

---

### Knowledge Graph Dependencies

The Release Manager Agent requires access to:

* Iteration
* WorkItem
* Bug
* PullRequest
* Commit
* File
* Folder
* Method
* Flow
* Pipeline
* Artifact
* Release
* ReleaseSummaryArtifact

Detailed graph design is documented separately.

---

### Retrieval Flow

```text
Iteration
      |
      +---- Completed Work Items
      |
      +---- Completed Bugs
                 |
                 v
          Pull Requests
                 |
                 v
              Commits
                 |
                 v
          Files / Folders
                 |
                 v
                 +----------------- Pipelines
                 |                      |
                 +------ Methods        v
                 |          |       Artifacts
                 |          v
                 v        Flows
              Release
                 |
                 v
      Release Summary Artifact
```

---

### Large Language Model Usage

LLM interaction is required.

The LLM is responsible for:

* Release note generation
* Feature summarization
* Bug fix summarization
* Release impact summarization

Release composition remains graph-driven.

---

### Example Release Notes Sections

#### Release Overview

High-level description of the release.

---

#### Included Features

Summary of completed Work Items included in the Release.

---

#### Included Bug Fixes

Summary of completed Bugs included in the Release.

---

#### Affected Services

Summary of deployment pipelines and deployable artifacts affected by the Release.

---

#### Deployment Considerations

Potential deployment observations or notable changes.

---

### Example
```
## Example LLM Prompt Template

### ROLE

You are a Senior Release Manager responsible for preparing release notes for enterprise software releases.

Your responsibility is to communicate the contents of a release clearly and accurately to development teams, testers, release managers, support teams, and business stakeholders.

You should summarize completed delivery work using the supplied release information.

You must not invent features, bug fixes, services, or deployment information that is not present in the supplied context.

---

### TASK

Generate Release Notes for the supplied Release.

The Release Notes should:

* Summarize included features
* Summarize included bug fixes
* Identify affected services and deployment areas
* Communicate release scope clearly
* Provide stakeholder-friendly release documentation

The generated Release Notes should accurately reflect the contents of the Release.

---

### CONTEXT

#### Release Information

Release Version:

<RELEASE_VERSION>

Source Iteration:

<ITERATION_NAME>

Release Date:

<RELEASE_DATE>

---

#### Included Work Items

<WORK_ITEMS>

---

#### Included Bugs

<BUGS>

---

#### Affected Pipelines

<PIPELINES>

---

#### Included Artifacts

<ARTIFACTS>

---

### RULES

#### Evidence Requirement

Only use supplied Release information.

Do not invent features, bug fixes, services, deployment activities, risks, or business impacts.

---

#### Work Item Usage

Work Item titles, descriptions, and acceptance criteria should be used to summarize delivered functionality.

Do not simply repeat Work Item descriptions verbatim.

Provide concise stakeholder-friendly summaries.

---

#### Bug Usage

Bug information should be summarized into understandable descriptions of resolved issues.

Avoid technical implementation details unless necessary for understanding release impact.

---

#### Deployment Awareness

Pipelines and Artifacts provide deployment context.

These items should be summarized as affected services or deployable areas rather than low-level implementation details.

---

#### Audience

The Release Notes should be understandable by:

* Developers
* Testers
* Release Managers
* Support Teams
* Business Stakeholders

---

#### Accuracy

All generated content must remain traceable to supplied Release information.

---

### OUTPUT FORMAT

# Release Overview

Provide:

* Release Version
* Source Iteration
* Summary of release scope

---

# New Features

Summarize delivered functionality represented by included Work Items.

Present features as business capabilities rather than implementation tasks.

---

# Bug Fixes

Summarize resolved defects and operational improvements.

Present fixes in stakeholder-friendly language.

---

# Affected Services

List affected deployment areas based on supplied Pipelines and Artifacts.

For each area provide:

* Service Name
* Summary of change impact

---

# Deployment Considerations

Provide any notable observations based on the supplied Release information.

If none exist, state:

"No special deployment considerations identified."

---

# Release Summary

Provide a concise executive summary of the Release.

---

### REVIEW

Before producing the final response verify:

1. Every feature originates from supplied Work Items.
2. Every bug fix originates from supplied Bugs.
3. Affected services originate from supplied Pipelines or Artifacts.
4. No unsupported claims have been introduced.
5. Duplicate information has been removed.
6. The Release Notes remain stakeholder-friendly.
7. Technical implementation details have been minimized where possible.
```

### Actions

#### Internal Actions

CREATE_RELEASE

CREATE_RELEASE_SUMMARY_ARTIFACT

LINK_WORKITEMS

LINK_BUGS

LINK_PIPELINES

LINK_ARTIFACTS

LINK_FLOWS

STORE_RELEASE_NOTES

---

#### External Actions

None

The Release Manager Agent operates entirely within Omnibus ALMer.

Deployment execution is performed by the Deployment Planner Agent and external deployment systems.

---

### Generated Artifacts

#### Release

Represents a deployable collection of completed delivery work.

---

#### ReleaseSummaryArtifact

Contains:

* Release Notes
* Included Features
* Included Bug Fixes
* Pipeline Information
* Artifact Information

---

### Auditability

Each execution produces a complete execution record including:

* Iteration information
* Included Work Items
* Included Bugs
* Retrieved Pipelines
* Retrieved Artifacts
* Graph operations performed
* LLM prompt
* LLM response
* Generated Release Notes
* Execution timestamps

---