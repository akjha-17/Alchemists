# 03 — Target Architecture (High-Level Design)

**Status:** Draft for Architecture Office review · **Date:** 26 Nov 2026 · **Owners:** Omnibus tech lead (author), GSC Architecture Office (approver)

## 1. Purpose and scope

This HLD describes Omnibus ALMer v2 at the level the Architecture Office needs to approve: context, containers, key flows, data, deployment, quality attributes and extension points. Component internals belong in LLDs ([04](04-lld-approach-and-contracts.md)). Security detail is in [05](05-security-architecture-and-threat-model.md).

**In scope (2027):** Omnibus Sentinel (action control plane), Omnibus Oracle (knowledge plane), ALMer reference agents, MCP/A2A/REST interfaces, integration with the Microsoft platform estate.
**Out of scope:** a general agent builder, chat UI, ingestion of LIMS *operational* data (samples, results, patient or client data). Omnibus ingests delivery and operations *metadata* only.

## 2. Architecture drivers

**Business goals.** Safe adoption of agents across delivery teams; less context reconstruction; end-to-end traceability; reusable knowledge for every agent platform.

**Quality attributes, in priority order:**

1. Security and governance (non-bypassable, least privilege, fail-closed)
2. Auditability (evidence-grade records)
3. Interoperability (any agent platform via open protocols)
4. Evolvability (swap models, frameworks, stores, protocols)
5. Reliability
6. Cost efficiency
7. Performance

**Constraints.**

- Microsoft-centric estate: Entra ID, Azure, Azure DevOps, M365/SharePoint, Copilot Studio.
- The organizational AI platform is **Odysseus** (Foundry Terraform modules by CoE Cloud Engineering).
- Regulated programs may require evidence and segregation.
- Small initial team.

**Assumptions** (*planning assumptions*, to be confirmed):

- 2027 scale: up to 30 programs, 3,000 users, 200 registered agents, 100k governed actions per month.
- Azure OpenAI / Foundry models in approved regions.

## 3. Architecture principles

| # | Principle | Implication |
|---|---|---|
| P1 | **Govern actions, not conversations** | Control points sit at side effects. Reads are governed by identity and security trimming; writes by policy and approvals. |
| P2 | **Non-bypassable and fail-closed** | Only Sentinel adapters hold write authority to systems of record. If the PDP or ledger is unavailable, actions are denied or queued, never executed. |
| P3 | **Facts, not claims** | The PEP assembles policy input from authenticated identity and authoritative sources (Oracle, scanners, ADO). Requester-supplied data is only ever `params`. |
| P4 | **Least privilege, delegated authority** | Act as the user (OBO) or as a scoped agent identity. No PATs, no shared accounts. |
| P5 | **Workflows before autonomy** | Known tasks are coded graphs; the model is used for judgment steps with structured outputs. |
| P6 | **Protocols at the edge, domain at the core** | Ports and adapters: MCP, A2A, REST and GraphQL are edge adapters over stable domain contracts. |
| P7 | **Everything has provenance** | Every node, edge, decision and artifact carries source, version, time and producer. |
| P8 | **Evidence by default** | Append-only, hash-chained ledger, written before execution. |
| P9 | **Meet users where they work** | Triggers and outputs also live in ADO, Teams, the IDE and Copilot. The Omnibus app remains the showcase and power-user destination and the governance console. |
| P10 | **Integrate commodity, build differentiators** | Use Entra, APIM, Agent 365, Foundry and Azure Monitor; build contracts, PEP, facts, ledger and the knowledge graph. |
| P11 | **Evaluate before shipping** | Every agent, prompt, model and policy change passes eval and policy test gates. |
| P12 | **Design for replaceability** | Models, frameworks, stores and protocols sit behind interfaces with conformance tests. |

## 4. System context (C4 level 1)

```mermaid
flowchart LR
    subgraph People
        U1["Engineers, QA, Release,<br/>Support, Product"]
        U2["Approvers, policy owners,<br/>auditors"]
    end
    subgraph AgentClients["Agent clients"]
        C1["Copilot Studio agents"]
        C2["Foundry / Odysseus agents"]
        C3["IDE agents<br/>(GitHub Copilot, Claude Code, ...)"]
        C4["Other enterprise agents<br/>(via A2A)"]
    end
    OMNI["Omnibus ALMer<br/>Oracle · Sentinel · ALMer agents"]
    subgraph Platform["Enterprise platform services"]
        P1["Entra ID + Agent ID"]
        P2["APIM AI Gateway"]
        P3["Azure OpenAI / Foundry models"]
        P4["Agent 365 inventory"]
        P5["Microsoft Sentinel SIEM, Purview"]
    end
    subgraph Systems["Systems of record"]
        S1["Azure DevOps"]
        S2["SharePoint / Wiki"]
        S3["SonarQube, Trivy, Qualys, Wiz"]
        S4["JFrog, Octopus"]
        S5["BMC Helix / ServiceNow"]
        S6["Grafana, ELK, OTel traces"]
    end
    U1 --> C1 & C3
    U2 -->|"approve, author policy, audit"| OMNI
    C1 & C2 & C3 & C4 -->|"MCP / A2A"| P2 --> OMNI
    OMNI -->|"ingest (read)"| Systems
    OMNI -->|"governed writes (OBO)"| S1 & S2 & S5
    OMNI --> P1 & P3 & P4 & P5
```

## 5. Container view (C4 level 2)

```mermaid
flowchart TB
    subgraph Edge["Edge and interop (behind APIM AI Gateway)"]
        MCPO["Oracle MCP server<br/>(read, security-trimmed)"]
        MCPS["Sentinel MCP server<br/>(governed actions)"]
        A2A["A2A endpoint<br/>(ALMer agent cards)"]
        API["REST + GraphQL API<br/>(console, integrations)"]
    end
    subgraph Sentinel["Omnibus Sentinel: action control plane"]
        GW["Action Gateway (PEP)"]
        REG["Action and agent registry<br/>(contracts, owners, tiers)"]
        PDP["Policy engine<br/>(OPA sidecar, signed bundles)"]
        PIP["Facts service (PIP)"]
        APR["Approval service<br/>(Teams / ADO approvals)"]
        EXE["Execution adapters<br/>(ADO, SharePoint, ITSM)"]
        LED["Audit ledger<br/>(append-only, hash-chained)"]
    end
    subgraph Oracle["Omnibus Oracle: knowledge plane"]
        CON["Source connectors<br/>(webhooks, delta, reconcile)"]
        BUS["Event bus"]
        LZ[("Landing zone<br/>raw, immutable")]
        NORM["Normalize, resolve,<br/>graph writer"]
        ENR["Enrichment workers<br/>(AST, embeddings,<br/>LLM extraction, similarity)"]
        KG[("Knowledge store<br/>Neo4j + vector index")]
        QS["Knowledge query service<br/>(templates, GraphRAG, ACL trimming)"]
    end
    subgraph ALMer["ALMer: agent plane"]
        RT["Agent runtime<br/>(BaseAgent pipelines;<br/>workflow engine for chains)"]
        PKG["Agent packages<br/>(workflow, prompts, tools, evals)"]
        CK[("Operational DB<br/>PostgreSQL: checkpoints, actions, approvals")]
    end
    subgraph Shared["Shared services"]
        OBS["OpenTelemetry to Azure Monitor"]
        EVAL["Eval service + datasets"]
        KV["Key Vault + managed identities"]
        MG["Model gateway<br/>(APIM to Azure OpenAI / Foundry)"]
    end
    MCPO --> QS
    MCPS --> GW
    A2A --> RT
    API --> GW & QS & APR
    RT --> PKG
    RT --> QS
    RT -->|"propose action"| GW
    RT --> MG
    RT --> CK
    GW --> REG & PDP & PIP & APR & EXE & LED
    PIP --> QS
    CON --> BUS --> LZ --> NORM --> KG
    BUS --> ENR --> KG
    QS --> KG
    EXE -->|"OBO / agent identity"| SoR["Systems of record"]
    CON -->|"read"| SoR
```

| Container | Responsibility | Notes |
|---|---|---|
| **Action Gateway (PEP)** | Authenticate actor and subject; validate the request against its action contract; write `requested`; gather facts; call the PDP; enforce obligations (approval, labels, limits); dispatch to adapters; write `decided` and `executed` | The only path to write adapters. Stateless; action state lives in PostgreSQL. |
| **Action and agent registry** | Versioned action contracts; agent records (identity, owner, allowed actions, max tier, status/kill switch); policy-set ownership | Source of truth for OPA `data`; metadata synced to Agent 365 |
| **Policy engine (PDP)** | OPA evaluating signed bundles (baseline, domain and program policy sets) | Sidecar for low latency; decision logs to SIEM |
| **Facts service (PIP)** | Resolves the facts a contract requires (release state, open findings, ownership, permissions) with provenance and freshness | Reads Oracle first; can call authoritative APIs for high-stakes facts |
| **Approval service** | Creates approvals with preview, separation of duties, expiry and delegation; channels: Teams adaptive cards, ADO approvals, console | Resumes pending actions |
| **Execution adapters** | Typed, idempotent calls to ADO, SharePoint, ITSM; compensation where supported | Hold no standing secrets; obtain OBO or agent tokens per call |
| **Audit ledger** | Append-only, hash-chained events; encrypted evidence blobs (prompts, outputs); SIEM export | [ADR-005](adr/ADR-005-audit-ledger.md) |
| **Connectors / bus / landing zone** | Capture source changes (webhooks, delta queries, reconciliation) into immutable raw storage | [08](08-knowledge-graph-automation.md) |
| **Normalize / resolve / writer** | Canonical model, identity resolution, idempotent graph upserts with provenance and ACLs | Schema-as-code |
| **Enrichment workers** | Code AST, embeddings, schema-guided LLM extraction, similarity edges, derived metrics | Budgeted; quality-gated |
| **Knowledge query service** | Named, versioned query templates; hybrid GraphRAG; mandatory security trimming | Backs the Oracle MCP server, GraphQL and the PIP |
| **Agent runtime** | Runs ALMer agents as deterministic pipelines (plan in code, at most one LLM call per step) with budgets, timeouts and tracing; exposes each agent as an MCP tool; runs multi-step chains on a workflow engine | BaseAgent; LangGraph or Microsoft Agent Framework workflows for chains ([ADR-002](adr/ADR-002-agent-orchestration-framework.md)) |
| **Model gateway** | Model profiles, quotas, content filters, regional routing | APIM AI Gateway in front of Azure OpenAI / Foundry |

## 6. Key flows

### F1: an ALMer agent proposes a governed action

```mermaid
sequenceDiagram
    autonumber
    actor User
    participant Agent as ALMer agent (BaseAgent)
    participant GW as Action Gateway (PEP)
    participant PIP as Facts service
    participant OPA as Policy engine
    participant APR as Approval service
    participant LED as Audit ledger
    participant EXE as ADO adapter
    participant ADO as Azure DevOps

    User->>Agent: Request (Entra token)
    Agent->>Agent: Retrieve context (Oracle), reason (LLM), validate structured output
    Agent->>GW: ActionRequest(action id, params, evidence refs, idempotency key)
    GW->>GW: Authenticate actor + subject from tokens, validate params against contract
    GW->>LED: append action.requested
    GW->>PIP: Resolve facts required by the contract
    PIP-->>GW: Facts (value, source, as_of)
    GW->>OPA: Decide(input assembled by PEP)
    OPA-->>GW: allow + obligations (approval, labels, limits)
    GW->>LED: append action.decided
    alt approval required
        GW->>APR: Create approval (preview, SoD, expiry)
        APR-->>User: Teams card / ADO approval with evidence and preview
        User->>APR: Approve
        APR->>LED: append approval.granted
        APR->>GW: Resume
    end
    GW->>EXE: Execute (idempotency key)
    EXE->>ADO: REST call with OBO token (user-delegated)
    ADO-->>EXE: Result
    EXE-->>GW: Outcome
    GW->>LED: append action.executed
    GW-->>Agent: Result + audit id
```

### F2: an external agent (Copilot Studio, Foundry, IDE) calls a Sentinel MCP tool

```mermaid
sequenceDiagram
    autonumber
    participant CS as Copilot Studio agent
    participant APIM as APIM AI Gateway
    participant SM as Sentinel MCP server
    participant GW as Action Gateway
    CS->>APIM: tools/call ado_create_work_item (OAuth token: user + agent)
    APIM->>APIM: Validate token, RBAC, rate limit, content safety
    APIM->>SM: Forward request
    SM->>GW: ActionRequest (actor = registered agent identity, subject = user)
    GW-->>SM: pending_approval (approval_id, approval_url)
    SM-->>CS: Tool result: pending approval + link
    Note over CS,GW: Same pipeline as F1. Approval completes asynchronously; client polls or is notified.
```

### F3: knowledge query with security trimming

```mermaid
sequenceDiagram
    autonumber
    participant Client as Agent (any platform)
    participant MO as Oracle MCP server
    participant QS as Query service
    participant KG as Knowledge store
    Client->>MO: tools/call trace_requirement(work_item_id) with user token
    MO->>QS: Run template "traceability@3" (principal = user + groups)
    QS->>QS: Validate params, inject ACL predicates, apply row/byte limits
    QS->>KG: Parameterized Cypher (read-only)
    KG-->>QS: Rows
    QS-->>MO: Shaped result + citations (URIs, source links, as_of)
    MO-->>Client: Structured content
```

### F4: incremental ingestion from an ADO service hook

```mermaid
sequenceDiagram
    autonumber
    participant ADO as Azure DevOps
    participant CON as ADO connector
    participant BUS as Event bus
    participant LZ as Landing zone
    participant W as Normalizer + graph writer
    participant ENR as Enrichment
    ADO->>CON: Service hook (workitem.updated)
    CON->>CON: Verify signature, fetch full revision via REST
    CON->>LZ: Store raw payload + metadata
    CON->>BUS: Publish source.changed (CloudEvent)
    BUS->>W: Consume, normalize, resolve identities
    W->>W: Idempotent MERGE with provenance, ACL, valid-time
    W->>BUS: Publish graph.changed
    BUS->>ENR: Re-embed text, refresh similarity edges, recompute metrics
```

### F5: A2A delegation to an ALMer agent

A Foundry or Copilot Studio agent discovers the ALMer *Test Case Constructor* through its Agent Card and sends an A2A task. The A2A endpoint authenticates the calling agent (Entra Agent ID) and the user context, then runs the agent's BaseAgent pipeline, streams task status and returns artifacts. Any side effects go through F1. Detail: [07 §6](07-interoperability-mcp-a2a.md#6-a2a-almer-agents-as-peers).

## 7. Action lifecycle

```mermaid
stateDiagram-v2
    [*] --> Requested
    Requested --> Invalid: contract or schema violation
    Requested --> Decided: policy evaluated
    Decided --> Denied: allow = false
    Decided --> PendingApproval: obligation require_approval
    Decided --> Executing: allowed, no approval needed
    PendingApproval --> Executing: approved
    PendingApproval --> Rejected: rejected
    PendingApproval --> Expired: timeout
    Executing --> Succeeded
    Executing --> Failed
    Failed --> Executing: retry (idempotent, bounded)
    Succeeded --> Compensated: rollback requested
    Invalid --> [*]
    Denied --> [*]
    Rejected --> [*]
    Expired --> [*]
    Failed --> [*]
    Succeeded --> [*]
    Compensated --> [*]
```

Every transition emits a ledger event. `Executing` cannot be entered unless a `decided` event with `allow = true` (and, where required, `approval.granted`) is durably recorded.

## 8. Identity and trust (summary)

- **Users:** Entra ID (OIDC), conditional access, app roles.
- **Agents:** Entra Agent ID for registered agents; managed identities for Omnibus services. A self-declared `agent_name` is never trusted.
- **Delegation:** OAuth 2.0 On-Behalf-Of to ADO and Microsoft Graph, so writes run with the user's permissions. Agent-identity writes only for explicitly autonomous, low-tier contracts.
- **Tokens:** audience-restricted per hop; no token passthrough across MCP boundaries; short-lived.
- **Authorization:** coarse RBAC via app roles and groups; fine-grained ABAC in OPA; security trimming of knowledge by source ACLs.

Detail: [05](05-security-architecture-and-threat-model.md), [ADR-006](adr/ADR-006-identity-and-delegation.md).

## 9. Data architecture

| Store | Data | Owner | Classification | Retention (*planning assumption*) |
|---|---|---|---|---|
| Neo4j (knowledge store) | SDLC and operations entities, relationships, embeddings, provenance, ACLs | Omnibus Oracle | Internal / Confidential (per source label) | Mirrors source; tombstones honoured within 24 h |
| Landing zone (ADLS Gen2 / Blob) | Raw source payloads for replay | Omnibus Oracle | As source | 90 days rolling, plus snapshots per schema migration |
| PostgreSQL (operational) | Action requests, approvals, registry, workflow checkpoints (multi-step chains only) | Omnibus Sentinel / ALMer | Confidential | Actions 2 years; checkpoints 30 days after completion |
| Audit ledger (PostgreSQL, hash-chained) | Ledger events, hashes, pointers to evidence | Omnibus Sentinel | Confidential | Per records policy (e.g., 7 years for regulated programs) |
| Evidence store (immutable Blob, WORM) | Encrypted prompts, model outputs, previews, approval snapshots | Omnibus Sentinel | Confidential / Restricted | As ledger; legal hold capable |
| Microsoft Sentinel (SIEM) | Security-relevant ledger and decision events | SOC | Confidential | SOC policy |
| Key Vault | Keys, certificates, any residual secrets | Platform | Secret | n/a |

The knowledge graph stores no audit evidence. It may hold a pointer from an artifact to its producing run (`(:Artifact)-[:PRODUCED_BY]->(:AgentRun {ledger_ref})`).

## 10. Deployment architecture

```mermaid
flowchart TB
    subgraph Azure["Azure landing zone per environment (via Odysseus Terraform modules)"]
        subgraph VNet["Private VNet"]
            APIM["APIM (internal mode / AI Gateway)"]
            subgraph Compute["Container Apps environment or AKS (per CoE standard)"]
                S1["sentinel-gateway + OPA sidecar"]
                S2["sentinel-approvals, adapters"]
                O1["oracle-query + MCP"]
                O2["oracle-ingest workers"]
                A1["almer-runtime + A2A"]
            end
            PG[("PostgreSQL Flexible Server")]
            SB["Service Bus / Event Grid"]
            ST[("Storage: landing zone + immutable evidence")]
            NEO[("Neo4j: Aura via private endpoint<br/>or Enterprise on AKS")]
            KV["Key Vault"]
        end
        MON["Application Insights + Log Analytics"]
        AOAI["Azure OpenAI / Foundry (private endpoint)"]
    end
    APIM --> Compute
    Compute --> PG & SB & ST & NEO & KV & AOAI
    Compute --> MON
```

- **Environments:** dev, test, prod (plus an isolated `demo` with synthetic data only). Promotion via pipelines with change records for prod.
- **Tenancy:** a *program* is the tenancy unit. Knowledge is partitioned by program and ACL; policy sets, budgets and agent enablement are per program. A dedicated knowledge store per program only where data-segregation rules require it.
- **Networking:** all data services on private endpoints; egress allow-listed (systems of record, model endpoints); no public database ports.
- **Supply chain:** images built in CI, scanned, signed, pulled by digest from ACR.

## 11. Non-functional requirements (*planning assumptions* for board confirmation)

| Attribute | Target |
|---|---|
| PEP decision latency (no approval) | p95 ≤ 150 ms including cached facts; OPA evaluation ≤ 10 ms |
| Sentinel availability | 99.9% monthly; degraded mode = deny/queue, never allow |
| Evidence durability | 100% of executions preceded by a durable `decided` event; ledger RPO = 0 |
| Knowledge freshness | ADO events p95 ≤ 5 min; documents ≤ 60 min; nightly reconciliation |
| Oracle query latency | p95 ≤ 500 ms for templated traversals |
| Recovery | RTO ≤ 4 h; knowledge store rebuildable from the landing zone |
| Scale (2027) | 30 programs, 3k users, 200 agents, 100k governed actions per month |
| Security | No standing write credentials outside Sentinel adapters; 100% of endpoints authenticated |
| Cost | Token budgets per program and per agent; alerts at 80% |

## 12. Extensibility model

New technology arrives as a **plugin of a known type**, never as a change to the core:

| Extension point | Contract | Conformance |
|---|---|---|
| Source connector (new system to ingest) | Connector SDK: `full_sync`, `incremental_sync(cursor)`, `handle_webhook`, emits canonical CloudEvents | Fixture-based tests; idempotency and replay tests |
| Action adapter (new system to act on) | Action contract (YAML + JSON Schema) plus adapter interface `execute`, `compensate`, `dry_run` | Contract tests; policy tests for the new action family |
| Policy set (new owner or program) | OPA bundle with tests and an owner in CODEOWNERS | `opa test --coverage` threshold, Regal lint |
| Agent package (new ALMer agent) | `manifest.yaml` plus graph plus prompts plus eval suite | Eval gates; allowed actions ⊆ registry grant |
| Protocol adapter (next agent protocol) | Edge adapter mapping to domain ports | Protocol conformance suite |
| Model (new provider or version) | Model profile in the gateway | Eval regression before switching the profile |

## 13. Technology summary

| Concern | Choice | ADR |
|---|---|---|
| Positioning | Trust and context layer, not an agent builder | [ADR-001](adr/ADR-001-positioning-governance-and-context-layer.md) |
| Agent workflows | Deterministic BaseAgent pipelines; workflow engine (LangGraph or Microsoft Agent Framework) only for multi-step chains; no LangChain chains | [ADR-002](adr/ADR-002-agent-orchestration-framework.md) |
| Enforcement | Fail-closed PEP, authoritative facts | [ADR-003](adr/ADR-003-fail-closed-pep-and-authoritative-facts.md) |
| Policy | OPA / Rego bundles | [ADR-004](adr/ADR-004-policy-engine-opa.md) |
| Audit | Append-only hash-chained ledger plus WORM evidence plus SIEM | [ADR-005](adr/ADR-005-audit-ledger.md) |
| Identity | Entra ID, Agent ID, OBO; no PATs | [ADR-006](adr/ADR-006-identity-and-delegation.md) |
| Interfaces | MCP primary, A2A for agent peers, GraphQL for UI | [ADR-007](adr/ADR-007-mcp-and-a2a-interfaces.md) |
| Knowledge store | Neo4j (Enterprise/Aura) with in-graph vector index | [ADR-008](adr/ADR-008-knowledge-store.md) |
| Ingestion | Event-driven plus reconciliation plus landing zone | [ADR-009](adr/ADR-009-event-driven-ingestion.md) |
| Observability and evals | OpenTelemetry GenAI conventions; Azure Monitor; eval gates | [ADR-010](adr/ADR-010-observability-and-evals.md) |
| Models | Approved Azure endpoints via gateway only | [ADR-011](adr/ADR-011-model-access-via-gateway.md) |
| Hosting and IaC | Container Apps or AKS per CoE standard; Terraform via Odysseus | [ADR-012](adr/ADR-012-hosting-and-iac.md) |
| Language | Python (FastAPI) for services and agents; .NET permitted for adapters if the owning team prefers | Open question Q2 |

## 14. Migration from the POC (strangler approach)

| POC element | v2 destination | Approach |
|---|---|---|
| `ActionDispatcher` + `PolicyService` | Action Gateway + PDP + PIP | Wrap behind the new `ActionRequest` interface; enforce fail-closed first; move ADO calls into adapters |
| `ActionType` enum | Versioned action contracts | Map `CREATE_WORK_ITEM` and `CREATE_BUG` → `ado.workitem.create@1`; `ADD_PR_COMMENT` → `ado.pr.comment@1`; `STORE_*` → `omnibus.artifact.store@1` |
| `BaseAgent` subclasses | Hardened BaseAgent packages, also exposed as MCP tools | Keep the pattern; add budgets, timeouts, tracing and structured outputs; Cypher queries become Oracle query templates; prompts become versioned assets with evals |
| `DynamicAgent` + sub-agent DAG | Retired | Custom agents are built in Copilot Studio/Foundry and governed via Sentinel tools |
| `AgentExecution` nodes | Audit ledger + evidence store | Dual-write during transition, then remove from the KG |
| Seed Cypher + CSVs | Test fixtures for a synthetic "LIMS-Demo" program | Production data only via connectors |
| GraphQL API | Retained for UI and reporting, authenticated | Add `flow`, `release` and `search` only if the console needs them |
| React UI | Omnibus app: showcase, power users, governance console | Keep; add an approvals inbox and metrics; add embedded entry points (ADO, Teams, IDE) alongside |

## 15. Open questions for the Architecture Office

| # | Question | Proposed answer |
|---|---|---|
| Q1 | Hosting standard: Container Apps or AKS? Who owns the Odysseus modules? | Follow the CoE standard; Container Apps if none |
| Q2 | Long-term owning team and language (Python vs .NET) for Sentinel | Python for 2027; revisit at platform handover |
| Q3 | Neo4j licensing (Aura vs Enterprise) vs alternatives | Aura with private endpoint; see [ADR-008](adr/ADR-008-knowledge-store.md) |
| Q4 | Approval channel of record: Teams, ADO approvals or ITSM change | Teams for T2/T3, ITSM change for T4 |
| Q5 | Division of responsibility with APIM AI Gateway and Agent 365 | APIM: transport, RBAC, quotas, content safety. Agent 365: inventory. Omnibus Sentinel: semantic action policy and evidence. |
| Q6 | Data segregation rules for client-specific programs | Logical partition by default; dedicated store where mandated |
