# 08 — Knowledge Graph Automation (Omnibus Oracle v2)

**Status:** Draft · **Date:** 26 Nov 2026 · **Audience:** engineering, Architecture Office, source-system owners (IT Tools, DevOps, ITSM), Data Privacy

## 1. Problem and goals

The POC graph is a ~4,000-line hand-written Cypher seed ([`002_seed_data.cypher`](../../neo4j/seed/002_seed_data.cypher)), synthetic telemetry ([`generate_flow_metrics.py`](../poc_test_data/generate_flow_metrics.py)), and embeddings produced by hand-run scripts. It demonstrates the *shape* of institutional knowledge, but it is stale the moment it is written and unknown to anyone outside the demo.

**Goal:** a knowledge graph that builds and maintains itself from the systems where work happens. It must be:

1. **Continuous:** changes appear within minutes (events), with nightly reconciliation to catch anything missed.
2. **Permission-aware:** nobody sees through Omnibus what they cannot see in the source.
3. **Provenance-rich:** every node and edge says where it came from, when, how and with what confidence.
4. **Temporal:** we can answer "what was true when this decision was made?".
5. **Measured:** freshness, completeness and link precision are tracked like any SLO.
6. **Cheap where possible:** deterministic mapping first; LLMs only where text must be understood.

**Scope of "institutional knowledge":** the delivery and operations estate of the IT organization: requirements, designs, decisions, code, tests, pipelines, releases, findings, runtime behaviour, incidents, runbooks, and ownership. General corporate knowledge (HR, finance, policies) is better served by M365 Copilot and enterprise search; Omnibus Oracle *links to* it and does not ingest it. LIMS operational data (samples, results, patient or client data) is out of scope ([05 §6](05-security-architecture-and-threat-model.md#6-data-protection)).

## 2. Design principles

1. **Structured first.** If an API gives a relationship (work item → PR), map it deterministically. Never ask an LLM to infer what a system already knows.
2. **Events plus reconciliation.** Webhooks and delta queries for freshness; scheduled reconciliation for correctness.
3. **Raw before refined.** Land raw payloads immutably, so the graph can be rebuilt or re-derived after schema or model changes.
4. **Idempotent upserts keyed by canonical URIs.**
5. **Provenance and ACLs on every write**; derived data inherits the *most restrictive* ACL of its inputs.
6. **Schema as code.** One ontology definition generates constraints, models, GraphQL types and MCP schemas.
7. **Human curation where uncertain.** Low-confidence extractions go to a review queue, not into the graph as fact.
8. **Fix gaps at the source.** Many graph gaps are process gaps. An ADO branch policy requiring linked work items beats any inference.

## 3. What goes where

| Kind of knowledge | Where it lives | Why |
|---|---|---|
| Entities and relationships across systems (traceability, ownership, impact, runtime ↔ code) | **Knowledge graph** | Multi-hop questions, explainable paths |
| Passages of documents for semantic recall | Graph (`DocumentSection` with embeddings) and/or the organization's search index | Graph links sections to entities; a search index may serve large document corpora |
| Raw source payloads | Landing zone | Replay, audit of ingestion, re-derivation |
| Audit evidence | Audit ledger and evidence store, **not** the graph | Integrity and access separation ([ADR-005](adr/ADR-005-audit-ledger.md)) |
| Systems of record content | Stays in source systems | Omnibus is a "system of understanding", not of record |

## 4. Source inventory

| Source | Entities and relations | Change capture | Extraction | Freshness target | Phase |
|---|---|---|---|---|---|
| ADO Boards | WorkItem, Bug, Iteration, AreaPath; parent/child, related, tested-by; state history | Service hooks (`workitem.created/updated`) plus WIQL reconciliation by `ChangedDate` | Deterministic | ≤ 5 min | K1 |
| ADO Repos | Repository, Commit, PullRequest, Branch; reviewers; linked work items | Service hooks (`git.push`, `git.pullrequest.*`) plus REST | Deterministic | ≤ 5 min | K1 |
| Source code | File, Class, Method, DbTable access, CALLS, Commit-MODIFIES-Method | On merge to main: changed files only | AST (tree-sitter; Roslyn for deep C#) | ≤ 30 min after merge | K1 |
| ADO Test Plans | TestPlan, TestSuite, TestCase, results; VALIDATES links | Service hooks / REST | Deterministic | ≤ 1 h | K1 |
| Entra ID, CODEOWNERS | Team, Group, ownership, ACL groups | Graph delta; repo files | Deterministic | Daily | K1 |
| SharePoint / ADO Wiki | Document, DocumentSection; mentions of work items, components, decisions | Microsoft Graph delta queries plus change notifications; wiki via Git | Document Intelligence → sections → explicit-ID regex → schema-guided LLM extraction | ≤ 60 min | K2 |
| SonarQube, Trivy (SARIF), SBOM (CycloneDX), Qualys, Wiz | SecurityFinding, Vulnerability (CVE), Package; affects File, Method, Image | Webhooks; pipeline artifacts; APIs | Deterministic plus location mapping | Per scan | K3 |
| ADO Pipelines, JFrog, Octopus | Pipeline, Run, Artifact, Release, Deployment, Environment | Service hooks; webhooks/subscriptions | Deterministic | ≤ 15 min | K3 |
| OpenTelemetry traces / APM | Operation, Flow (span-path signature), FlowMetric, ExceptionType; Flow-CONTAINS-Method | Streaming or hourly aggregation | Deterministic aggregation; `code.*` span attributes → Method | Hourly | K4 |
| Logs (ELK) | Error signatures, ExceptionType | Scheduled queries | Template mining (e.g., Drain3) | Hourly | K4 |
| BMC Helix / ServiceNow | Incident, Problem, Change, ConfigItem | Webhooks / APIs | Deterministic plus embedding similarity | ≤ 15 min | K4 |
| ADRs and decision records in repos | Decision; links to components and work items | Git | Deterministic (front-matter) plus light extraction | ≤ 30 min | K5 |
| Teams meeting transcripts (opt-in, after privacy review) | Decision, ActionItem → candidate work items | Graph API with consent | LLM extraction → human review | Daily | K5 |

## 5. Pipeline architecture

```mermaid
flowchart LR
    subgraph Sources
        ADO["Azure DevOps<br/>service hooks + REST"]
        SP["SharePoint / Wiki<br/>Graph delta + notifications"]
        SEC["SonarQube, SARIF, SBOM,<br/>Qualys, Wiz"]
        REL["Pipelines, JFrog, Octopus"]
        OPS["OTel traces, logs"]
        ITSM["BMC Helix / ServiceNow"]
    end
    Sources --> C["Connectors<br/>(full, incremental, webhook)"]
    C --> B["Event bus<br/>(Service Bus / Event Grid)"]
    B --> L[("Landing zone<br/>raw + metadata")]
    L --> N["Normalize to<br/>canonical model"]
    N --> R["Resolve identities<br/>(URIs, entity resolution)"]
    R --> W["Graph writer<br/>(idempotent MERGE,<br/>provenance, ACL)"]
    W --> KG[("Neo4j")]
    KG --> E["Enrichment<br/>AST, embeddings,<br/>LLM extraction, similarity,<br/>metrics"]
    E --> W
    W --> Q["Quality gates<br/>(constraints, freshness,<br/>link precision)"]
    Q --> D["KG quality dashboard<br/>+ curation queue"]
```

| Stage | Responsibility | Key properties |
|---|---|---|
| Connector | Authenticate (read-only identity), fetch, verify webhook signatures, emit `source.changed` CloudEvents | Cursor or watermark per source; rate-limit aware; resumable |
| Landing zone | Store raw payload plus metadata (source, id, version/etag, fetched_at, ACL snapshot) | Immutable, 90-day rolling, replayable |
| Normalize | Map to canonical model (generated from schema) | Pure functions, unit-tested with fixtures |
| Resolve | Assign canonical URIs; resolve references; entity resolution for fuzzy entities | Deterministic first, then probabilistic |
| Graph writer | Idempotent `MERGE` on `uri`; set provenance and ACL; maintain valid-time | Batched transactions; constraint violations → dead-letter queue |
| Enrichment | AST parsing, embeddings, similarity edges, LLM extraction, derived metrics | Budgeted; triggered by `graph.changed`; skip unchanged content via hashes |
| Quality gates | Constraint checks, freshness, completeness, sampled precision | Feeds dashboard and alerts |

## 6. Canonical identity

Every entity gets a URI that is stable, source-derived and human-debuggable:

```text
kg://ado/{org}/{project}/workitem/{id}
kg://git/{org}/{repo}/commit/{sha}
kg://git/{org}/{repo}/pr/{id}
kg://code/{repo}/{path}#{Namespace.Class.Method(ParamTypes)}
kg://sp/{site-id}/{drive-item-id}#sec/{heading-path}
kg://sonar/{project}/issue/{key}
kg://otel/{service}/flow/{signature-hash}
kg://itsm/{system}/incident/{number}
```

URIs make upserts idempotent, make entity resolution explicit (`SAME_AS` between URIs), and give every citation a resolvable target.

## 7. Ontology as code

The node catalogue in [`05-knowledge-graph.md`](../05-knowledge-graph.md) is the seed for ontology v1. It is unified with the code: for example, `SecurityIssue` in the docs and `SecurityFinding` in the code become `SecurityFinding`. v1 extends it with `Component`/`Service`, `Team`, `Group` (ACL), `Decision`, `Package`, `Vulnerability`, `ConfigItem`, `Deployment` and `Operation`.

```yaml
# schema/ontology.yaml (excerpt)
version: 1.2.0
provenance_required: [source_system, source_id, source_url, observed_at, ingested_at, extractor, confidence, schema_version, acl]
nodes:
  WorkItem:
    key: uri
    source_systems: [ado]
    properties:
      title: {type: string, required: true}
      work_item_type: {type: string}
      state: {type: string}
      acceptance_criteria: {type: string}
    embed: {fields: [title, description, acceptance_criteria], model_profile: embedding-standard}
    acl: inherit_from_source
  DocumentSection:
    key: uri
    properties:
      title: {type: string}
      content: {type: string, max_length: 8000}
    embed: {fields: [title, content], model_profile: embedding-standard}
    acl: inherit_from_source
relationships:
  ASSOCIATED_WITH: {from: [WorkItem, Bug], to: [PullRequest], cardinality: many_to_many}
  MODIFIES: {from: [Commit], to: [File, Method]}
  REFERENCES:
    from: [WorkItem, Bug, Incident]
    to: [DocumentSection]
    derived: true
    properties: {score: float, method: string, model: string, computed_at: datetime}
```

Generators produce: Neo4j constraints and indexes (uniqueness on `uri`, vector indexes), Pydantic models for the pipeline, GraphQL types, and MCP output schemas. Schema changes are versioned migrations; a breaking change triggers a replay from the landing zone.

## 8. Extraction methods by data type

### 8.1 Structured systems (deterministic)

Mappers per source, unit-tested with recorded fixtures. Examples for ADO:

- Hierarchy links → `PARENT_OF`; tested-by links → `TESTED_BY`.
- Artifact links to commits and PRs → `ASSOCIATED_WITH`.
- Revision history → state transitions with valid-time.
- PR work-item refs and commit diffs → changed files with line ranges.

No LLM is involved.

### 8.2 Source code (AST)

- On merge to main, parse only changed files: tree-sitter for breadth (C#, TypeScript, Python, SQL), Roslyn where deep C# semantics (symbol resolution, call graph) are needed.
- Method identity is its fully qualified signature URI. Renames are tracked via Git rename detection.
- `Commit-MODIFIES->Method` is derived by intersecting diff hunks with method line ranges at that commit.
- `ACCESSES->DbTable` from ORM mappings and SQL patterns; `CALLS` from the call graph.

### 8.3 Runtime behaviour (replaces the synthetic CSVs)

- From OpenTelemetry traces (Application Insights, Tempo or Elastic APM), compute a **flow signature**: the normalized, ordered span-name path for a root operation. Hash it into a `Flow` node.
- Aggregate calls, errors and latency per window into `FlowMetric`.
- Map spans to code via `code.*` span attributes, giving `Flow-CONTAINS->Method`.
- Exceptions come from `exception.type`. Fragility, criticality and risk scores keep the POC definitions.
- Only span names, counts and exception types are stored, never span attributes that may carry business data.

### 8.4 Documents (SharePoint, wiki)

1. Microsoft Graph delta queries and change notifications identify changed files.
2. Azure AI Document Intelligence (layout) converts them to structured Markdown with headings and tables.
3. Chunk by heading hierarchy into `DocumentSection` nodes (URI includes the heading path); keep tables intact.
4. Embed sections (approved model, §11).
5. **Explicit references first:** regex and dictionary matches for work item IDs, bug IDs, component names and service names give high-confidence edges.
6. **Schema-guided LLM extraction second:** only for implicit relations (a section *describes* a component or flow, *records* a decision). The allowed labels and relationship types come from the ontology. Output is JSON-Schema-constrained, with temperature 0 and the section URI as provenance.
7. Entity resolution against canonical entities (§10). Auto-accept above a calibrated threshold; send the middle band to the curation queue.

### 8.5 Conversations (opt-in, K5)

Teams transcripts are personal data. Ingest only after Data Privacy approval and with explicit opt-in per team. Extract `Decision` and `ActionItem` with links to the source meeting and keep them, not full transcripts. Candidate work items go through the Work Item Constructor and Sentinel, with human review.

### 8.6 Agent outputs

Agent artifacts are written back as `Artifact` nodes with `ai_generated: true`, `status: draft|accepted|rejected` and a `ledger_ref`. **They are never ground truth.** When a draft is accepted it lives in the system of record (e.g., ADO), and the graph re-ingests it from there with normal provenance.

## 9. Provenance and the temporal model

Every node and relationship carries:

| Property | Meaning |
|---|---|
| `source_system`, `source_id`, `source_url`, `source_version` | Where it came from (with etag or revision) |
| `observed_at` | When it became true in the source (valid time) |
| `ingested_at` | When Omnibus learned it (transaction time) |
| `extractor` | e.g., `connector:ado@1.4.2`, `llm:<deployment>@<version>`, `human:<object-id-hash>` |
| `confidence` | 1.0 for deterministic; calibrated score for derived or extracted |
| `schema_version`, `acl`, `sensitivity`, `program` | Governance |
| `valid_from`, `valid_to` (relationships that change) | e.g., work item in iteration |
| `deleted_at` | Tombstone; purged after the retention window |

When the Sentinel facts service resolves facts, it records the graph **watermark** (latest `ingested_at` it read). An auditor can then reconstruct what the system knew at decision time.

## 10. Entity resolution

Typical targets: the same component named differently in documents, code namespaces, CMDB configuration items, ADO area paths and pipelines; services across environments; people across systems (by Entra object ID).

1. Deterministic keys (IDs, URIs, CMDB keys).
2. Blocking on normalized names and tokens.
3. Matching on string similarity, embedding similarity and neighbourhood overlap (shared repos, owners, pipelines).
4. Clustering, then `SAME_AS {score, method, decided_by}` edges. There are no destructive merges in v1, so decisions are reversible.
5. Calibrated thresholds: auto-accept, review band, reject. Starting points, tuned on labelled pairs: ≥ 0.9 auto, 0.7–0.9 review.
6. A curated alias table owned by program SMEs feeds back as deterministic keys.

Probabilistic linkage libraries (e.g., Splink) or the entity resolver in the `neo4j-graphrag` package are options; the decision is taken in the K2 LLD.

## 11. Embeddings and similarity edges

- **Approved embedding model via the model gateway** replaces `all-MiniLM-L6-v2` downloaded from a public hub. Store `embedding_model`, `embedding_version` and `embedded_at` on each node.
- **Neo4j native vector indexes** per embedded label. The POC computes cosine similarity in Python over arrays with no index.
- **Re-embed** when the content hash changes, or migrate in the background with a dual index when the model changes.
- **Similarity edges** (`REFERENCES`, `SIMILAR_TO`) are computed incrementally: on node change, query top-k from the vector index and write edges with `score`, `model` and `computed_at`. Remove stale edges when either end changes. Thresholds come from labelled pairs; the POC's 0.4 cut-off is not calibrated.

## 12. Security: permissions, labels and deletion

| Source | ACL captured from | Stored as |
|---|---|---|
| ADO | Project, area-path and repo permissions (security namespaces), resolved to Entra groups where possible | `acl: [group object ids]` |
| SharePoint | Item permissions and sensitivity labels via Microsoft Graph | `acl`, `sensitivity` |
| Scanners | Project-level access mapped to the owning repo's ACL | `acl` |
| ITSM | Assignment groups; restricted-incident flags | `acl`, `sensitivity` |

- **Trimming at query time** ([04 §6](04-lld-approach-and-contracts.md#6-knowledge-query-template-lld)): a missing ACL means invisible.
- **Derived data** (sections, embeddings, similarity edges, extracted entities) inherits the intersection of its inputs' ACLs.
- **Sensitivity labels gate model use:** policy decides whether labelled content may be sent to a model at all.
- **Program partitioning:** a `program` property by default; separate databases where segregation is mandated (a Neo4j Enterprise/Aura capability).
- **Deletion:** propagated within 24 hours (tombstone, then purge).
- **Personal data:** person nodes keyed by Entra object ID; display names resolved at render time, not stored.

## 13. Quality and evaluation of the graph

| Metric | Definition | Pilot target |
|---|---|---|
| Freshness lag | p95 of (ingested_at − observed_at) per source | ADO ≤ 5 min; documents ≤ 60 min |
| Completeness | Share of source records present after reconciliation | ≥ 99.5% |
| ACL coverage | Nodes with a non-empty ACL | 100% (others are invisible by design) |
| Schema conformance | Constraint violations | 0 |
| Link precision (derived and extracted edges) | Correct share in an SME-labelled sample (≥ 200 per relationship type) | ≥ 0.9 for auto-accepted |
| Link recall | Share of SME-known links found | ≥ 0.7 initially |
| Duplicate rate | Unresolved duplicates per 1,000 entities | ≤ 5 |
| Traceability coverage | PRs linked to work items; work items with tests; methods with tests | Reported per program; these are also *process* KPIs |

**Data contracts** with source owners define required fields and linking conventions. Where possible they are enforced at the source: ADO branch policies requiring linked work items, PR templates, commit conventions. This is the cheapest quality lever.

## 14. Retrieval patterns (GraphRAG)

| Pattern | Use | Safety |
|---|---|---|
| **Templated traversals** | Traceability, impact, coverage, release context; most agent needs | Named, versioned, trimmed, limited ([04 §6](04-lld-approach-and-contracts.md#6-knowledge-query-template-lld)) |
| **Hybrid search** | Vector search seeds nodes → typed expansion (≤ 2 hops) → rerank → cite | Trimmed at every hop |
| **Global summaries** | "Which areas are most fragile?", "recurring themes in incidents" | Community detection (e.g., Leiden) plus LLM summaries stored as `Community` nodes with provenance; weekly refresh |
| **Text-to-Cypher** | Internal analysts only | Read-only role, schema-validated, `LIMIT` enforced, audited; never exposed to external agents |

## 15. Operations

- **Backfill** per program: rate-limit aware (ADO and Graph throttling), checkpointed, resumable, run off-hours.
- **Reconciliation** nightly: compare counts and watermarks per source; repair gaps.
- **Replay** from the landing zone after schema or extractor changes.
- **Dead-letter queues** with alerting; poison-message quarantine.
- **Schema migrations** as versioned scripts in CI.
- **Backup and restore** of the knowledge store; the landing zone is the rebuild source.
- **Cost control:** LLM extraction budget per program; skip unchanged content by hash; batch embeddings.

## 16. Phased plan

| Phase | Scope | Exit criteria |
|---|---|---|
| **K0 Foundation** (roadmap Phase 1) | Ontology v1 as code (from doc 05 + code); landing zone; bus; writer with provenance and ACL; dashboard skeleton; seed converted into a synthetic "LIMS-Demo" fixture | CI builds constraints, models and fixtures from the schema |
| **K1 Work and code** (Phase 2) | ADO Boards, Repos, PRs, Test Plans; Entra groups; AST for main languages; hooks plus reconciliation | Freshness and completeness targets met; ACL trimming tests pass |
| **K2 Documents** (Phase 2) | SharePoint and wiki; Document Intelligence; sections; embeddings; explicit-ID links; LLM extraction behind the curation queue | Link precision ≥ 0.9 on auto-accepted edges |
| **K3 Security and release** (Phase 4) | SonarQube, SARIF, SBOM, Qualys, Wiz; pipelines, JFrog, Octopus | Findings mapped to methods ≥ 90% where locations exist |
| **K4 Runtime and ITSM** (Phase 4) | OTel flows, log signatures, BMC/ServiceNow; similarity edges | Flows mapped to methods for instrumented services |
| **K5 Institutional memory** (Phase 5) | Decisions (ADRs, CAB, opt-in meetings); community summaries; cross-program views | SME-rated usefulness; privacy sign-off for transcripts |

## 17. What happens to the POC artifacts

| POC artifact | Fate |
|---|---|
| `neo4j/seed/002_seed_data.cypher` | Becomes the synthetic "LIMS-Demo" fixture for CI, demos and eval datasets; never production |
| `docs/poc_test_data/quick-embedder-*.py` | Replaced by the enrichment worker (approved model, vector index, Key Vault config, no hard-coded credentials or local certificate paths) |
| `generate_flow_metrics.py` and CSVs | Replaced by OTel aggregation; the generator stays for fixtures |
| `docs/05-knowledge-graph.md` | Source for ontology v1 (converted to `schema/ontology.yaml`) |
| `AgentArtifact` / `AgentExecution` nodes | `Artifact` nodes with `ledger_ref`; execution evidence moves to the audit ledger |

## 18. Tooling choices

| Need | Recommendation | Alternatives / notes |
|---|---|---|
| Graph store | Neo4j Enterprise/Aura ([ADR-008](adr/ADR-008-knowledge-store.md)) | PostgreSQL + Apache AGE if licensing blocks Neo4j |
| Ingestion runtime | Event-driven workers on Container Apps/AKS; Container Apps Jobs or CronJobs for backfill and reconciliation ([ADR-009](adr/ADR-009-event-driven-ingestion.md)) | A workflow platform only if CoE already runs one |
| Document parsing | Azure AI Document Intelligence (layout) | Unstructured.io, Docling |
| LLM extraction | `neo4j-graphrag` knowledge-graph pipeline (schema-guided extraction, entity resolution) or a thin in-house extractor with structured outputs | Avoid adopting LangChain only for `LLMGraphTransformer` |
| Code parsing | tree-sitter; Roslyn for C# depth | — |
| Log templates | Drain3 | — |
| Entity resolution | Deterministic keys plus a probabilistic matcher (e.g., Splink) | `neo4j-graphrag` resolvers |
| Community detection | Neo4j Graph Data Science (check licence) | igraph / networkx offline |
| Temporal agent memory | Not in 2027 scope | Graphiti-style bi-temporal memory later |

Reference: Neo4j's guide to [creating knowledge graphs from unstructured data](https://neo4j.com/developer/genai-ecosystem/importing-graph-from-unstructured-data/) (loader → extractor → writer → entity resolver).
