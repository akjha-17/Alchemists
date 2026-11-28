# 07 — Interoperability: MCP and A2A

**Status:** Draft · **Date:** 26 Nov 2026 · **Audience:** Architecture Office, CoE Cloud Engineering (Odysseus), engineering

## 1. Why protocols

The organization's agents live in several places: Copilot Studio, Foundry/Odysseus, IDEs and vendor platforms. Integrating Omnibus with each one separately is an N×M problem that never finishes. Two open, Linux Foundation-governed protocols remove it:

- **MCP** lets any agent discover and call Omnibus *capabilities* (knowledge tools, governed actions).
- **A2A** lets other agents delegate whole *tasks* to ALMer agents, and lets ALMer agents delegate to others.

The domain contracts ([04 §4](04-lld-approach-and-contracts.md#4-core-contracts)) stay protocol-neutral. Protocols are edge adapters, so the next protocol is a new adapter, not a rewrite.

## 2. Protocol status (Nov 2026)

| Protocol | Version | What matters for us |
|---|---|---|
| **MCP** | [2026-07-28](https://blog.modelcontextprotocol.io/posts/2026-07-28/) ([changelog](https://modelcontextprotocol.io/specification/latest/changelog)) | **Stateless core:** each request carries protocol version and client capabilities, with no session handshake, so servers scale horizontally on Container Apps or serverless. **Deprecated:** Roots, Sampling, Logging, HTTP+SSE transport (use Streamable HTTP). **Security:** issuer (`iss`) validation in authorization responses. Formal extensions framework and deprecation policy. |
| **A2A** | [v1.0](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year) (first stable spec, 2026) | Agent Cards for discovery; task lifecycle with streaming; supported on major cloud platforms; registry and interoperability work on the roadmap |
| **APIM AI Gateway** | [Preview tier, Jul 2026](https://techcommunity.microsoft.com/blog/integrationsonazureblog/ai-gateway-tier-of-api-management-now-in-public-preview/4540170) | MCP server federation, RBAC, quotas, content safety on MCP tool calls and A2A payloads, [Agent 365 integration](https://learn.microsoft.com/azure/api-management/agent-365) (tool allow-lists, server blocking) |

## 3. When to use what

| Interaction | Use | Why |
|---|---|---|
| Agent needs context or a capability | **MCP** (Oracle MCP server) | Typed tools, discoverable, client-agnostic |
| Agent needs to change something in a system of record | **MCP** (Sentinel MCP server) | Same tool model, with governance behind it |
| Agent hands a whole task to another agent with its own reasoning and ownership | **A2A** | Long-running tasks, status streaming, artifacts |
| Console, reporting, integrations | REST / GraphQL | Human UIs and batch integrations |
| Systems notify Omnibus of changes | Webhooks, events (CloudEvents) | Ingestion ([08](08-knowledge-graph-automation.md)) |
| Users in their normal tools | ADO service hooks, Teams, IDE | No protocol for users to learn |

## 4. Omnibus as MCP servers

### 4.1 Oracle MCP server (read-only, security-trimmed)

| Tool | Purpose | Notes |
|---|---|---|
| `search_knowledge` | Hybrid (vector plus graph) search across documents, work items, incidents | Returns nodes with citations; scoped by program |
| `get_work_item_context` | Requirement, linked docs, related code, tests, recent bugs | Replaces the POC Prompt Engineer's graph traversal |
| `trace_requirement` | End-to-end trace: requirement → PRs → code → tests → releases → incidents | Template `traceability` |
| `impact_of_change` | For a PR or file set: affected methods, runtime flows, tests, docs, recent incidents | The "what could this break?" tool |
| `find_similar_incidents` | Similar past incidents with resolutions and related changes | Uses precomputed similarity edges |
| `get_flow_health` | Fragility, criticality and risk for runtime flows | From aggregated telemetry |
| `get_release_context` | Contents, pipelines, artifacts, environments for a release | |

- **Resources:** document sections and other nodes are addressable as `kg://` URIs.
- **Prompts:** `implementation-brief` (the POC Prompt Engineer's output as a reusable MCP prompt for IDE agents) and `pr-review-checklist`.

### 4.2 Sentinel MCP server (governed actions)

- One tool per enabled action contract, e.g., `ado_create_work_item`, `ado_comment_on_pr`, `ado_create_test_case`. The tool `inputSchema` is the contract's `params_schema`. The description states the risk tier and whether approval may be needed.
- Plus `get_action_status` and `list_my_pending_actions`.
- Every call returns one of three outcomes:

| Outcome | Payload |
|---|---|
| `executed` | Result (e.g., work item id and URL), `audit_id` |
| `denied` | Reasons, remediation hint (e.g., "request approval from program lead"), `audit_id` |
| `pending_approval` | `approval_id`, `approval_url`, `expires_at`, `audit_id` |

- For pending approvals the client polls `get_action_status` or the user is notified in Teams. Where a client supports MCP elicitation, the server can direct the user to the approval page.

### 4.3 ALMer agents as MCP tools

Each ALMer agent is also published as one MCP tool (e.g., `run_test_case_constructor(work_item_id)`, `run_support_agent(incident_id)`). An LLM-driven assistant in Copilot Studio, Foundry or an IDE decides *when* to delegate. The agent does the scoped task with its code-defined plan and a single model call, so the caller inherits Omnibus's token efficiency and governance. A2A needs nothing different: it only defines the interface, so BaseAgent agents can be published as A2A skills too. Demo design: [13 §7](13-demo-environment-and-real-actions-plan.md#7-mcp-wrappers-oracle-sentinel-and-almer-agents-as-tools).

### 4.4 Tool design rules

1. **Few, coarse, task-shaped tools.** Do not mirror every REST endpoint; tool sprawl degrades model performance and widens the attack surface.
2. **Strict schemas** in and out; structured content plus citations; paginate large results.
3. **Descriptions are security-relevant:** reviewed in pull requests, factual, no hidden instructions, stable.
4. **Stable names.** A breaking change means a new tool version; deprecations are announced in the tool description and the changelog for one release before removal.
5. **Every result is traceable:** `audit_id` from Sentinel, `citations` from Oracle.

## 5. Omnibus as an MCP consumer; gateway and registry

- **Gateway:** all Omnibus MCP and A2A endpoints sit behind the **APIM AI Gateway**, which handles OAuth validation, RBAC, quotas, content safety and logging. Omnibus does **not** build its own MCP gateway or registry.
- **Registry:** publish Omnibus MCP servers in the organization's API Center / MCP registry so that Copilot Studio, Foundry and IDE users discover them. Agent inventory lives in Agent 365.
- **Consuming vendor MCP servers** (e.g., the Azure DevOps MCP server) inside ALMer workflows is fine for **reads**, via APIM, with pinned tool manifests. Write tools of vendor servers are disabled for ALMer agents; writes go through Sentinel adapters.
- **Open decision for InfoSec and IT Tools:** should *external* agents be allowed to use write-capable vendor MCP servers directly? The recommendation is no for T2+ operations: restrict write tools with APIM tool allow-lists and expose the governed equivalents through the Sentinel MCP server.

## 6. A2A: ALMer agents as peers

```mermaid
sequenceDiagram
    autonumber
    participant F as Foundry / Copilot Studio agent
    participant APIM as APIM AI Gateway
    participant E as ALMer A2A endpoint
    participant RT as ALMer agent (BaseAgent pipeline)
    participant GW as Sentinel Action Gateway
    F->>APIM: GET Agent Card (signed)
    F->>APIM: Send task "draft test cases for WI 4411" (agent token + user context)
    APIM->>E: Forward (validated)
    E->>E: Map caller to registered actor, subject to user
    E->>RT: Start run (task id = run id)
    RT-->>E: Status updates (streamed to caller)
    RT->>GW: Propose actions (if any)
    GW-->>RT: pending_approval
    E-->>F: Task status: awaiting approval (link)
    RT-->>E: Artifacts (structured test cases + citations)
    E-->>F: Task completed + artifacts
```

- **Agent Cards** for published ALMer agents declare name, description, skills (e.g., `draft-test-cases`, `investigate-incident`), input/output modes, security schemes (OAuth 2.0 via Entra) and the APIM endpoint. Cards are signed.
- **Inbound:** authenticate the calling agent (Entra Agent ID) independently of what its card claims. Map it to a registry actor; carry user context for OBO. Side effects always go through Sentinel; an approval wait is reflected as a non-terminal task status with the approval link.
- **Outbound:** ALMer agents may delegate only to registered peer agents. Policy controls which data classifications may be shared with which peer.
- **MCP or A2A?** Use A2A when the callee owns its reasoning and the task is long-running or multi-turn. Use MCP when calling a capability.

## 7. Authentication across protocols

| Concern | Approach |
|---|---|
| Authorization server | Entra ID |
| MCP authorization | OAuth 2.1 per the MCP authorization spec: Protected Resource Metadata (RFC 9728), resource indicators (RFC 8707), PKCE, audience validation, `iss` validation (2026-07-28) |
| Client registration | Enterprise clients (Copilot Studio connections, Foundry tool connections, IDE clients) pre-registered in Entra; other mechanisms only as allowed by IAM |
| Downstream calls | OBO per hop; **no token passthrough** |
| A2A | Security schemes declared in the card (OAuth 2.0 / OIDC); mTLS optional inside the private network |
| Agent identity | Entra Agent ID for registered agents; IDE agent identities as Entra support matures (local-agent identity in preview at Ignite 2026) |

## 8. Integration recipes

| Platform | Recipe |
|---|---|
| **Copilot Studio** | Add Oracle MCP and Sentinel MCP as tools via APIM; users sign in with Entra; consequential writes return approval links. Teams build agents in Copilot Studio; Omnibus supplies context and governance. |
| **Foundry / Odysseus** | Update the Odysseus Terraform module so Foundry agents get **Oracle MCP and Sentinel MCP as built-in tool connections**, and so registry onboarding (Agent ID, owner, capabilities) is automated. This supersedes the deck's "GraphQL data source + dispatcher endpoint" item. |
| **IDE agents** (GitHub Copilot, Claude Code, VS Code agent mode) | Oracle MCP as a remote MCP server with Entra sign-in. Developers get graph-grounded implementation briefs (`implementation-brief` prompt, `impact_of_change` tool) where they code. Sentinel tools only if enabled for IDE agents by policy. |
| **ADO-native triggers** | Service hooks (PR created, work item state changed) trigger ALMer reviewer or constructor agents; results land as governed PR comments or draft work items. Users need nothing new. |
| **Peer enterprise agents** (ITSM, ServiceNow, BMC) | A2A in both directions, through APIM, with policy on shared data |

## 9. Versioning, compatibility and conformance

- Support the current MCP spec version and the previous one for at least six months after a new release. Track deprecations (Roots, Sampling, Logging, HTTP+SSE) and do not build on them.
- Tool and Agent Card manifests are snapshot-tested in CI; any diff needs review (rug-pull guard).
- Run protocol conformance suites (MCP SDK and inspector tooling; A2A conformance tests) in CI for every server release.
- Publish a changelog per server and per Agent Card.

## 10. Anti-patterns

- Wrapping every REST endpoint as an MCP tool.
- Exposing raw Cypher or text-to-Cypher to external agents.
- Passing user tokens through to downstream APIs.
- Letting write-capable vendor MCP servers bypass Sentinel for T2+ operations.
- Building a custom MCP gateway or registry when APIM and API Center exist.
- Coupling agent logic to a protocol version instead of to domain contracts.
