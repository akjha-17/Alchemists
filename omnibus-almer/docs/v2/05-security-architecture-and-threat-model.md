# 05 — Security Architecture and Threat Model

**Status:** Draft for GSC Information Security review · **Date:** 26 Nov 2026 · **Audience:** GSC InfoSec (security architecture and AI security), IAM, RISO/zone security, SOC, Data Privacy

## 1. Scope and security objectives

Omnibus concentrates two things attackers want: **write authority over delivery systems** (Omnibus Sentinel) and **a joined-up map of code, documents and incidents** (Omnibus Oracle). The objectives:

1. No agent, user or caller can cause a write to a system of record except through Sentinel's policy pipeline (**non-bypassable**).
2. Writes happen with the **least privilege** of the requesting user or a narrowly scoped agent identity, never a shared credential.
3. Nobody sees knowledge they could not see in the source system (**security trimming**).
4. Every consequential action leaves **tamper-evident evidence**.
5. Failure of any control **denies**; it never allows.
6. AI-specific attacks (goal hijack, tool misuse, poisoning) are mitigated by design rather than by prompt wording.

## 2. Assets and trust boundaries

| Asset | Why it matters |
|---|---|
| Write authority to ADO, SharePoint, ITSM | Can change requirements, code review state, tickets, and potentially pipelines |
| Knowledge store content | Aggregates code structure, designs, incidents, security findings |
| Policy bundles and registry | Changing them changes what agents may do |
| Audit ledger and evidence | Compliance evidence; tampering hides abuse |
| Model access | Cost, data egress, abuse |
| Identities and tokens | Impersonation |

```mermaid
flowchart LR
    subgraph TB1["Untrusted or semi-trusted"]
        X1["Agent clients<br/>(any platform)"]
        X2["Content inside sources<br/>(docs, tickets, transcripts,<br/>PR text, code comments)"]
    end
    subgraph TB2["Omnibus trust zone (private network)"]
        G["APIM AI Gateway"] --> S["Sentinel Action Gateway"]
        S --> O["OPA"]
        S --> A["Adapters<br/>(only write path)"]
        R["ALMer runtime"] --> S
        R --> Q["Oracle query service"]
        Q --> K[("Knowledge store")]
        S --> L[("Ledger + evidence")]
    end
    subgraph TB3["Systems of record"]
        Y["ADO, SharePoint, ITSM"]
    end
    subgraph TB4["Model endpoints"]
        M["Azure OpenAI / Foundry<br/>(approved regions)"]
    end
    X1 --> G
    X2 -.->|"ingested as data"| K
    A --> Y
    R --> M
```

**Key boundary rule:** content that enters through Omnibus Oracle (TB1 → TB2) is **data, never instructions**. Model output is untrusted until it has passed contract validation and policy at the Action Gateway.

## 3. Identity architecture

| Principal | Mechanism | Notes |
|---|---|---|
| Human users | Entra ID (OIDC), MFA and Conditional Access, app roles | UI via MSAL; APIs validate audience, issuer and roles |
| Omnibus services | Managed identities | No client secrets in config; Key Vault only where unavoidable |
| ALMer agents | Entra Agent ID per agent | Lifecycle tied to the registry; disable = kill switch |
| External agents (Copilot Studio, Foundry, IDE) | Their Entra Agent ID or app identity, registered in the Sentinel registry with owner and capabilities | Unregistered agents are denied by default |
| Delegated user actions | OAuth 2.0 On-Behalf-Of to ADO (Entra OAuth) and Microsoft Graph | ADO enforces the user's own permissions; the audit trail in ADO shows the user plus an "ai-generated" label |
| Autonomous low-tier actions | Agent identity with minimal scopes | Allowed only where the contract says `auth: agent_identity` |

Token rules:

- Each hop gets a token for its own audience. **No token passthrough** across MCP or A2A boundaries.
- Validate `iss`, `aud`, `exp`, `nbf` and signature on every request; MCP 2026-07-28 also requires `iss` validation in authorization responses.
- Tokens are short-lived; OBO tokens are cached per user and scope only for their lifetime.
- **PATs and shared service accounts are prohibited** for Omnibus writes.

## 4. Authorization model

| Role (app role) | Can |
|---|---|
| `Omnibus.User` | Run permitted agents; call Oracle tools (trimmed); request actions |
| `Omnibus.Approver.<program>` | Approve actions for a program, within separation-of-duties rules |
| `Omnibus.PolicyAuthor.<domain>` | Propose policy changes by pull request (merge needs the owner's review) |
| `Omnibus.AgentOwner` | Register and maintain agents they own (capability grants need approval) |
| `Omnibus.Auditor` | Read ledger and evidence (evidence access itself is audited) |
| `Omnibus.PlatformAdmin` | Operate the platform; **cannot** approve actions or change policies alone |

- **ABAC in OPA:** program, area path, data classification, tier, time window, run limits, facts.
- **Security trimming:** every knowledge node and edge carries `acl` (source-derived group object IDs). The query service injects the predicate; missing ACL means invisible.
- **Separation of duties:** the subject of an action cannot approve it at T3 and above; policy changes need author ≠ approver; platform admins cannot approve.
- **Break-glass:** a time-boxed elevated role with mandatory ticket reference and SIEM alert.

## 5. Policy enforcement integrity

- **Non-bypassable:** only `sentinel.adapters` can reach systems of record. This is enforced in code (import rules), in identity (only Sentinel identities hold write scopes or consented OBO apps), and in the network (egress from other workloads to ADO write APIs is blocked where feasible).
- **Fail-closed:** PDP timeout or error, ledger unavailable, or facts missing or stale → deny or queue. Health probes take the gateway out of rotation.
- **Signed policy bundles:** OPA bundle signing; the gateway verifies the signature and logs the activated bundle version as a ledger event.
- **Policy change control:** policies live in `policies/` with CODEOWNERS (InfoSec owns `baseline/`). Changes need tests, a review, and a shadow period before enforcement for new rules ([06 §1](06-governance-guardrails-evals-observability.md#1-governance-model-and-policy-lifecycle)).
- **Decision logs:** OPA decision logs (with masking of sensitive params) are shipped to Microsoft Sentinel.

## 6. Data protection

**Data boundary:** Omnibus ingests *delivery and operations metadata*: work items, code structure, documents, findings, pipeline and release records, aggregated runtime metrics, incident records. It does **not** ingest LIMS operational data (samples, results, patient or client data). Logs and traces are scrubbed of such data before aggregation, and only aggregates and error signatures are stored.

| Control | Implementation |
|---|---|
| Classification | Carry source sensitivity labels (Purview/MIP on SharePoint) into the graph; policy decides whether content may be sent to a model |
| Minimization | Agents receive template results, not whole documents; prompts include only the needed fields |
| PII handling | PII detection and redaction (Microsoft Presidio or Azure AI Language PII) on ticket, incident and transcript text before model calls and before evidence storage where not needed |
| Model processing | Approved Azure OpenAI / Foundry deployments in approved regions, via the gateway; no public-endpoint fallback ([ADR-011](adr/ADR-011-model-access-via-gateway.md)); Data Privacy to confirm the data-processing terms and abuse-monitoring configuration |
| Encryption | TLS 1.2+ everywhere (no disabled verification); encryption at rest (platform-managed keys, customer-managed keys for evidence if required) |
| Secrets in outputs | Secret scanning on model outputs before PR comments or work items are posted |
| Retention and deletion | Graph mirrors source (tombstones within 24 h); evidence retained per records policy with legal hold; DPIA records retention per data category |
| Data subject rights | Person nodes use object IDs, not names, where possible; erasure is handled by tombstoning plus evidence redaction procedures |

## 7. AI-specific threat model: OWASP Top 10 for Agentic Applications

Reference: [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/) (Dec 2025).

| ID | Threat | Where it applies in Omnibus | Controls | Verification |
|---|---|---|---|---|
| ASI01 | Agent goal hijack (direct or indirect prompt injection) | Transcripts, documents, work items, PR text and incident descriptions flow into prompts | Treat retrieved content as data (delimiting/spotlighting); Prompt Shields for documents; structured outputs; **actions bounded by contract and policy regardless of model output**; approvals at T3+ | Red-team suite with injected sources (PyRIT/promptfoo) each release |
| ASI02 | Tool misuse and exploitation | Agents calling Sentinel tools with harmful arguments or volumes | Per-agent allowed actions; strict param schemas (`additionalProperties: false`); per-run and per-day limits; project allow-lists in policy; dry-run previews | Policy tests; abuse-case tests |
| ASI03 | Identity and privilege abuse | Shared PATs, over-scoped agents, confused deputy | Entra Agent ID, OBO, no PATs, minimal scopes, separation of duties, no token passthrough | IAM review; token audience tests |
| ASI04 | Agentic supply-chain vulnerabilities | Third-party MCP servers, models, Python packages, prompts | Curated MCP allow-list with pinned tool manifests (hash); signed A2A agent cards; SBOM; dependency scanning; approved model catalog; prompt versions in Git | Manifest drift alerts; SBOM diff in CI |
| ASI05 | Unexpected code execution | Not in scope for v2 (no code-execution tools) | No shell or code tools; text-to-Cypher only for internal analysts, read-only, validated; any future execution in isolated sandboxes | Fitness function: no exec tools registered |
| ASI06 | Memory and context poisoning | Knowledge store, similarity edges, agent artifacts written back | Provenance and confidence on every node and edge; AI-generated artifacts labelled and quarantined until accepted; source ACLs; integrity checks; write-back through `omnibus.artifact.store` only | Graph quality metrics; poisoning tests on ingestion |
| ASI07 | Insecure inter-agent communication | A2A delegations; sub-agent chains | Authenticated A2A (OAuth/mTLS); signed agent cards; schema-validated messages; downstream actions re-evaluated by policy (no transitive trust) | A2A conformance and auth tests |
| ASI08 | Cascading failures | Agent loops, fan-out, retries, failing adapters | Run budgets (tokens, actions, time); max fan-out; circuit breakers and bulkheads per adapter; idempotency; cycle rejection | Chaos tests in staging |
| ASI09 | Human–agent trust exploitation | Approvers rubber-stamping persuasive summaries | Approval cards show the exact payload, evidence links and risk tier; "AI-generated" labels; separation of duties; approval-rate anomaly detection | Approval UX review; sampling audits |
| ASI10 | Rogue agents | Registered agent behaving outside purpose, or compromised | Registry with owner and purpose; behaviour baselines and SIEM detections; kill switch (registry status → policy deny within seconds); periodic recertification | Kill-switch drill each quarter |

## 8. MCP- and A2A-specific threats

| Threat | Control |
|---|---|
| Tool poisoning (malicious tool descriptions) | Only allow-listed MCP servers; tool descriptions reviewed; manifests pinned by hash; APIM tool-level allow-lists |
| Rug pull (tool definitions change after approval) | Manifest snapshot tests and runtime drift detection → auto-disable plus alert |
| Confused deputy | Per-client registration and consent; OBO with the end user's permissions; resource indicators (RFC 8707) and audience checks |
| Token passthrough | Forbidden; each server obtains its own downstream tokens |
| Authorization mix-up | Validate `iss` in authorization responses (MCP 2026-07-28) |
| SSRF via metadata or URL discovery | Egress allow-lists; no fetching of client-supplied URLs server-side |
| Session hijacking | Stateless MCP (2026-07-28) with auth on every request; no session-bound authority |
| Agent card spoofing (A2A) | Signed cards; cards fetched only from registered origins; caller identity verified independently of card claims |

## 9. STRIDE summary per component

| Component | S | T | R | I | D | E |
|---|---|---|---|---|---|---|
| Action Gateway | Token validation, Agent ID | Signed bundles, param hashing | Write-ahead ledger | Param masking in logs | Rate limits, queueing | Default deny, SoD |
| Approval service | Entra auth for approvers | Approval bound to `params_sha256` | Ledger events | Evidence access audited | Expiry | Approver ≠ subject |
| Adapters | Managed identity, OBO | TLS verify, idempotency keys | Executed events | Minimal payload logging | Circuit breakers | Scope-limited tokens |
| Query service | User token | Read-only DB role | `knowledge.accessed` events | ACL trimming, output limits | Timeouts, row limits | No raw Cypher from clients |
| Ingestion | Webhook signature verification | Immutable landing zone, provenance | Ingestion logs | Source ACL capture | Backpressure, DLQ | Least-privilege read scopes |
| Ledger | Service identity only | Hash chain plus WORM anchor | Append-only | Encrypted evidence | Geo-redundant DB | No update or delete grants |

## 10. Supply chain and platform security

- SBOM (CycloneDX) per image; signed images (Notation or cosign); deploy by digest.
- Dependency scanning (pip-audit/OSV, npm audit); Trivy for images and IaC; Checkov for Terraform; gitleaks for secrets.
- Hardened containers: non-root, read-only root filesystem, no dev servers (`--reload`) in production images.
- Pinned versions of OPA, Neo4j and base images; monthly patch cadence aligned with Qualys and Wiz findings.
- Defender for Cloud, and Wiz posture checks per org standard; Qualys scanning of hosts or images per org standard.

## 11. Monitoring, detection and response

**Events shipped to Microsoft Sentinel (SIEM):** policy denials, approval decisions, executed T2+ actions, kill-switch changes, bundle activations, authentication failures, rate-limit hits, manifest drift, ledger chain verification results.

**Starter detections**

- Denial-rate spike per agent.
- Same subject approving their own requests (should be impossible; alert if seen).
- Actions outside an agent's usual hours or projects.
- Bursts of T2 actions near run limits.
- Repeated `missing required fact` denials (probing).
- Ledger hash-chain verification failure.

**Kill switch:** set an agent, action family or program to `suspended` in the registry. The policy denies on the next evaluation (seconds). The runbook covers revoking the agent identity, invalidating pending approvals and compensating executed actions.

## 12. Security testing and assurance

| Activity | Cadence |
|---|---|
| Threat-model delta with each LLD | Per design |
| SAST, dependency, container, IaC and secret scans | Every pull request |
| Policy tests with coverage gates | Every pull request |
| AI red-team suite (prompt injection via sources, tool misuse, exfiltration via outputs) | Every release; full exercise per phase gate |
| Penetration test by an independent team | Before pilot go-live and before org-wide rollout |
| Kill-switch and fail-closed drills | Quarterly |
| Access recertification (agents, approvers, policy authors) | Quarterly |

## 13. Compliance alignment

| Framework | Relevance | How Omnibus supports it |
|---|---|---|
| ISO/IEC 42001 (AI management system) | Organizational AI governance | Agent registry and owners, risk tiers, evals, incident handling, records |
| NIST AI RMF and GenAI profile | Risk management vocabulary | Map/Measure/Manage evidence via evals, red-team, monitoring |
| EU AI Act | Classification of use | Expected to be outside high-risk categories (internal SDLC assistance); AI-literacy and transparency duties apply. **Legal to confirm.** |
| GDPR | Personal data in tickets, transcripts, ownership | DPIA, minimization, redaction, retention, data subject procedures |
| GxP and computerized-system validation (where programs are regulated) | Changes to validated systems | AI output is advisory; human approval plus evidence chain; validation of Omnibus itself only if it becomes part of a regulated process. **Compliance/QA to confirm.** |

## 14. POC remediation checklist

Findings C1–C5, H1–H7 and M1–M6 in [02 §5](02-current-state-assessment.md#5-findings-register) must be closed or carry an accepted exception before the pilot security review. Phase 0 in [09](09-roadmap-and-delivery-plan.md) schedules them.
