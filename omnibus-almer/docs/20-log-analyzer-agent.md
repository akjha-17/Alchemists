# Omnibus ALMer

## 20 - Log Analyzer Agent

### Purpose

The Log Analyzer Agent is responsible for transforming raw application logs into operational knowledge stored within the Omnibus Oracle Knowledge Graph.

The agent maps observed runtime activity to existing Flow nodes, generates operational metrics, classifies exception activity, and identifies operationally significant areas of the application.

The generated operational knowledge supports:

* Operational Observability
* Work Item Generation
* Support Investigation

The Log Analyzer Agent does not perform root-cause analysis and does not generate remediation recommendations.

Its responsibility is limited to transforming operational telemetry into graph-native knowledge.

---

## Agent Category

Operations Agent

---

## Primary Objective

Convert application logs into operational metrics, exception classifications, utilization statistics, and operational risk indicators.

---

## Agent Definition Model

### Role

Log Analyzer Agent

Acts as an operational telemetry processing engine responsible for generating operational intelligence from application logs.

---

### Task

Analyze application logs and generate graph-native operational knowledge.

---

### Context

The agent consumes:

* Application Logs

The agent creates and updates:

* FlowMetric

The agent references and enriches with edges/links existing:

* ExceptionType
* Flow
* Method
* Environment

nodes within the Knowledge Graph.

---

### Rules

#### Environment Isolation

FlowMetrics are environment-specific.

Metrics, scoring calculations, and trend analysis must be performed independently for each Environment.

#### Trace Identifier Requirement

Flow reconstruction requires a Correlation Identifier, Trace Identifier, Request Identifier, or equivalent identifier within application logs.

Without a request-scoped identifier, Flow reconstruction is not supported.

---

#### Deterministic Processing

All processing performed by the Log Analyzer Agent must be deterministic.

Application logs must not be sent to Large Language Models.

---

#### Immutable Historic Metrics

FlowMetric nodes represent historical operational observations.
Once a metric period has closed, the corresponding FlowMetric must not be modified.
Only the currently active period may be updated during metric collection.

---

#### Materialized Aggregates

Monthly FlowMetrics are materialized aggregates derived from Daily FlowMetrics.
Daily FlowMetrics are generated directly from log processing.
Monthly FlowMetrics may be recalculated while the current month remains active.
After the month closes, the Monthly FlowMetric becomes immutable.

---

#### Explainability

All generated FlowMetrics must remain traceable to source log data.

---

### Output Formats

* FlowMetric

---

### Review

Before completing execution verify:

1. Flow resolution completed successfully.
2. Flow metrics were generated.
3. Exception classifications were generated.
4. Daily aggregates were updated.
5. Monthly aggregates were updated.
6. Criticality scores were calculated.
7. Risk scores were calculated.

---

## Operation 1 - Flow Resolution

### Purpose

Resolve observed runtime execution paths to existing Flow nodes.

---

### Input

Application Logs

---

### Processing Flow

#### Step 1

Group log entries by:

* Trace Identifier

---

#### Step 2

Sort log entries by timestamp.

---

#### Step 3

Extract observed method execution sequence.

Example:

```text
Controller
Service
Repository
```

---

#### Step 4

Generate Flow Signature.

Example:

```text
Controller|Service|Repository
```

---

#### Step 5

Resolve the Flow Signature to an existing Flow node.

Flow nodes are created during source code ingestion and AST processing.

The Log Analyzer Agent does not create Flow nodes.

---

### Output

Resolved Flow references used for metric generation.

---

## Operation 2 - Base Metric Generation

### Purpose

Generate hourly/daily/monthly operational metrics for each resolved Flow.

---

### Input

Resolved Flows

Resolved Environment

Application Logs

---

### Processing

For each Flow calculate:

* Total Calls
* Exception Count
* Average Duration
* Minimum Duration
* Maximum Duration

Calculate:

```text
fragility_score = exception_count / total_calls
```

---

### Output

Create a new FlowMetric node for the selected period.

Supported periods:

HOURLY
DAILY
MONTHLY

NOTE: Production implementations may optionally generate HOURLY metrics.
NOTE: For POC & Demo, we ONLY generate DAILY and MONTHLY metrics.

---

### FlowMetric Properties

* metric_id
* period_type
* period_start
* period_end
* total_calls
* exception_count
* avg_duration_ms
* min_duration_ms
* max_duration_ms
* fragility_score
* criticality_score
* risk_score

---

### Period Types

Supported values:

```text
HOURLY
DAILY
MONTHLY
```

---

### Relationships

```text
(Flow)
    -[:HAS_METRIC]->
(FlowMetric)

(FlowMetric)
    -[:OBSERVED_IN]->
(Environment)
```

---

## Operation 3 - Exception Classification

### Purpose

Classify exception activity observed during Flow execution.

---

### Input

Exception log entries.

---

### Processing

For each exception occurrence:

1. Read exception log entry.
2. Read associated exception block until the next log entry.
3. Perform keyword matching against known exception types.
4. Identify matching ExceptionType.
5. If no matching ExceptionType is found, use "UnknownException" or "UnclassifiedException" ExceptionType node.

---

### ExceptionType Properties

* exception_name

Examples:

* NullReferenceException
* TimeoutException
* SqlException
* IOException

---

### Relationships

```text
(FlowMetric)
    -[:HAS_EXCEPTION {count}] ->
(ExceptionType)
```

---

### Notes

Full stack traces are not stored.

Exception classification is intended for operational visibility only.

---

## Operation 4 - Aggregate Metric Maintenance

### Purpose

Maintain Daily and Monthly aggregate metrics.

---

### Input

Latest Daily FlowMetric.

---

### Processing

#### Monthly Aggregate

Retrieve Daily FlowMetrics for each Flow-Environment combination:

Traverse previous Daily FlowMetric nodes covering the days of the calendar month so far.

Aggregate:

* Total Calls
* Exception Count
* Average Duration
* Minimum Duration
* Maximum Duration

Recalculate:

```text
if total_calls > 0
fragility_score = exception_count / total_calls

else
fragility_score = 0
```

Create Monthly FlowMetric if it does not exist. Otherwise update the existing Monthly FlowMetric.
Only one Monthly FlowMetric may exist for a given:

* Flow
* Environment
* Calendar Month

---

### Metric Chains

```text
HourlyMetric
      |
      v
PREVIOUS
      |
      v
HourlyMetric
      |
      v
PREVIOUS
      |
      v
HourlyMetric


DailyMetric
      |
      v
PREVIOUS
      |
      v
DailyMetric
      |
      v
PREVIOUS
      |
      v
DailyMetric


MonthlyMetric
      |
      v
PREVIOUS
      |
      v
MonthlyMetric
      |
      v
PREVIOUS
      |
      v
MonthlyMetric
```

---

### Relationships

```text
(Hourly FlowMetric)
    -[:PREVIOUS]->
(Hourly FlowMetric)

(Daily FlowMetric)
    -[:PREVIOUS]->
(Daily FlowMetric)

(Monthly FlowMetric)
    -[:PREVIOUS]->
(Monthly FlowMetric)

(Flow)
    -[:HAS_METRIC]->
(Daily FlowMetric)

(Flow)
    -[:HAS_METRIC]->
(Monthly FlowMetric)
```

---

## Operation 5 - Flow Scoring

### Purpose

Calculate relative business importance and operational risk for all Flows.

---

### Input

All Daily FlowMetrics or all Monthly FlowMetrics for a given period.

---

### Processing

#### Phase 1

Calculate:

```text
total_calls_all_flows = SUM(flow_metric.total_calls)
```

across all FlowMetrics within the selected period.

The calculation shall be performed independently for each Environment.

---

#### Phase 2

For every FlowMetric calculate:

```text
criticality_score =
flow_total_calls /
total_calls_all_flows
```

This represents the percentage of total observed system activity attributable to the Flow.

Range:

```text
0.0 → 1.0
```

---

#### Phase 3

Calculate:

```text
risk_score =
criticality_score * fragility_score
```

Range:

```text
0.0 → 1.0
```

---

### Output

Update:

* Daily FlowMetrics
* Monthly FlowMetrics

with:

* criticality_score
* risk_score

---

### Usage

Flow scoring supports:

* Operational Dashboards
* Work Item Constructor Agent
* Support Agent

---

## Knowledge Graph Dependencies

The Log Analyzer Agent requires access to:

* Flow
* FlowMetric
* ExceptionType
* Method
* Environment

---

## Large Language Model Usage

LLM interaction is not required.

Application logs are never transmitted to Large Language Models.

All processing is deterministic.

---

## Actions

### Internal Actions

CREATE_FLOW_METRIC

UPDATE_FLOW_METRIC

LINK_FLOW_TO_FLOW_METRIC

LINK_FLOW_METRIC_TO_ENVIRONMENT

LINK_EXCEPTION_TO_FLOW_METRIC

---

### External Actions

None

---

## Generated Graph Structures

### Flow Metrics

```text
Flow
    |
HAS_METRIC
    |
    v
FlowMetric
    |
OBSERVED_IN
    |
    v
Environment
```

---

### Exception Classification

```text
FlowMetric
    |
    v
ExceptionType
```

---

### Time-Series Metrics

```text
FlowMetric
      |
      v
PREVIOUS
      |
      v
FlowMetric
```

---

## Operational Dashboards

### Fragility Heatmap

Displays:

* Flow Name
* Exception Count
* Total Calls
* Fragility Score

Purpose:

Identify unstable Flows.

---

### Criticality Ranking

Displays:

* Flow Name
* Total Calls
* Criticality Score

Purpose:

Identify business-important Flows.

---

### Risk Heatmap

Displays:

* Criticality Score
* Fragility Score
* Risk Score

Purpose:

Identify high-value Flows experiencing failures.

---

### Flow Trend Analysis

Displays:

* Criticality Trend
* Fragility Trend
* Risk Trend

across:

* Hourly Metrics
* Daily Metrics
* Monthly Metrics

Purpose:

Identify degrading operational behavior.

Release deployment events may be displayed as timeline markers using Release DEPLOYED_TO.deploy_datetime values.

When FlowMetrics are environment-specific, trend analysis shall be performed within the selected Environment.

---

### Usage/Criticality vs Test Coverage

X-Axis:

* Criticality Score

Y-Axis:

* Test Coverage

  * Distinct Test Cases associated with the Flow

Bubble Size:

* Exception Count

Graph Traversal:

```text
Flow
    |
    v
Method
    |
    v
WorkItem
    |
    v
TestSuite
    |
    v
TestCase
```

Purpose:

Identify business-important Flows that are insufficiently tested.

Examples:

* High Criticality + Low Test Coverage
* High Criticality + High Exception Count

These represent strong candidates for additional testing investment.

---

### Execution Topology

Visualizes:

* Flow
* Method Sequence

Purpose:

Understand application execution behavior.

---

## Downstream Consumers

Operational knowledge generated by the Log Analyzer Agent is consumed by:

* Work Item Constructor Agent
* Support Agent

---

## Auditability

Each execution records:

* Processing Timestamp
* Source Log Window
* Resolved Flows
* Generated Metrics
* Generated Exception Classifications
* Fragility Calculations
* Criticality Calculations
* Risk Calculations
* Execution Duration

---
