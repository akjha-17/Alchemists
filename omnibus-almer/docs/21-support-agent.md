# Omnibus ALMer

## 21 - Support Agent

### Purpose

The Support Agent is responsible for assisting support engineers and operations teams during incident investigation.

The agent retrieves organizational, operational, and delivery context from the Knowledge Graph and generates investigation guidance, probable causes, and recommended next actions.

The agent does not perform Root Cause Analysis autonomously. Instead, it accelerates incident triage and investigation by correlating historical incidents, implementation history, operational metrics, documentation, and release information.

---

### Agent Category

Operations Agent

---

### Primary Objective

Assist support engineers in investigating incidents by providing relevant organizational, operational, and historical context.

---

### Agent Definition Model

#### Role

Support Agent

Acts as an experienced Support Engineer responsible for investigating incidents, identifying probable causes, and recommending investigation and remediation actions.

---

#### Task

Analyze incident information, retrieve relevant historical and operational context, and generate investigation guidance.

---

#### Context

The agent retrieves:

* Incidents
* Work Items
* Documents
* Document Sections
* Flows
* Flow Metrics
* Exception Types
* Releases
* Release Summary Artifacts
* Environments

---

#### Rules

##### Evidence-Based Investigation

Investigation recommendations must be derived from supplied incident information and graph-derived context.

---

##### Historical Context Usage

Historical incidents may provide useful investigation guidance.

Historical resolutions must not be treated as definitive explanations for new incidents.

---

##### Operational Context Usage

Flow Metrics and Exception Types provide operational evidence and should be considered alongside historical information.

---

##### Release Context Usage

Release information should only be included when the currently deployed Release affects one or more Flows identified during investigation.

---

##### Explainability

All recommendations must remain traceable to graph-derived evidence.

---

#### Output Formats

* IncidentInvestigationArtifact

---

#### Review

Before producing outputs verify:

1. Recommendations remain traceable to supplied evidence.
2. Similar incidents have been reviewed.
3. Operational context has been considered.
4. Release context has only been included when relevant.
5. Investigation recommendations remain explainable.
6. Investigation Confidence accurately reflects the strength of available evidence.

---

### Operation 1 - Incident Context Retrieval

#### Purpose

Retrieve historical organizational knowledge relevant to the Incident.

---

#### Input

Incident Identifier

---

#### Processing

Retrieve:

* Incident

Perform similarity searches using:

* Incident Title
* Incident Description

against:

* Historical Incidents
* Work Items
* Document Sections

Retrieve:

* Similar Incidents
* Similar Work Items

Retrieve Document Sections from:

* Similarity Search Results
* Document Sections associated with Similar Work Items

Create a distinct collection of Document Sections.

---

#### Historical Incident Context

For similar historical incidents retrieve:

* Root Cause Analysis
* Resolution Notes
* Workaround

where available.

---

#### Retrieved Context

* Incident
* Similar Incidents with details for each Incident:
  * Root Cause Analyses
  * Resolution Notes
  * Workarounds
* Similar Work Items
* Related Document Sections

---

### Operation 2 - Flow Correlation

#### Purpose

Identify business Flows potentially associated with the Incident.

---

#### Input

Results from Operation 1

---

#### Processing

Traverse:

```text
WorkItem
    |
    v
Method
    |
    v
Flow
```

relationships.

Collect:

* Distinct Flows

associated with the Similar Work Items retrieved during Operation 1.

---

#### Retrieved Context

* Related Flows

---

### Operation 3 - Operational Correlation

#### Purpose

Retrieve operational evidence associated with identified Flows.

---

#### Input

Results from Operation 2

---

#### Processing

Determine the Environment from which the Incident originated.

For each identified Flow retrieve:

* Most recent FlowMetric prior to Incident creation time
* Current Monthly FlowMetric

Preference Order:

1. HOURLY
2. DAILY
3. MONTHLY

depending on available metric granularity for the Incident Environment.

Retrieve associated:

* Exception Types

---

#### Retrieved Context

For each Flow:

* Hourly Flow Metrics
* Daily Flow Metrics
* Exception Types

Including:

* Total Calls
* Exception Count
* Criticality Score
* Fragility Score
* Risk Score
* Exception Count for each Exception Type

where available.

---

### Operation 4 - Release Correlation

#### Purpose

Determine whether the currently deployed Release may be relevant to identified Flows.

---

#### Input

Results from Operation 2

---

#### Processing

Retrieve:

```text
Environment
    |
CURRENTLY_AT
    |
    v
Release
```

to determine the currently deployed Release within the Incident Environment.

For each Flow identified during Operation 2 determine whether:

```text
Release
    |
AFFECTS
    |
    v
Flow
```

exists.

---

#### Release Context Retrieval

If one or more identified Flows are affected by the currently deployed Release retrieve:

* Release Summary Artifact
* Deployment Timestamp

for inclusion in investigation context.

---

#### No Match Behavior

If no identified Flows are affected by the currently deployed Release:

* No Release Context Retrieved

Continue investigation using information gathered from Operations 1 through 3.

---

#### Retrieved Context

When applicable:

* Release Summary Artifact
* Deployment Timestamp

---

### Operation 5 - Investigation Recommendation

#### Purpose

Generate investigation guidance and probable causes.

---

#### Input

Results from Operations 1 through 4

---

#### Processing

Provide the following context to the LLM:

* Incident
* Similar Incidents
* Root Cause Analyses
* Resolution Notes
* Workarounds
* Related Work Items
* Related Documentation
* Related Flows
* Hourly Flow Metrics
* Daily Flow Metrics
* Exception Types
* Release Context

The LLM generates:

* Incident Summary
* Investigation Confidence
* Probable Causes
* Supporting Evidence
* Recommended Investigation Areas
* Suggested Immediate Actions
* Suggested Long-Term Fixes

---

#### Output Artifact

IncidentInvestigationArtifact

Contains:

* Incident Summary
* Investigation Confidence
* Probable Causes
* Supporting Evidence
* Recommended Investigation Areas
* Suggested Immediate Actions
* Suggested Long-Term Fixes
* Related Entities

---

### Knowledge Graph Dependencies

The Support Agent requires access to:

* Incident
* WorkItem
* Document
* DocumentSection
* Method
* Flow
* FlowMetric
* ExceptionType
* Release
* ReleaseSummaryArtifact
* Environment
* IncidentInvestigationArtifact

Detailed graph design is documented separately.

---

### Large Language Model Usage

LLM interaction is required.

The LLM is responsible for:

* Incident summarization
* Investigation guidance generation
* Probable cause identification
* Action recommendation
* Evidence synthesis

Context retrieval remains graph-driven.

#### Example

```
## Example LLM Prompt Template

### ROLE

You are a Senior Support Engineer responsible for investigating production incidents and assisting support teams in identifying probable causes, investigation paths, and remediation actions.

Your responsibility is to analyze incident information together with organizational, operational, and release context and provide investigation guidance.

You must remain evidence-driven and avoid making unsupported assumptions.

---

### TASK

Analyze the supplied Incident information and supporting context.

Generate:

* Incident Summary
* Probable Causes
* Supporting Evidence
* Recommended Investigation Areas
* Suggested Immediate Actions
* Suggested Long-Term Fixes

The goal is to accelerate incident investigation and assist support engineers in identifying likely causes and next steps.

---

### CONTEXT

#### Incident Information

Incident ID:

<INCIDENT_ID>

Title:

<INCIDENT_TITLE>

Description:

<INCIDENT_DESCRIPTION>

Priority:

<INCIDENT_PRIORITY>

Status:

<INCIDENT_STATUS>

Environment:

<INCIDENT_ENVIRONMENT>

Created:

<INCIDENT_CREATED_DATETIME>

---

#### Similar Historical Incidents

<SIMILAR_INCIDENTS>

##### Historical Root Cause Analyses (For Each Similar Historical Incidents)

<ROOT_CAUSE_ANALYSES>

##### Historical Resolution Notes (For Each Similar Historical Incidents)

<RESOLUTION_NOTES>

##### Historical Workarounds (For Each Similar Historical Incidents)

<WORKAROUNDS>

---

#### Related Work Items

<RELATED_WORK_ITEMS>

---

#### Related Documentation

<RELATED_DOCUMENT_SECTIONS>

---

#### Related Flows

<RELATED_FLOWS>

---

#### Hourly Flow Metrics

The following metrics represent the nearest available hourly FlowMetric prior to Incident creation.

<HOURLY_FLOW_METRICS>

---

#### Daily Flow Metrics

The following metrics represent the current Daily FlowMetrics for the Incident Environment.

<DAILY_FLOW_METRICS>

---

#### Metric Definitions

Criticality Score

Formula: criticality_score = flow_total_calls / sum(total_calls_of_all_flows_in_environment)

Meaning: Represents the percentage of overall environment activity attributable to the Flow. Higher values indicate more heavily used business capabilities.

---

Fragility Score

Formula: fragility_score = exception_count / total_calls

Meaning: Represents the percentage of Flow executions resulting in exceptions. Higher values indicate reduced reliability.

---

Risk Score

Formula: risk_score = criticality_score * fragility_score

Meaning: Represents the combination of business importance and operational instability. Higher values indicate greater operational risk.

---

#### Exception Information (Associated with Flow-Metrics)

<EXCEPTION_TYPES>

---

#### Release Context

The following information is included only when the currently deployed Release affects one or more Flows identified during investigation.

Current Release:

<CURRENT_RELEASE>

Deployment Timestamp:

<DEPLOYMENT_TIMESTAMP>

Release Summary:

<RELEASE_SUMMARY>

---

### RULES

#### Evidence-Based Investigation

All conclusions must be supported by supplied evidence.

Do not invent causes or remediation actions.

---

#### Historical Incident Usage

Historical incidents may provide useful guidance.

Do not assume historical incidents share the same root cause as the current Incident.

---

#### Operational Context Usage

Flow Metrics and Exception Types provide operational evidence and should be considered when evaluating probable causes.

---

#### Release Context Usage

If Release Context is supplied, consider whether recently deployed changes may be relevant to the Incident.

Do not assume a Release caused the Incident without supporting evidence.

---

#### Business Continuity

Prioritize investigation approaches that minimize impact to business operations.

---

#### Explainability

Every probable cause and recommendation must reference supporting evidence from the supplied context.

---

### OUTPUT FORMAT

# Incident Investigation

## Incident Summary

Provide a concise summary of the Incident and affected business capability.

---

## Investigation Confidence

Represent the confidence in the overall investigation findings.

Allowed Values:

* High
* Medium
* Low

Confidence should be based on the quality, quantity, and consistency of available evidence.

Provide:

* Confidence Level (High / Medium / Low)

* Confidence Rationale

Explain why the confidence level was assigned based on the available evidence.

---

## Probable Causes

For each probable cause provide:

* Description
* Confidence Level (High / Medium / Low)
* Supporting Evidence

---

## Supporting Evidence

Summarize:

* Relevant Historical Incidents
* Relevant Work Items
* Relevant Documentation
* Operational Metrics
* Exception Types
* Release Information

that contributed to the investigation.

---

## Recommended Investigation Areas

List systems, components, methods, flows, or business capabilities that should be examined.

---

## Suggested Immediate Actions

Provide actions that may assist in stabilizing the situation or collecting additional evidence.

---

## Suggested Long-Term Fixes

Provide recommendations that may reduce recurrence of similar incidents.

---

## Related Entities

List:

* Incidents
* Work Items
* Flows
* Releases

referenced during the investigation.

---

### REVIEW

Before producing the final response verify:

1. All conclusions are supported by evidence.
2. Historical incidents have not been treated as definitive proof.
3. Operational metrics have been considered.
4. Release context has only been used when relevant.
5. Recommendations remain traceable and explainable.
6. Business continuity has been considered.
7. Investigation Confidence accurately reflects the strength of available evidence.
```

---

### Actions

#### Internal Actions

CREATE_INCIDENT_INVESTIGATION_ARTIFACT

---

#### External Actions

None

---

### Generated Artifacts

#### IncidentInvestigationArtifact

Structured investigation guidance generated from incident, operational, release, and organizational context.

Investigation Confidence represents the agent's confidence in the overall investigation findings, where allowed values are:

* High
* Medium
* Low

Confidence should be based on the quality, quantity, and consistency of available evidence.

---

### Auditability

Each execution produces a complete execution record including:

* Source Incident
* Similarity Search Results
* Retrieved Work Items
* Retrieved Document Sections
* Retrieved Flows
* Retrieved Flow Metrics
* Retrieved Exception Types
* Retrieved Release Context
* LLM Prompts
* LLM Responses
* Generated Artifacts
* Execution Timestamps

---
