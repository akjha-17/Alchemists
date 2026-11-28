# 01 — Strategy & Positioning

**Status:** Draft for review · **Date:** 26 Nov 2026 · **Audience:** sponsors, Architecture Office, Technology Approval

## 1. Executive summary

- **The hackathon proved the idea, not the platform.** The three-plane concept (Oracle knowledge, ALMer agents, Sentinel governance) and the workflow-first agent design are sound. The implementation is a demo: static seeded data, no identity, a policy check that fails open, and audit records stored as mutable nodes in the knowledge graph ([02](02-current-state-assessment.md)).
- **The market moved.** Agent building, agent hosting, agent identity, agent inventory and MCP/A2A gateways are now generally available products in the Microsoft estate we already run (Copilot Studio, Foundry Agent Service, Entra Agent ID, Agent 365, API Management AI Gateway). Rebuilding any of them would be a 2024-style mistake.
- **Omnibus is still differentiated in two places.**
  1. *Knowledge-grounded governance of consequential actions.* Policy decisions use facts drawn from our delivery estate: release state, findings, ownership, program rules. The result is evidence an auditor would accept.
  2. *A continuously maintained, permission-aware SDLC and operations knowledge graph.* It links requirements, code, releases, runtime flows and incidents across tools.
- **Positioning for v2:** Omnibus is the **trust and context layer** that every agent platform in the organization plugs into through MCP and A2A. It does not compete with them. ALMer becomes a small set of evaluated reference agents.
- **Proof before scale:** replace the deck's percentage claims with a measured pilot on one LIMS program in 2027 ([06 §6](06-governance-guardrails-evals-observability.md#6-value-measurement), [09](09-roadmap-and-delivery-plan.md)).

## 2. What we set out to build (the original intent)

Sources: TIC-Novate 2.0 deep-dive deck, [idea submission](../00-idea-submission-form.md), [executive summary](../00-omnibus-almer-executive-summary.md), [enterprise vision](../99-enterprise-architecture-vision.md).

| Element | Original intent |
|---|---|
| Problem | Fragmented ALM/DevSecOps tooling; lost traceability (requirement → code → release → incident); AI agents that rebuild context on every run and act directly on systems without control |
| Omnibus Oracle | A *continuously evolving* knowledge graph spanning work items, code structure (AST), PRs, tests, pipelines, releases, documents, runtime flows and incidents, with precomputed semantic links |
| ALMer | Lifecycle agents for BA, development, QE, release and operations roles, built on a common runtime |
| Omnibus Sentinel | "Single enterprise enforcement point": canonical actions, identity and context enrichment, OPA policy evaluation, human approval, audit and SIEM export, for internal *and* external agents (Foundry, Copilot Studio, custom) |
| Design philosophy | Don't replace tools, don't replace people, don't change user behaviour; **plan in code, LLM for reasoning, Sentinel for execution** (deck slides 7–8) |
| Roadmap (deck slide 22) | Polish with GSC Architecture/InfoSec ("policy sets") → onboard one LIMS program as POC → integrate with **Odysseus** (Foundry Terraform module: Oracle as data source, Sentinel as tool) → all LIMS programs → ITSM agent suite → laboratory agent suite |

The deck's "plan in code" insight is worth keeping. The industry converged on the same conclusion: deterministic workflows for known tasks, with model autonomy only where judgment is needed.

## 3. What changed in the market (status as of Nov 2026)

| Capability | Who ships it now | Status | Implication for Omnibus |
|---|---|---|---|
| Low-code agent building with M365/ADO connectors | Microsoft Copilot Studio | GA | Don't build an agent builder. Let teams build in Copilot Studio and call Omnibus for context and governed actions. |
| Code-first agent hosting | [Foundry Agent Service](https://devblogs.microsoft.com/foundry/foundry-agent-service-ga/) (GA Mar 2026), hosted agents | GA | Host on the org platform (Odysseus) rather than a bespoke runtime |
| Agent frameworks | [Microsoft Agent Framework 1.0](https://devblogs.microsoft.com/foundry/from-local-to-production-the-complete-developer-journey-for-building-composing-and-deploying-ai-agents) (Apr 2026); [LangGraph 1.x](https://docs.langchain.com/oss/python/releases/changelog/index.html) (1.2 in May 2026) | GA | Keep the deterministic `BaseAgent` pipeline; use a workflow engine (LangGraph or Microsoft Agent Framework workflows) only for multi-step chains ([ADR-002](adr/ADR-002-agent-orchestration-framework.md)) |
| Agent identity | [Microsoft Entra Agent ID](https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id) | GA (local-agent identity in preview, Ignite 2026) | Agents get real identities; Sentinel authenticates agents instead of trusting a self-declared `agent_name` |
| Agent inventory / control plane | [Microsoft Agent 365](https://learn.microsoft.com/en-gb/microsoft-agent-365/overview) | GA (2026) | Don't build a generic registry; sync Omnibus agent metadata into Agent 365 |
| MCP/A2A gateway, tool allow-lists, content safety on tool calls | [APIM AI Gateway tier](https://techcommunity.microsoft.com/blog/integrationsonazureblog/ai-gateway-tier-of-api-management-now-in-public-preview/4540170), [APIM + Agent 365](https://learn.microsoft.com/azure/api-management/agent-365) | Preview (Jul 2026) | Put Omnibus MCP/A2A endpoints *behind* APIM; Sentinel adds semantic, fact-based policy that a gateway cannot |
| Tool/context protocol | [MCP 2026-07-28](https://blog.modelcontextprotocol.io/posts/2026-07-28/) (stateless core) | Stable, Linux Foundation (AAIF) governed | Primary interface for Oracle and Sentinel ([07](07-interoperability-mcp-a2a.md)) |
| Agent-to-agent protocol | [A2A v1.0](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year) | Stable, Linux Foundation | Expose ALMer agents as A2A agents; govern inbound delegations |
| Agentic security baseline | [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/) (Dec 2025) | Published | Basis of our threat model ([05](05-security-architecture-and-threat-model.md)) |
| Enterprise suites (Agentforce, Gemini Enterprise, Bedrock AgentCore) | Salesforce, Google, AWS | GA | Same pattern everywhere: deterministic scripting, a policy layer outside the agent, observability. This validates our design, but they govern *their* ecosystems, not our ADO/LIMS estate. |

> Re-verify this table at every phase gate. Preview items may change.

## 4. Where Omnibus is differentiated, and where it is not

**Differentiated (build these):**

1. **Knowledge-grounded action governance.** A gateway can say "agent X may call tool `create_work_item`". Only Omnibus can say "agent X may create a Bug in program P's area path, as this user, because the release it references has no open critical findings according to SonarQube as of 10:02, and a program lead approved it". Getting there requires the knowledge graph and authoritative facts as policy inputs.
2. **Cross-system SDLC and runtime traceability.** The graph links requirements, code, tests, releases, runtime flows and incidents across ADO, SharePoint, scanners, release tooling, APM and ITSM, which no single vendor connector does. The code-to-runtime correlation (AST methods ↔ production flows ↔ incidents) is genuinely novel.
3. **Regulated-change evidence.** An append-only chain links AI proposal → policy decision → human approval → executed change → artifact. This matters wherever LIMS programs run under quality and regulatory controls.
4. **Vendor neutrality.** The same enforcement and context are available to Copilot Studio, Foundry, IDE agents and future platforms.

**No longer differentiated (integrate, don't build):** agent builder UI, generic orchestration, chat UI, generic connectors, agent identity, agent registry/inventory, LLM gateway, generic content safety, generic document search.

## 5. Aiming vs today vs should-be vs must-not-do

| Area | What we aimed for | What exists today | What it should be (org-level, 2027) | What we should NOT do |
|---|---|---|---|---|
| Positioning | "Unified AI intelligence & governance platform for E2E ALM" | Standalone demo app with its own UI | Trust and context layer that all agent platforms plug into | Compete with Copilot Studio / Foundry / Agentforce as an agent builder |
| Sentinel: enforcement | Single enforcement point for all AI actions | OPA call in the dispatcher that fails open and default-allows unknown agents; one agent bypasses it | Non-bypassable, fail-closed PEP that is the *only* holder of write authority; reachable via MCP/A2A/REST behind APIM | Rely on agents voluntarily routing through Sentinel |
| Sentinel: policy | Policy sets owned by Architecture, InfoSec and program teams | 5 demo Rego files; policy "facts" supplied by the requester; UI policy sets not persisted | Owned, tested, signed, versioned policy bundles (baseline → domain → program); facts fetched from authoritative sources; shadow → enforce rollout | Let requesters assert their own compliance facts; edit policy in a UI without review |
| Sentinel: identity | Identity and context enrichment step | No authentication; one shared PAT | Entra ID users, Entra Agent ID for agents, OBO delegation to ADO/Graph | PATs or shared service accounts (confused deputy) |
| Sentinel: approvals | Human approval for high-impact actions | Not implemented | Risk tiers → approvals in Teams/ADO with separation of duties and expiry | Fully autonomous writes, or approval fatigue from approving everything |
| Sentinel: audit | Correlation IDs, policy decisions, SIEM | Mutable nodes in the knowledge graph, written after execution, failures swallowed | Append-only hash-chained ledger, immutable archive, Microsoft Sentinel export | Keep audit evidence in the KG or any mutable app table |
| Oracle: graph | Continuously evolving graph over the whole lifecycle | ~4,000-line hand-written seed plus synthetic telemetry | Event-driven ingestion with provenance, ACLs, temporal history, quality SLAs ([08](08-knowledge-graph-automation.md)) | One-off curated graphs; LLM extraction of data that APIs already give structurally; ignoring source permissions |
| Oracle: access | GraphQL for external agents | 2 of 5 specified GraphQL queries plus REST, no auth | Oracle MCP server (security-trimmed tools) first, GraphQL for UI and reporting | Expose raw Cypher or text-to-Cypher to external agents |
| ALMer agents | 11+ lifecycle agents; custom agents and sub-agents | 9 workflow agents plus runtime "dynamic agents" assembled from user-supplied prompts | 3–5 high-value agents as versioned packages with eval suites; everything else built in Copilot Studio/Foundry on top of Oracle and Sentinel | A runtime prompt-only agent builder; dozens of shallow agents |
| Interop | Odysseus: Oracle as data source, Sentinel as tool | REST/GraphQL only | Oracle and Sentinel MCP servers registered in Odysseus/Foundry and Copilot Studio; ALMer agents published with A2A Agent Cards | Bespoke integrations per platform |
| Quality and value | ROI slide claims (~80–90% improvements) | No tests, evals or baselines | Eval suites in CI; measured pilot with baselines | Present unmeasured percentages to approval boards |
| Platform | AKS/Helm on Azure | docker-compose developer setup | IaC through the Odysseus Terraform modules; private networking; dev/test/prod | Hand-built environments; `:latest` images |
| UI | One platform for every role | Rich demo UI for every function | The Omnibus app stays the showcase and power-user destination plus governance console (approvals, policies, audit, traceability, metrics); everyday use is *also* embedded in ADO, Teams, the IDE and Copilot | Make the app the *only* entry point every role must learn |

## 6. Copilot Studio and Omnibus: complements, not alternatives

The team's Copilot Studio experience is accurate. It is excellent for fast, user-identity, low-risk agents. Its limits show at production depth: deterministic multi-step workflows, versioned prompts with evals in CI, fine-grained policy on arguments, evidence chains, and cross-system context. The model that works is **Copilot Studio as a front door, Omnibus as the governed back end.**

| Need | Use | How |
|---|---|---|
| Q&A over SharePoint/ADO with the user's own permissions | Copilot Studio | Built-in connectors and M365 governance |
| "What does this change affect, what tests cover it, which incidents relate?" | Omnibus Oracle | Oracle MCP tools called from Copilot Studio, Foundry or the IDE |
| Writes into ADO/ITSM with policy, approval and evidence | Omnibus Sentinel | Sentinel MCP tools; every consequential write goes through here |
| Well-defined SDLC tasks done cheaply and predictably, with eval gates | ALMer agents | BaseAgent pipelines exposed as MCP tools (and later A2A skills): Copilot Studio delegates the task in one call |
| Team-built "citizen" agents | Copilot Studio | Allowed to *read* broadly; *write* only via Sentinel tools |
| Low-risk single-system automations | Copilot Studio / Power Automate | No Omnibus involvement needed |

## 7. What "2026+" means here (vs a 2024–25 build)

| 2024–25 pattern (avoid) | 2026+ pattern (adopt) |
|---|---|
| Chatbot plus RAG over documents | Protocol-native capabilities (MCP/A2A) consumed by any agent |
| Agent loops with no budgets, retries or tracing; "make every agent LLM-driven" | Workflow-first agents (plan in code) with budgets, retries and tracing; a standard workflow engine only for multi-step chains; agents callable as tools |
| Service account or PAT does everything | Agent identities plus delegated (OBO) authority, least privilege |
| "The LLM decides" or autonomous agent swarms | Workflow-first; autonomy bounded by contracts, policy and approvals |
| Logs in an app table | Append-only evidence ledger plus OpenTelemetry GenAI traces plus SIEM |
| Prompts in code, vibes-based quality | Versioned prompts and models, eval suites as CI gates, online feedback |
| Curated demo knowledge base | Continuously ingested, permission-aware, provenance-rich knowledge graph |
| One model vendor hard-wired | Model gateway, model profiles, eval-gated model upgrades |
| Standalone app with its own UI | Embedded in ADO, Teams, IDE and Copilot; console only for governance |
| Claims | Measured baselines and published scorecards |

## 8. Product principles for v2

The original three principles stay: don't replace tools, people, or behaviour. The following are added (rationale in [03 §3](03-target-architecture-hld.md#3-architecture-principles)):

1. **Govern actions, not conversations.** The control point is the consequential side effect.
2. **Facts, not claims.** Policy inputs come from authoritative sources, never from the requester.
3. **Fail closed.** If the policy engine is unavailable, actions queue or deny; they never proceed.
4. **Workflows before autonomy.** Code the plan; use the model for judgment.
5. **Protocols at the edge, domain at the core.** MCP, A2A, REST and GraphQL are adapters around stable contracts.
6. **Everything has provenance.** Every node, edge, decision and artifact can be traced to a source and version.
7. **Integrate commodity, build differentiators** (see the matrix below).
8. **Measure before claiming.**

## 9. Build / integrate / buy

| Capability | Decision | Notes |
|---|---|---|
| Agent authoring (low-code) | Use Copilot Studio | Governed by M365 admin; writes via Sentinel tools |
| Agent hosting | Use Odysseus / Foundry hosted agents or Container Apps | Per CoE Cloud Engineering standard |
| Agent identity | Use Entra Agent ID, managed identities | [ADR-006](adr/ADR-006-identity-and-delegation.md) |
| Agent inventory | Use Agent 365 | Omnibus pushes ownership, risk tier and allowed actions |
| MCP/A2A transport gateway, rate limits, RBAC, content safety | Use APIM AI Gateway | Omnibus endpoints sit behind it |
| Model access | Use Azure OpenAI / Foundry models via gateway | No public-endpoint fallback ([ADR-011](adr/ADR-011-model-access-via-gateway.md)) |
| Policy engine | Integrate OPA (OSS, CNCF graduated) | [ADR-004](adr/ADR-004-policy-engine-opa.md) |
| **Action contracts, PEP, facts service, approvals, evidence ledger** | **Build** | Core differentiator |
| **SDLC knowledge graph, connectors, query service** | **Build** on Neo4j plus OSS libraries | Reuse vendor MCP servers for raw single-system reads |
| Document passage search | Use Azure AI Search / Foundry knowledge features where suitable | The graph links to passages and does not duplicate a search engine |
| Observability and evals | Integrate OpenTelemetry, Azure Monitor, Foundry evaluation plus OSS | [ADR-010](adr/ADR-010-observability-and-evals.md) |
| SIEM | Integrate Microsoft Sentinel | Ledger export plus detections |
| End-user UI | Both | Omnibus app for showcase, power users and governance; embedded entry points (ADO, Teams, IDE, Copilot) for everyday use |

## 10. Strategic risks and kill/pivot criteria

| Risk | Mitigation |
|---|---|
| Microsoft or other vendors productize fact-based action governance | Keep Sentinel thin and standards-based (OPA, MCP, CloudEvents) so it can become a policy pack on top of a vendor gateway; the knowledge graph and policies remain our assets |
| Knowledge graph quality too low to trust | Structured-first ingestion, provenance, measured link precision, human curation ([08](08-knowledge-graph-automation.md)) |
| Adoption: users don't come to another tool | Keep the Omnibus app for demos and power users, and meet everyday users in ADO, Teams and the IDE |
| Team capacity (hackathon team has day jobs) | Dedicated minimum team ([09 §4](09-roadmap-and-delivery-plan.md#4-team-shape)); narrow pilot scope |
| Security approval blocked by POC findings | Phase 0 fixes before any review ([02 §7](02-current-state-assessment.md#7-immediate-actions-before-any-review)) |

**Kill or pivot at the pilot gate (Q3 2027)** if any of these hold:

- Measured draft-acceptance or time savings are below the pilot targets ([09](09-roadmap-and-delivery-plan.md)).
- Platform-native controls (APIM, Agent 365) cover ≥ 80% of the governance requirements the boards actually impose.
- Graph link precision cannot reach target at acceptable curation cost.

The fallback is to keep Oracle as an MCP knowledge service and retire Sentinel in favour of platform controls plus OPA policy packs.
