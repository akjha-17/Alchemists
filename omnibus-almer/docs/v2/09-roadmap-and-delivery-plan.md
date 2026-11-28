# 09 — Roadmap and Delivery Plan

**Status:** Draft for sponsor review · **Date:** 26 Nov 2026 · **Audience:** management, Architecture Office, program leads, team

## 1. Planning assumptions

- Work starts in December 2026 with the team in §4. Dates slip one-for-one with team availability.
- One LIMS program volunteers as the pilot (data access, SMEs, about two days per week of SME time during the pilot).
- IT Tools and IAM grant ADO service hooks, Graph permissions and app registrations within Phase 1.
- The CoE Cloud Engineering team (Odysseus) provides the landing zone and Terraform modules.
- The original deck roadmap is preserved but re-sequenced: **secure → foundation → one program → prove value → open to other agent platforms → scale**.

## 2. Timeline

```mermaid
gantt
    title Omnibus ALMer v2 (planning view)
    dateFormat YYYY-MM-DD
    axisFormat %b %Y
    section Phase 0
    Stabilise and secure the POC                 :p0, 2026-12-01, 2026-12-23
    section Phase 1
    Foundation - Sentinel core, identity, ledger, CI and IaC :p1, 2027-01-04, 2027-03-31
    section Phase 2
    Knowledge automation for the pilot program K0-K2 :p2, 2027-02-01, 2027-05-31
    section Phase 3
    Pilot with one LIMS program                  :p3, 2027-06-01, 2027-08-31
    section Phase 4
    Platform and interop - external agents, A2A, K3-K4 :p4, 2027-09-01, 2027-12-17
    section Phase 5
    Scale and new domains                        :p5, 2028-01-10, 2028-06-30
```

| Deck roadmap item | Where it lands |
|---|---|
| Polish & Deploy (policy sets with Architecture/InfoSec; actions with IT Tools) | Phase 0–1: policy-set ownership model ([06 §1](06-governance-guardrails-evals-observability.md#1-governance-model-and-policy-lifecycle)), first action contracts |
| Onboard one LIMS program; golden paths for graph construction, agent operations, actions and policy sets | Phases 2–3 |
| Integration with Odysseus | Phase 1 (hosting and IaC) and Phase 4 (Oracle and Sentinel MCP tools in the Foundry module) |
| Onboard all LIMS programs | Phase 5 |
| ITSM agent suite | Phase 5, only after the pilot gate |
| Laboratory agent suite | Discovery in 2028; separate risk assessment (laboratory operations data is out of the current scope) |

## 3. Phases

### Phase 0: Stabilise and secure the POC (Dec 2026, about 3 weeks)

**Scope:** the eight immediate actions in [02 §7](02-current-state-assessment.md#7-immediate-actions-before-any-review): rotate and remove the PAT; fail-closed and default-deny; route transcript mode through the dispatcher with a cap; stop policy-input flattening; Entra authentication on the API; remove demo endpoints and silent fallbacks; TLS verification and pinned images; policy tests and minimal CI.

**Also:** circulate the v2 documents to the boards as pre-reads; book review slots.

**Exit:** all Critical findings closed; CI green with gitleaks, `opa test` and Trivy; InfoSec agrees the POC may run in a sandbox with non-production data.

### Phase 1: Foundation (Jan–Mar 2027)

**Scope:**

- Action contracts and registry.
- Action Gateway (PEP) with the PEP-built policy input.
- Audit ledger and evidence store with SIEM export.
- Approval service (Teams).
- Identity and OBO to ADO.
- Baseline policy bundle with tests.
- BaseAgent hardening (budgets, timeouts, tracing, structured outputs) and the agent package specification; eval baselines for two agents; agents published as MCP tools.
- OpenTelemetry.
- IaC via Odysseus for dev and test.
- K0 schema-as-code.

**Reviews:** HLD and ADRs (Architecture Office), threat model and identity design (InfoSec, IAM), technology inventory (Technology Approval).

**Exit:**

- 100% of writes in test go through the PEP.
- The ledger invariant check (no execution without a decision) passes.
- Kill-switch drill done.
- ADRs accepted, or changes agreed.
- Hosting and Neo4j licensing decided.

### Phase 2: Knowledge automation for the pilot program (Feb–May 2027)

**Scope:** K1 (ADO Boards, Repos, PRs, Test Plans, Entra groups, AST) and K2 (SharePoint and wiki documents); security trimming; quality dashboard and curation queue; knowledge query service; Oracle MCP server in dev, usable from the IDE and Copilot Studio; facts service backed by Oracle.

**Exit:** freshness and completeness targets met; ACL trimming tests pass (including negative tests by SMEs); link precision ≥ 0.9 on auto-accepted edges ([08 §13](08-knowledge-graph-automation.md#13-quality-and-evaluation-of-the-graph)); the seed retired from all non-demo environments.

### Phase 3: Pilot with one LIMS program (Jun–Aug 2027)

**Pilot agents** (chosen for value versus risk):

1. **Work Item Constructor** (T2 with caps; T3 approval for bulk).
2. **Test Case Constructor** (T2).
3. **Support Agent** (T0/T1, read-heavy, high value for MTTR).

**Also:** the `implementation-brief` MCP prompt for IDE agents, which replaces the POC Prompt Engineer at T0. PR reviewer agents wait until Phase 4, after their precision is measured, to avoid PR noise.

**Activities:** two weeks of shadow mode, then execution; baseline and control measurement ([06 §6](06-governance-guardrails-evals-observability.md#6-value-measurement)); red-team exercise; independent penetration test; DPIA completed.

**Exit (decision point DP3):** pilot targets met; zero policy bypasses; no Critical or High pen-test findings open; DPIA approved; pilot program lead recommends scaling.

### Phase 4: Platform and interop (Sep–Dec 2027)

**Scope:**

- Sentinel MCP server for external agents (Copilot Studio, Foundry via the Odysseus module, IDE agents).
- A2A endpoint with ALMer Agent Cards.
- Agent 365 synchronisation.
- Policy-set self-service by owners (via pull requests).
- Multi-program tenancy.
- K3 (security and release sources) and K4 (runtime and ITSM).
- Reviewer agents if precision targets are met.
- Production environment.

**Exit (DP4):** at least three agent platforms integrated; at least three policy-set owners active; a second program onboarded without code changes (configuration only); SLOs met for 8 weeks.

### Phase 5: Scale and new domains (H1 2028)

All LIMS programs onboarded; the ITSM agent suite with ITISC and Service Quality Assurance; K5 institutional memory; laboratory-suite discovery with a separate risk assessment; FinOps reporting per program.

## 4. Team shape

The hackathon team built the POC alongside their day jobs. Org-level delivery needs **allocated capacity**. This is the main management decision.

| Role | FTE | Notes |
|---|---|---|
| Product owner | 0.5 | From the sponsoring organization; owns value metrics and the pilot relationship |
| Tech lead / architect | 1 | Owns HLD, ADRs and design reviews |
| Backend and agent engineers (Python) | 2–3 | Sentinel, runtime, agents |
| Data / knowledge engineer | 1 | Connectors, ontology, entity resolution, graph quality |
| Platform / DevOps engineer | 1 | IaC, pipelines, observability; can be shared with CoE Cloud Engineering |
| QA / evaluation engineer | 0.5–1 | Datasets, eval harness, red-team automation |
| Security champion | 0.2–0.5 | From InfoSec; threat models and reviews |
| Pilot SMEs | 2 × 10% (more during the pilot) | Labelling, feedback, acceptance |

**Total:** about 6–8 FTE in 2027.

## 5. Approvals and governance timeline

| When | Board | What we bring | What we need back |
|---|---|---|---|
| Dec 2026 (end P0) | GSC InfoSec | Findings closure, threat model draft | Sandbox approval |
| Jan–Feb 2027 | GSC Architecture Office | HLD, ADRs, LLD process | HLD approval; decisions on Q1–Q6 ([03 §15](03-target-architecture-hld.md#15-open-questions-for-the-architecture-office)) |
| Jan–Feb 2027 | Technology Approval | Technology inventory ([10 §5](10-approval-pack.md#5-technology-inventory)) | Approved components and versions |
| Feb 2027 | IAM, IT Tools | Identity design, app registrations, service hooks, Graph permissions | Consents and registrations |
| Apr–May 2027 | Data Privacy, Legal, Compliance | Data inventory, DPIA draft, AI Act and GxP positions | DPIA approval; classification confirmation |
| Jul 2027 | InfoSec, SOC, RISO | Pen test, red-team results, detections | Production go-live approval |
| Aug 2027 (DP3) | Sponsors | Pilot results against targets | Go / no-go and funding |

## 6. KPIs by phase

| Phase | KPIs |
|---|---|
| 0 | Critical findings closed; secret scanning active; CI green |
| 1 | 100% PEP coverage in test; ledger invariant 100%; 2 agents with eval baselines; ADRs accepted |
| 2 | Freshness, completeness and link-precision targets; ACL trimming tests at 100%; Oracle MCP latency p95 ≤ 500 ms |
| 3 | Pilot value targets ([06 §6](06-governance-guardrails-evals-observability.md#6-value-measurement)); zero bypasses; approval median under 4 business hours; weekly active users |
| 4 | ≥ 3 platforms integrated; second program onboarded by configuration; SLOs 8 weeks green |
| 5 | Programs onboarded; cost per governed action within budget; ITSM pilot started |

## 7. Risks and mitigations

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Team capacity not allocated | High | High | Make allocation the first sponsor decision; narrow pilot scope |
| Board lead times delay Phase 1 | Medium | Medium | Pre-reads in December; the approval pack; standing slot with the Architecture Office |
| Source permissions (service hooks, Graph consents) delayed | Medium | High | Request in Phase 1 week 1 via IT Tools and IAM |
| Neo4j licensing blocked | Medium | Medium | Decide in Phase 1 ([ADR-008](adr/ADR-008-knowledge-store.md)); keep data access behind the query service so the store is swappable |
| Poor linking hygiene in pilot program data | High | Medium | Data contracts; ADO branch policies; measure and report coverage as a program KPI |
| Platform features overlap (APIM, Agent 365) | Medium | Medium | Quarterly market check; keep Sentinel thin; integrate rather than duplicate |
| Model behaviour or cost changes | Medium | Medium | Model gateway; eval-gated upgrades; budgets |
| Scope creep (more agents, more sources) | High | Medium | Agent intake process ([06 §7](06-governance-guardrails-evals-observability.md#7-agent-lifecycle-and-operating-model)); three pilot agents only |

## 8. Decision points

| ID | When | Decision | Inputs |
|---|---|---|---|
| DP1 | End of Phase 0 | Sandbox use with real non-production data | InfoSec review |
| DP2 | End of Phase 1 | Proceed to pilot; hosting and licensing confirmed | Architecture and InfoSec approvals |
| DP3 | End of Phase 3 | Scale, pivot or stop | Pilot metrics; kill criteria ([01 §10](01-strategy-and-positioning.md#10-strategic-risks-and-killpivot-criteria)) |
| DP4 | End of Phase 4 | Org-wide rollout and ITSM suite funding | Phase 4 exit metrics |

## 9. Non-goals for 2027

- A general agent builder or chat UI.
- T4 (production-affecting) actions by agents.
- Ingestion of LIMS operational data (samples, results, patient or client data).
- Building the laboratory agent suite (discovery only, 2028).
- Fine-tuning or hosting our own models.
- Multi-cloud deployment.
- Replacing ADO, ITSM or documentation workflows.

## 10. Backlog seed (epics)

| # | Epic | Phase |
|---|---|---|
| E1 | POC hardening (Phase 0 items) | 0 |
| E2 | Identity: Entra auth, app roles, OBO to ADO | 1 |
| E3 | Action contracts and registry | 1 |
| E4 | Action Gateway (PEP) and policy input builder | 1 |
| E5 | Audit ledger, evidence store, SIEM export | 1 |
| E6 | Approval service (Teams; ADO later) | 1 |
| E7 | Baseline policy bundle, CI policy gates, shadow mode | 1 |
| E8 | BaseAgent hardening, agent package specification, agents as MCP tools | 1 |
| E9 | Eval harness and pilot datasets | 1–2 |
| E10 | Observability (OTel, dashboards, alerts) | 1 |
| E11 | IaC via Odysseus; dev, test, prod | 1–4 |
| E12 | Ingestion framework, landing zone, ADO connectors (K1) | 2 |
| E13 | Code AST enrichment | 2 |
| E14 | Document ingestion and extraction (K2) | 2 |
| E15 | Knowledge query service and Oracle MCP server | 2 |
| E16 | Facts service | 2 |
| E17 | Migrate three pilot agents; `implementation-brief` prompt | 2–3 |
| E18 | Omnibus app: governance console, approvals inbox, metrics, graph quality | 2–4 |
| E19 | Red-team suite and penetration test | 3 |
| E20 | Sentinel MCP server for external agents | 4 |
| E21 | A2A endpoint and Agent Cards | 4 |
| E22 | Agent 365 synchronisation | 4 |
| E23 | K3 security and release ingestion; K4 runtime and ITSM ingestion | 4 |
