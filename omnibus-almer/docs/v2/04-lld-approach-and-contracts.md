# 04 — LLD Approach and Core Contracts

**Status:** Draft · **Date:** 26 Nov 2026 · **Audience:** engineering team, Architecture Office (process), InfoSec (contracts)

This document answers two questions: **how we design** (HLD → ADR → LLD → build, with which artifacts and reviews), and **what the core contracts are**, so that every LLD builds on the same foundations.

## 1. How we design

```mermaid
flowchart LR
    RFC["RFC<br/>problem, options,<br/>recommendation"] --> ADR["ADR(s)<br/>decision + consequences"]
    ADR --> HLD["HLD update<br/>(doc 03)"]
    HLD --> LLD["LLD per component<br/>(template §2)"]
    LLD --> TM["Threat-model delta<br/>(doc 05)"]
    TM --> REV{"Design review"}
    REV -->|approved| BUILD["Build with<br/>fitness functions (§10)"]
    REV -->|changes| LLD
    BUILD --> GATE["Phase gate review<br/>(Architecture Office, InfoSec)"]
```

| Artifact | When | Size | Reviewed by |
|---|---|---|---|
| **RFC** | Any change that crosses a component boundary or adds a technology | 1–3 pages | Team design review (weekly) |
| **ADR** (MADR format, [`adr/`](adr/README.md)) | Every significant, hard-to-reverse decision | 1 page | Tech lead; Architecture Office at phase gates |
| **HLD** ([03](03-target-architecture-hld.md)) | Updated whenever an ADR changes the container view, flows or NFRs | Living | Architecture Office |
| **LLD** | Before building a component or a major change to it | 4–10 pages | Team plus a security champion; InfoSec for identity, policy, adapters and data |
| **Threat-model delta** | With every LLD | Table | Security champion; InfoSec for T3+ actions and new data sources |

**Working rules**

- Docs-as-code: Markdown and Mermaid in this repo, changed by pull request. Optionally, model C4 in Structurizr DSL once there are more than about 15 containers.
- An LLD is "done" when it meets the checklist in §2. Unresolved questions are listed with owners and dates, not hidden.
- Decisions made in meetings are captured as ADRs within one week, or they didn't happen.
- Every LLD names its **fitness functions**: automated checks that keep the design true over time (§10).

## 2. LLD template

1. **Context and scope:** links to HLD sections and ADRs; what is out of scope.
2. **Responsibilities:** what the component owns, and explicitly what it does not.
3. **Interfaces:** OpenAPI, JSON Schema, MCP tool schemas, A2A card or events (CloudEvents types), with versioning rules.
4. **Data model:** entities, keys, indexes, retention, classification.
5. **Behaviour:** sequence diagrams for the main and error paths; a state machine where state exists.
6. **Failure modes:** table of *failure → detection → behaviour → recovery*. Default behaviour must be safe (deny, queue).
7. **Security controls:** authN/Z, secrets, input validation, threat-model delta (STRIDE plus OWASP Agentic IDs).
8. **Observability:** spans (names and attributes), metrics, logs, dashboards, alerts, SLOs.
9. **Testing:** unit, contract, policy and integration tests, eval suites, load tests, and how the fitness functions are enforced in CI.
10. **Capacity and cost:** expected load, scaling model, token and storage cost.
11. **Rollout:** feature flags, migration, shadow mode, rollback.
12. **Open questions:** owner and due date for each.

## 3. LLD backlog (in build order)

| # | LLD | Depends on | Phase |
|---|---|---|---|
| 1 | Action contracts and registry | — | 1 |
| 2 | Identity, token handling and OBO | — | 1 |
| 3 | Action Gateway (PEP) and policy input builder | 1, 2 | 1 |
| 4 | Audit ledger and evidence store | — | 1 |
| 5 | Approval service (Teams / ADO) | 3, 4 | 1 |
| 6 | Facts service (PIP) | 3, 8 | 1–2 |
| 7 | Ingestion framework and ADO connectors | — | 2 |
| 8 | Knowledge query service and Oracle MCP server | 7 | 2 |
| 9 | Agent runtime and agent package specification | 3, 8 | 1–2 |
| 10 | Eval harness and datasets | 9 | 1–2 |
| 11 | Sentinel MCP server | 3, 5 | 3–4 |
| 12 | A2A endpoint | 9 | 4 |
| 13 | Governance console | 3–5, 8 | 2–4 |

## 4. Core contracts

### 4.1 Action contract

An action contract is the unit of governance: what an agent may ask for, how dangerous it is, which facts a decision needs, and how it is executed. Contracts live in `contracts/` and are versioned. A breaking change requires a new major version.

```yaml
id: ado.workitem.create
version: 1
title: Create an Azure DevOps work item
family: work_tracking
owner: it-tools-ado                 # policy-set owner (CODEOWNERS)
side_effect: external_write         # read | internal_write | external_write | irreversible
tier: T2                            # see doc 06 §2
tier_rank: 2
reversible: true
compensation: ado.workitem.remove@1
idempotency: required
max_per_run: 10
params_schema:                      # JSON Schema 2020-12
  type: object
  additionalProperties: false
  required: [project, work_item_type, title]
  properties:
    project: {type: string, maxLength: 64}
    area_path: {type: string, maxLength: 256}
    work_item_type: {enum: [Product Backlog Item, Bug, Task, Feature, Epic]}
    title: {type: string, minLength: 5, maxLength: 255}
    description_md: {type: string, maxLength: 20000}
    acceptance_criteria_md: {type: string, maxLength: 10000}
    parent_id: {type: integer}
    tags: {type: array, maxItems: 10, items: {type: string, maxLength: 40}}
required_facts: [target_program, caller_can_write_area_path]
max_fact_age_s: 900
obligations_default:
  - {type: label, value: ai-generated}
  - {type: link_evidence}           # adds a link to the audit record
execution:
  adapter: ado
  auth: obo                         # obo | agent_identity
```

Mapping from the POC: `CREATE_WORK_ITEM` and `CREATE_BUG` → `ado.workitem.create@1`; `ADD_PR_COMMENT` → `ado.pr.comment@1`; `STORE_*` → `omnibus.artifact.store@1` with `artifact_kind`; `QUERY_GRAPHQL` is a read and is no longer an action. It is recorded as a `knowledge.accessed` event.

### 4.2 Action request

The request body never carries identity. **Actor** (agent) and **subject** (user) come from the validated tokens on the call.

```json
{
  "request_id": "01JFA7Q3XK1T3N5P7R9V1X3Z5B",
  "idempotency_key": "run-7c1e:wi:3",
  "action": {"id": "ado.workitem.create", "version": 1},
  "params": {
    "project": "eLIMS",
    "work_item_type": "Bug",
    "title": "Validate sample type before persistence in SampleService",
    "description_md": "Raised from SonarQube finding S2077 ...",
    "tags": ["security"]
  },
  "purpose": "Remediate open SonarQube finding on ResultService",
  "evidence": ["kg://sonarqube/elims/issue/AX12", "kg://ado/eLIMS/workitem/4411"],
  "run": {"run_id": "run-7c1e", "step": 3}
}
```

### 4.3 Policy input and decision

The PEP builds the policy input. Requester data appears **only** under `action.params`. Everything else comes from tokens, the registry or the facts service, each fact with its source and timestamp.

```json
{
  "action": {"id": "ado.workitem.create", "version": 1, "params": {"project": "eLIMS", "work_item_type": "Bug"}},
  "actor": {"agent_id": "almer.wi-constructor", "agent_version": "1.4.0", "platform": "omnibus", "verified": true},
  "subject": {"user_object_id": "6f1d...", "groups": ["g-elims-dev"], "roles": ["Developer"]},
  "resource": {"system": "ado", "project": "eLIMS", "program": "elims-milk", "classification": "internal"},
  "facts": {
    "target_program": {"value": "elims-milk", "source": "oracle", "as_of": "2027-02-01T10:14:58Z"},
    "caller_can_write_area_path": {"value": true, "source": "ado-permissions", "as_of": "2027-02-01T10:14:59Z"}
  },
  "context": {"environment": "prod", "actions_in_run": 2, "run_budget_tokens_left": 41000}
}
```

```json
{
  "allow": true,
  "obligations": [
    {"type": "label", "value": "ai-generated"},
    {"type": "link_evidence"}
  ],
  "reasons": [],
  "policy_bundle": "sentinel-baseline@2027.01.3+elims-milk@4",
  "decision_id": "f1c2c1a0-6a8e-4d8e-9b0f-2b7d4c7e9a11"
}
```

### 4.4 Policy sketch (Rego v1) and tests

```rego
package sentinel.decision

import rego.v1

# Anything not explicitly allowed is denied.
default allow := false

contract := data.sentinel.contracts[input.action.id]

agent := data.sentinel.agents[input.actor.agent_id]

allow if {
	input.actor.verified == true
	agent.status == "active"
	input.action.id in agent.allowed_actions
	contract.tier_rank <= agent.max_tier_rank
	count(deny) == 0
}

deny contains sprintf("missing required fact: %s", [name]) if {
	some name in contract.required_facts
	not input.facts[name]
}

deny contains sprintf("stale fact: %s", [name]) if {
	some name in contract.required_facts
	fact := input.facts[name]
	time.now_ns() - time.parse_rfc3339_ns(fact.as_of) > contract.max_fact_age_s * 1000000000
}

deny contains sprintf("run limit reached: %d x %s", [contract.max_per_run, input.action.id]) if {
	input.context.actions_in_run >= contract.max_per_run
}

deny contains "open critical findings on the target release" if {
	contract.family == "deployment"
	input.facts.open_critical_findings.value > 0
}

obligations contains {"type": "require_approval", "approver_role": contract.approver_role, "min_approvers": contract.min_approvers} if {
	contract.tier_rank >= 3
}

obligations contains {"type": "label", "value": "ai-generated"} if {
	contract.side_effect == "external_write"
}

reasons := [r | some r in deny]
```

```rego
package sentinel.decision_test

import rego.v1

import data.sentinel.decision

agents := {"almer.wi-constructor": {"status": "active", "allowed_actions": ["ado.workitem.create"], "max_tier_rank": 2}}

contracts := {"ado.workitem.create": {"tier_rank": 2, "side_effect": "external_write", "max_per_run": 10, "required_facts": [], "family": "work_tracking"}}

base_input := {
	"actor": {"agent_id": "almer.wi-constructor", "verified": true},
	"action": {"id": "ado.workitem.create"},
	"context": {"actions_in_run": 0},
	"facts": {},
}

test_unknown_agent_is_denied if {
	not decision.allow with input as object.union(base_input, {"actor": {"agent_id": "someone-else", "verified": true}})
		with data.sentinel.agents as agents
		with data.sentinel.contracts as contracts
}

test_registered_agent_is_allowed_and_labelled if {
	decision.allow with input as base_input
		with data.sentinel.agents as agents
		with data.sentinel.contracts as contracts
	{"type": "label", "value": "ai-generated"} in decision.obligations with input as base_input
		with data.sentinel.agents as agents
		with data.sentinel.contracts as contracts
}

test_run_limit_denies if {
	not decision.allow with input as object.union(base_input, {"context": {"actions_in_run": 10}})
		with data.sentinel.agents as agents
		with data.sentinel.contracts as contracts
}
```

CI runs `opa check --strict`, `regal lint`, and `opa test --coverage` with a minimum coverage threshold per bundle (start at 90% for the baseline set).

### 4.5 Ledger event

Events use the CloudEvents 1.0 envelope. Hash chaining uses flat extension attributes. Large or sensitive content (prompts, outputs, previews) goes to the encrypted evidence store and is referenced by pointer and hash.

```json
{
  "specversion": "1.0",
  "type": "com.omnibus.sentinel.action.decided.v1",
  "source": "/omnibus/sentinel/prod/gateway",
  "id": "01JFA7Q8ZK3V5N2M4P6R8T0W2Y",
  "time": "2027-02-01T10:15:02.114Z",
  "subject": "action/01JFA7Q3XK1T3N5P7R9V1X3Z5B",
  "datacontenttype": "application/json",
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01",
  "ledgerseq": 120034,
  "ledgerprevhash": "sha256:5d1e0c7a...",
  "ledgerhash": "sha256:c0a91f42...",
  "data": {
    "action_request_id": "01JFA7Q3XK1T3N5P7R9V1X3Z5B",
    "action": {"id": "ado.workitem.create", "version": 1, "params_sha256": "9f2c41aa..."},
    "actor": {"agent_id": "almer.wi-constructor", "agent_version": "1.4.0"},
    "subject": {"user_object_id": "6f1d..."},
    "program": "elims-milk",
    "decision": {"allow": true, "obligations": [{"type": "label", "value": "ai-generated"}], "reasons": [], "policy_bundle": "sentinel-baseline@2027.01.3+elims-milk@4"},
    "facts_sha256": "1a7b90de...",
    "evidence": {"refs": ["kg://ado/eLIMS/workitem/4411"], "blob": "evidence/2027/02/01/01JFA7Q3XK.json.enc", "blob_sha256": "77ab03c2..."}
  }
}
```

Event types: `action.requested`, `action.decided`, `approval.requested|granted|rejected|expired`, `action.executed|failed|compensated`, `agent.run.started|completed`, `knowledge.accessed` (sampled for low tiers, complete for restricted data), `policy.bundle.activated`, `agent.status.changed` (kill switch).

`ledgerhash = sha256(ledgerprevhash || canonical_json(event without ledgerhash))`. A daily anchor (the latest hash) is written to the immutable evidence store and to the SIEM, so tampering becomes detectable.

### 4.6 Approval

```json
{
  "approval_id": "apr-01JFA7QB1C3E5G7J9L1N3Q5S7U",
  "action_request_id": "01JFA7Q3XK1T3N5P7R9V1X3Z5B",
  "required": {"approver_role": "program-lead:elims-milk", "min_approvers": 1, "separation_of_duties": "approver_not_subject"},
  "preview": {"rendered_md_blob": "evidence/2027/02/01/apr-01JFA7QB.md.enc", "evidence_refs": ["kg://sonarqube/elims/issue/AX12"]},
  "channel": "teams",
  "expires_at": "2027-02-03T10:15:00Z",
  "decisions": [{"approver_object_id": "9c2e...", "decision": "approve", "at": "2027-02-01T11:02:41Z", "comment": "OK"}]
}
```

Rules:

- The preview shows the **exact** payload to be executed and its evidence, not only a model-written summary.
- Approval binds to `params_sha256`. Any change to the parameters invalidates it.
- Expiry returns the action to the caller as `expired`.

### 4.7 Idempotency, retries, outbox and compensation

- `idempotency_key` is unique per (actor, action id). A repeat returns the original outcome without re-executing. This protects against client retries and, for multi-step chains, against a workflow engine re-running a step when it resumes.
- Action state changes and their ledger events are committed in **one PostgreSQL transaction** (write-ahead). A relay publishes them to the SIEM and the event bus (transactional outbox).
- Adapters retry only idempotent operations, with bounded exponential backoff. Non-idempotent failures go to `Failed` with operator alerting.
- Compensation is itself an action (for example `ado.workitem.remove@1`) and goes through the same policy pipeline.

### 4.8 Error model

Errors use RFC 9457 problem details, including the audit id so that users and operators can trace the outcome.

```json
{
  "type": "https://omnibus.internal/problems/policy-denied",
  "title": "Action denied by policy",
  "status": 403,
  "detail": "run limit reached: 10 x ado.workitem.create",
  "instance": "/actions/01JFA7Q3XK1T3N5P7R9V1X3Z5B",
  "reasons": ["run limit reached: 10 x ado.workitem.create"],
  "audit_id": "01JFA7Q8ZK3V5N2M4P6R8T0W2Y"
}
```

## 5. Agent package LLD

An ALMer agent is a reviewed, versioned package: a `BaseAgent` subclass (plan in code), its prompts, a manifest and evals ([ADR-002](adr/ADR-002-agent-orchestration-framework.md)). The runtime refuses packages whose `actions.allowed` exceed the agent's registry grant. Every package is also published as an MCP tool.

```yaml
id: almer.test-case-constructor
version: 1.3.0
owner: qe-platform
description: Drafts test cases for a work item from acceptance criteria, changed methods and historical tests.
runtime: baseagent
entrypoint: agents.test_case_constructor:TestCaseConstructorAgent
mcp_tool: run_test_case_constructor   # same inputs as the agent's screen
model:
  profile: reasoning-standard        # resolved by the model gateway, never a hard-coded deployment
  llm_calls_max: 1                    # the plan is in code; the model is used once
  max_tokens_per_run: 4000
tools:
  oracle: [get_work_item_context, find_related_tests]
actions:
  allowed: [ado.testcase.create, omnibus.artifact.store]
triggers: [manual, a2a, ado.workitem.state_changed:Ready]
evals:
  suite: evals/test_case_constructor/
  gates: {format_valid: 1.0, groundedness: 0.9, ac_coverage: 0.85}
risk_tier_max: T2
data_classification_max: internal
```

**Hardened BaseAgent** (doc 14, D7). The five steps stay exactly as they are today; hardening adds budgets, timeouts, tracing, structured output and idempotency.

```python
# Illustrative: oracle, model, sentinel and tracer are thin Omnibus interfaces.
class BaseAgent(ABC):
    agent_name: str
    requires_llm: bool = True
    max_input_tokens: int = 4000     # budget: refuse oversized prompts instead of paying for them
    llm_timeout_s: float = 30

    async def execute(self, input_data: dict, correlation_id: str | None = None) -> AgentResponse:
        corr_id = correlation_id or str(uuid.uuid4())
        with tracer.start_as_current_span(f"almer.{self.agent_name}") as span:
            context = await oracle.run_template(self.query_template, self.query_params(input_data))  # 1. plan in code
            prompt = self.build_prompt(input_data, context)                                        # 2. template
            if count_tokens(prompt) > self.max_input_tokens:
                raise BudgetExceeded(self.agent_name)
            output = None
            if self.requires_llm:                                                                   # 3. one model call
                output = await model.generate_structured(
                    self.output_schema, self.system_prompt, prompt, timeout=self.llm_timeout_s)
            actions = self.create_actions(input_data, context, output)                             # 4. typed actions
            results = [await sentinel.propose(a, idempotency_key=f"{corr_id}:{i}")                 # 5. governed
                       for i, a in enumerate(actions)]
            span.set_attribute("omnibus.actions", len(results))
            # Pending approvals are NOT awaited here: Sentinel executes them after a human approves.
            return AgentResponse(success=True, agent=self.agent_name, correlation_id=corr_id,
                                 result=output, action_results=results)
```

**Multi-step chains (only when needed).** When several agents must run in sequence, and later steps depend on earlier results or approvals, put them on a deterministic workflow engine with **BaseAgents as the nodes**. No LLM chooses the steps, so the token profile is unchanged. Microsoft Agent Framework *workflows* express the same graph with executors and edges.

```python
# Illustrative: a deterministic chain of existing agents on LangGraph.
from typing import TypedDict
from langgraph.graph import StateGraph, START, END


class ChainState(TypedDict, total=False):
    description: str
    work_item_id: str
    test_plan: dict


async def draft_work_item(state: ChainState) -> dict:
    r = await AGENT_REGISTRY["WIConstructor"].execute({"description": state["description"]})
    return {"work_item_id": r.action_results[0].external_id}


async def draft_tests(state: ChainState) -> dict:
    r = await AGENT_REGISTRY["TestCaseConstructor"].execute({"workItemId": state["work_item_id"]})
    return {"test_plan": r.result}


builder = StateGraph(ChainState)
builder.add_node("draft_work_item", draft_work_item)
builder.add_node("draft_tests", draft_tests)
builder.add_edge(START, "draft_work_item")
builder.add_edge("draft_work_item", "draft_tests")
builder.add_edge("draft_tests", END)
chain = builder.compile(checkpointer=postgres_checkpointer)  # lets a long chain resume after a restart
```

## 6. Knowledge query template LLD

Agents and external clients never send Cypher. They call named, versioned templates. The query service expands `{{acl x}}` into a mandatory security predicate, so a node without an ACL is never returned (default deny).

```yaml
id: traceability
version: 3
description: Work item to PRs, commits, files, tests and documents, security-trimmed
params:
  work_item_uri: {type: string, pattern: "^kg://ado/[^/]+/[^/]+/workitem/[0-9]+$"}
limits: {max_rows: 200, timeout_ms: 2000}
cypher: |
  MATCH (wi:WorkItem {uri: $work_item_uri})
  WHERE {{acl wi}}
  OPTIONAL MATCH (wi)-[:ASSOCIATED_WITH]->(pr:PullRequest)
  WHERE {{acl pr}}
  OPTIONAL MATCH (pr)-[:CONTAINS]->(:Commit)-[:MODIFIES]->(f:File)
  WHERE {{acl f}}
  OPTIONAL MATCH (tc:TestCase)-[:VALIDATES]->(wi)
  WHERE {{acl tc}}
  OPTIONAL MATCH (wi)-[:REFERENCES]->(ds:DocumentSection)
  WHERE {{acl ds}}
  RETURN wi { .uri, .title, .state, .source_url } AS work_item,
         collect(DISTINCT pr { .uri, .title, .status, .source_url }) AS pull_requests,
         collect(DISTINCT f { .uri, .path }) AS files,
         collect(DISTINCT tc { .uri, .title }) AS test_cases,
         collect(DISTINCT ds { .uri, .title, .source_url }) AS documents
# {{acl x}} expands to: any(g IN x.acl WHERE g IN $principal_groups)
```

Results always carry citations (`uri`, `source_url`, `as_of`), so agents can ground their claims and approvers can verify them.

## 7. API surface (summary)

| Interface | Consumers | Main operations |
|---|---|---|
| REST (OpenAPI 3.1) | Console, integrations | `POST /actions`, `GET /actions/{id}`, `POST /approvals/{id}/decision`, `GET /ledger`, registry CRUD (admin roles), `GET /agents` |
| Sentinel MCP server | Any MCP client | One tool per enabled action contract (e.g., `ado_create_work_item`), `get_action_status` |
| Oracle MCP server | Any MCP client | `search_knowledge`, `get_work_item_context`, `trace_requirement`, `impact_of_change`, `find_similar_incidents`, `get_flow_health` |
| A2A | Peer agents | Agent Cards for published ALMer agents; task send, stream and cancel |
| GraphQL | Console and reporting | Existing `workItem` and `incident` queries, authenticated, no GraphiQL in production |
| Events (CloudEvents) | SIEM, analytics, ingestion | Ledger events, `source.changed`, `graph.changed` |

Tool and parameter conventions for MCP are in [07 §4](07-interoperability-mcp-a2a.md#4-omnibus-as-mcp-servers).

## 8. Target module layout

```text
omnibus/
  shared/                 identity, telemetry, config, errors, clients (oracle, sentinel, model)
  sentinel/
    domain/               ActionRequest, Contract, Decision, Approval, LedgerEvent (framework-free)
    gateway/              PEP orchestration (depends on domain ports only)
    policy/               OPA client, policy input builder
    facts/                fact resolvers (oracle, ado, sonarqube, ...)
    approvals/
    ledger/
    adapters/             ado/, sharepoint/, itsm/ (the ONLY write path to systems of record)
    api/                  REST, Sentinel MCP server
    app.py                composition root (wires ports to adapters)
  oracle/
    domain/               canonical model (generated from schema-as-code)
    connectors/           ado/, git/, sharepoint/, sonarqube/, otel/, itsm/
    pipeline/             normalize, resolve, write, enrich, quality
    query/                templates, trimming, GraphRAG
    api/                  Oracle MCP server, GraphQL
  almer/
    runtime/              BaseAgent pipeline, budgets, tracing, MCP tool exposure; workflow-engine adapter for chains
    agents/<name>/        graph.py, prompts/, manifest.yaml
    a2a/
contracts/                action contracts (YAML) + JSON Schemas
policies/                 baseline/, domain/<family>/, program/<program>/, *_test.rego
schema/                   ontology-as-code (source for constraints, models, GraphQL, MCP schemas)
evals/                    datasets, rubrics, harness
infra/                    Terraform (Odysseus modules), pipelines
```

Import rules are enforced with `import-linter`:

```ini
[importlinter]
root_packages = omnibus
include_external_packages = True

[importlinter:contract:write-path]
name = Only Sentinel may reach write adapters
type = forbidden
source_modules =
    omnibus.almer
    omnibus.oracle
forbidden_modules =
    omnibus.sentinel.adapters

[importlinter:contract:domain-purity]
name = Domain packages stay framework-free
type = forbidden
source_modules =
    omnibus.sentinel.domain
    omnibus.oracle.domain
forbidden_modules =
    fastapi
    neo4j
    langgraph
    httpx
```

## 9. Testing strategy and CI gates

| Layer | What | Gate |
|---|---|---|
| Unit | Domain logic, policy input builder, parsers | Coverage ≥ 80% on `domain/` and `gateway/` |
| Policy | `opa test` per bundle, Regal lint, `opa check --strict` | Coverage ≥ 90% baseline; no failing tests |
| Contract | JSON Schemas validate examples; MCP tool manifest snapshots; A2A card snapshots | Any manifest change needs review (rug-pull guard) |
| Integration | Testcontainers: PostgreSQL, Neo4j, OPA; adapter tests against ADO sandbox | Green on main |
| Evals | Per-agent suites ([06 §4](06-governance-guardrails-evals-observability.md#4-evaluation-strategy)) | Agent-specific thresholds; no regression > 2 pts |
| Security | SAST (Semgrep or Bandit), dependencies (pip-audit/OSV), containers (Trivy), IaC (Checkov), secrets (gitleaks) | No critical or high findings without an exception record |
| Performance | k6 or Locust on PEP and query service | p95 targets from [03 §11](03-target-architecture-hld.md#11-non-functional-requirements-planning-assumptions-for-board-confirmation) |
| Resilience | Kill OPA, ledger or adapter in staging | Actions deny or queue; never execute |

## 10. Architecture fitness functions

1. No module outside `omnibus.sentinel.adapters` imports write clients for systems of record (import-linter).
2. Every action contract has an owner, policy tests and a JSON Schema (CI script).
3. Every agent package has an eval suite with passing gates and `actions.allowed` ⊆ registry grant (CI plus runtime check).
4. Every HTTP route declares an auth dependency (test that enumerates FastAPI routes).
5. No `verify=False`, no `:latest` images, no secrets in the repo (CI grep plus gitleaks).
6. Runtime invariant: every `action.executed` has a preceding `action.decided` with `allow = true`. A nightly ledger audit job alerts on violations.
7. Knowledge freshness and link-precision SLOs are monitored ([08 §13](08-knowledge-graph-automation.md#13-quality-and-evaluation-of-the-graph)).
