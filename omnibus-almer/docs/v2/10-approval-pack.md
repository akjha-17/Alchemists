# 10 — Approval Pack

**Status:** Draft · **Date:** 26 Nov 2026 · **Audience:** every review body listed on the deck's "Executive Governance" slide, plus Technology Approval and CoE Cloud Engineering

## 1. Purpose and how to use it

One place for each review body to find what concerns it, where it is answered, what evidence we will bring, and what we need from it. Send each board its row from §3 together with the linked documents as a pre-read.

## 2. System summary card

| Item | Value |
|---|---|
| What it is | Trust and context layer for AI agents. **Omnibus Sentinel** governs consequential agent actions (policy, approvals, evidence). **Omnibus Oracle** is a permission-aware knowledge graph of the delivery and operations estate. **ALMer** is a small set of reference agents. |
| Users | Delivery teams (developers, QA, release, support), approvers, policy owners, auditors; plus agents on Copilot Studio, Foundry/Odysseus and IDEs |
| Hosting | Azure, private networking, via Odysseus Terraform modules ([03 §10](03-target-architecture-hld.md#10-deployment-architecture)) |
| Identities | Entra ID users, Entra Agent ID for agents, managed identities for services; OBO for delegated writes; **no PATs** |
| Data | Delivery and operations metadata; **no LIMS operational data** ([05 §6](05-security-architecture-and-threat-model.md#6-data-protection)) |
| Models | Approved Azure OpenAI / Foundry deployments via the gateway only |
| Systems written to | Azure DevOps (work items, PR comments, test cases); later SharePoint and ITSM, all via Sentinel |
| Criticality (proposed) | Business-important internal platform; fails closed (failure blocks agent writes, not business operations) |
| Current state | Hackathon POC with known findings ([02](02-current-state-assessment.md)); Phase 0 closes the Critical ones |

## 3. Board-by-board guide

| Board | Main concerns | Answered in | Evidence we bring | What we need |
|---|---|---|---|---|
| **GSC Architecture Office** | Fit with enterprise architecture and Odysseus; build vs buy; extensibility; NFRs | [01](01-strategy-and-positioning.md), [03](03-target-architecture-hld.md), [04](04-lld-approach-and-contracts.md), [ADRs](adr/README.md) | HLD, ADR set, LLD process, migration plan | HLD approval; decisions on open questions Q1–Q6 ([03 §15](03-target-architecture-hld.md#15-open-questions-for-the-architecture-office)); ADR acceptance |
| **GSC Information Security** (security architecture and AI security) | Authentication, authorization, MFA, RBAC/ABAC; prompt injection, data leakage, model abuse, agent escalation, jailbreaks, cross-agent access; audit and evidence retention | [05](05-security-architecture-and-threat-model.md), [06](06-governance-guardrails-evals-observability.md), [02 §5](02-current-state-assessment.md#5-findings-register) | Threat model, findings closure, policy tests, red-team results, pen test | Baseline policy ownership; sandbox approval (DP1); production approval |
| **RISO / zone security teams** | Compliance with the organization's security guidelines; security controls; risk treatment | [05](05-security-architecture-and-threat-model.md) | Control mapping, risk register, exceptions log | Risk acceptance for any open exceptions |
| **IAM team** | SSO, Entra ID, RBAC/ABAC, delegation (agent owners, platform admins, AI governance admins), agent identities | [05 §3–4](05-security-architecture-and-threat-model.md#3-identity-architecture), [ADR-006](adr/ADR-006-identity-and-delegation.md) | App registrations design, role model, OBO flows, recertification process | App registrations, OBO consent, Agent ID onboarding process |
| **IT Tools team** (ADO, ServiceNow, GitHub, M365, SharePoint, Teams) | Load on their platforms; permissions; what agents may change; service hooks | [04 §4.1](04-lld-approach-and-contracts.md#41-action-contract), [06 §2](06-governance-guardrails-evals-observability.md#2-risk-tiers-and-approval-matrix), [08 §4](08-knowledge-graph-automation.md#4-source-inventory) | Action contracts per tool; rate-limit plan; read-only ingestion identities | Ownership of `domain/` policy sets; service hooks; Graph permissions |
| **Technology Approval** | New components, licences, support, versions | §5 below; [ADRs](adr/README.md) | Technology inventory | Approval of new components (OPA, Neo4j edition, MCP/A2A SDKs; LangGraph or Microsoft Agent Framework only once multi-step chains are adopted) |
| **Data Privacy** | Personal data in tickets, incidents, transcripts, ownership; model processing; retention | §4 below; [05 §6](05-security-architecture-and-threat-model.md#6-data-protection); [08 §12](08-knowledge-graph-automation.md#12-security-permissions-labels-and-deletion) | Data inventory, DPIA draft, redaction design | DPIA approval; position on transcripts (K5) |
| **Legal** | AI Act classification; vendor and model terms; IP in generated content | [05 §13](05-security-architecture-and-threat-model.md#13-compliance-alignment) | Use-case description; model terms used | Confirmation of classification and terms |
| **Compliance** (incl. QA for regulated programs) | Evidence, change control, validation impact | [05 §13](05-security-architecture-and-threat-model.md#13-compliance-alignment), [ADR-005](adr/ADR-005-audit-ledger.md) | Evidence chain demo; approval records | Position on GxP/validation impact for pilot program |
| **SOC** | Detections, log sources, incident response | [05 §11](05-security-architecture-and-threat-model.md#11-monitoring-detection-and-response) | Event catalogue, starter detections, kill-switch runbook | Onboarding of log sources into Microsoft Sentinel |
| **Qualys team** | Vulnerability, VM and container scanning; patch governance | [05 §10](05-security-architecture-and-threat-model.md#10-supply-chain-and-platform-security) | SBOMs, image scan reports, patch cadence | Scanning onboarding |
| **Wiz team** | Cloud posture: misconfigurations, public endpoints, secret and storage exposure, attack paths | [03 §10](03-target-architecture-hld.md#10-deployment-architecture), [05 §10](05-security-architecture-and-threat-model.md#10-supply-chain-and-platform-security) | IaC, network design (private endpoints, no public DB ports) | Posture onboarding; exceptions if any |
| **DevOps** | Pipelines, environments, release process | [04 §9](04-lld-approach-and-contracts.md#9-testing-strategy-and-ci-gates), [ADR-012](adr/ADR-012-hosting-and-iac.md) | CI gates, IaC, environment plan | Pipeline templates, agent pools |
| **Service management (ITSM)** | Support model, incidents, changes | §6 below; [09](09-roadmap-and-delivery-plan.md) | Runbooks, SLOs, on-call plan | Support model agreement before DP4 |
| **CoE Cloud Engineering (Odysseus)** | Landing zone, Terraform modules, Foundry integration | [07 §8](07-interoperability-mcp-a2a.md#8-integration-recipes), [ADR-012](adr/ADR-012-hosting-and-iac.md) | Module change proposal (Oracle and Sentinel MCP tool connections) | Landing zone; module ownership; hosting standard |

**The InfoSec "AI security" checklist from the deck, mapped to controls**

| Deck item | OWASP Agentic ID | Primary controls ([05 §7](05-security-architecture-and-threat-model.md#7-ai-specific-threat-model-owasp-top-10-for-agentic-applications)) |
|---|---|---|
| Prompt injection | ASI01 | Content treated as data; Prompt Shields; structured outputs; **actions bounded by contract, policy and approvals** |
| Data leakage | ASI03, ASI06 | Security trimming; sensitivity labels gate model use; redaction; output secret scanning; approved endpoints only |
| Model abuse | ASI02, ASI08 | Budgets, rate limits, quotas at the gateway; per-run limits |
| Agent escalation | ASI03, ASI10 | Entra Agent ID; registry capabilities; default deny; separation of duties; kill switch |
| Jailbreak detection | ASI01 | Prompt Shields at ingress; red-team suite each release; SIEM detections on denial spikes |
| Cross-agent access | ASI07 | Authenticated A2A; signed cards; no transitive trust; policy on data shared with peers |

## 4. Data inventory (DPIA input)

| Category | Source | Personal data? | Sent to a model? | Stored | Retention (proposal) |
|---|---|---|---|---|---|
| Work items, test cases (titles, descriptions, criteria, comments) | ADO | Limited (author IDs, mentions) | Yes, minimized | Knowledge graph; evidence for executed actions | Mirrors source |
| Code structure (files, classes, methods, signatures) | ADO Repos | Unlikely | Signatures and snippets fetched on demand | Graph holds structure only, not source text | Mirrors source |
| Documents (specifications, SOPs, architecture) | SharePoint / Wiki | Possible (names, contacts) | Yes, by section, subject to sensitivity label | Graph (sections plus embeddings) | Mirrors source |
| Security findings | SonarQube, Trivy, Qualys, Wiz | No | Yes | Graph | Mirrors source |
| Pipeline and release metadata | ADO, JFrog, Octopus | Minimal (user IDs) | Yes | Graph | Mirrors source |
| Runtime aggregates (flow signatures, counts, exception types) | OTel / APM / logs | No, by design | Yes | Graph | 13 months |
| Incidents (description, resolution) | BMC Helix / ServiceNow | Yes (reporters, possibly customer references) | Yes, after redaction | Graph | Mirrors source |
| Meeting transcripts (opt-in, 2028) | Teams | Yes | Yes, after redaction | Decisions and action items only | Per DPIA |
| Identity and ownership | Entra ID | Pseudonymous object IDs | No | Graph and registry | While active |
| Audit evidence (prompts, outputs, approvals) | Omnibus | Yes (approver IDs; content may contain personal data) | n/a | Ledger plus immutable store, encrypted | Records policy |

## 5. Technology inventory

| Component | Role | Licence | Support model | Version policy | Status |
|---|---|---|---|---|---|
| Python, FastAPI, Pydantic | Services | PSF, MIT | Community | Pinned; monthly updates | In POC; confirm approval |
| LangGraph 1.x *or* Microsoft Agent Framework workflows | Multi-step agent chains only (single-step agents stay on BaseAgent) | MIT | Community / Microsoft | Pin minor; eval-gated upgrades | **Optional, later** |
| Open Policy Agent 1.x, Regal | Policy engine and linter | Apache-2.0 | CNCF graduated; community | Pin version and digest; quarterly upgrade | **New** (unpinned in POC) |
| Neo4j 5.x Enterprise or Aura | Knowledge store | Commercial (Community edition is GPLv3) | Vendor | Managed or pinned | **New: licensing decision** ([ADR-008](adr/ADR-008-knowledge-store.md)) |
| PostgreSQL (Azure Flexible Server) | Operational DB, ledger | PostgreSQL License | Azure | Managed | Confirm |
| Azure APIM (AI Gateway), Service Bus, Event Grid, Storage, Key Vault, Application Insights, Container Apps/AKS | Platform | Azure terms | Azure | Managed | Confirm via Odysseus |
| Azure OpenAI / Foundry models; AI Document Intelligence; AI Content Safety | Models, parsing, guardrails | Azure terms | Azure | Model profiles via gateway | Confirm |
| OpenTelemetry SDKs | Telemetry | Apache-2.0 | CNCF | Pinned | Confirm |
| MCP SDK (Python) | MCP servers | MIT (verify) | Linux Foundation (AAIF) community | Track spec versions | **New** |
| A2A SDK (Python) | A2A endpoint | Apache-2.0 (verify) | Linux Foundation community | Pinned | **New** |
| Strawberry GraphQL | GraphQL API | MIT | Community | Pinned | In POC |
| tree-sitter | Code parsing | MIT | Community | Pinned | **New** |
| Microsoft Presidio | PII detection | MIT | Microsoft OSS | Pinned | **New** |
| neo4j-graphrag (optional) | Extraction pipeline | Apache-2.0 (verify) | Neo4j | Pinned | **New (optional)** |
| PyRIT / promptfoo | Red-teaming (development time only) | MIT | OSS | Pinned | **New** |
| React, Vite | Omnibus app (showcase, governance console) | MIT | Community | Pinned | In POC |

## 6. Expected questions

**Why not just use Copilot Studio, Agent 365 and APIM?**
We do. They provide agent building, inventory and gateway controls. Omnibus adds what they cannot know: policy decisions based on facts from our delivery estate, an evidence chain from proposal to executed change, and the cross-system SDLC knowledge graph ([01 §4, §6](01-strategy-and-positioning.md#4-where-omnibus-is-differentiated-and-where-it-is-not)).

**Can an agent deploy to production?**
No. T4 actions are not enabled for agents in 2027.

**What happens if OPA or the ledger is down?**
Actions are denied or queued, never executed ([ADR-003](adr/ADR-003-fail-closed-pep-and-authoritative-facts.md)).

**Does our code or data leave the tenant?**
Model calls go only to approved Azure endpoints via the gateway, with no public fallback. Prompts are minimized, and LIMS operational data is out of scope.

**Who can see what in the knowledge graph?**
Only what each person can already see in the source system, enforced by ACL trimming on every query.

**How do you stop prompt injection?**
Nobody can fully stop it. The design ensures injected instructions cannot produce unauthorized effects: action contracts, policy, approvals and trimming hold regardless of model output. We also detect injection attempts and red-team every release.

**Who approves policy changes?**
The owner of each policy layer, through pull requests. InfoSec owns the baseline layer, and the console cannot edit policy.

**What does it cost?**
The deck's ~USD 1,850/month was a development-scale estimate. Phase 1 re-baselines cost with HA, three environments, licensing and measured tokens per run, and token budgets are enforced per program.

**What if we stop the project?**
Source systems are untouched. The knowledge store can be deleted or rebuilt, agents are disabled through the registry, and open protocols and an OSS policy engine mean there is no lock-in.

**How is it supported?**
During the pilot: the platform team in business hours, with SLOs, runbooks and SOC escalation for security events. The production support model is agreed with ITSM before DP4.

## 7. Evidence checklist by decision point

| Decision point | Evidence |
|---|---|
| DP1: sandbox | Phase 0 closure report; CI evidence (gitleaks, `opa test`, Trivy); threat-model draft |
| DP2: proceed to pilot | Approved HLD and ADRs; identity design approved; ledger invariant test results; kill-switch drill record; technology approvals |
| DP3: scale | Pilot metrics vs targets; red-team and pen-test reports; DPIA approval; SOC onboarding; support model draft |
| DP4: org-wide | SLO reports; second-program onboarding by configuration; cost per governed action; policy-owner activity |

## 8. Naming note

"Sentinel" and "Oracle" collide with *Microsoft Sentinel* (the SIEM the SOC runs, to which Omnibus ships events) and *Oracle*. In every board document and conversation, always say **Omnibus Sentinel** and **Omnibus Oracle**. Rename before org-wide launch if the boards prefer.
