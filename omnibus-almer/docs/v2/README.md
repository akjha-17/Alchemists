# Omnibus ALMer v2 — Documentation Set

**Status:** Draft for review · **Date:** 26 Nov 2026 · **Supersedes:** hackathon-era docs in [`../`](../) (kept for history)

This set takes Omnibus ALMer from a hackathon proof of concept to an organization-level platform. It is written for the review bodies that must approve it (Architecture Office, Information Security, IAM, Technology Approval, Data Privacy, Legal, Compliance, SOC) and for the engineers who will build it.

## The direction in one paragraph

Omnibus ALMer v2 is **not another agent-building platform**. Copilot Studio, Microsoft Foundry and similar suites already cover that. Omnibus is the organization's **trust and context layer for agents**. It has two parts:

1. **Omnibus Sentinel** is a non-bypassable, fail-closed gateway for consequential agent actions on enterprise systems. It provides policy-as-code, delegated identity, human approvals and tamper-evident evidence.
2. **Omnibus Oracle** is a continuously built, permission-aware knowledge graph of the software delivery and operations estate.

Both are exposed through open protocols (MCP, A2A), so that *any* agent can use them: Copilot Studio, Foundry/Odysseus, IDE agents, or our own ALMer agents. ALMer itself shrinks to a small set of high-value, evaluated, workflow-first reference agents.

## Reading guide

| If you are… | Read first | Then |
|---|---|---|
| **The Omnibus team (start here)** | [11 Concepts explained](11-concepts-explained.md), [12 Demo playbook](12-demo-playbook.md) | [13 Demo environment plan](13-demo-environment-and-real-actions-plan.md), [14 Production-readiness change plan](14-production-readiness-change-plan.md) |
| Management / sponsor | [01 Strategy & positioning](01-strategy-and-positioning.md) | [09 Roadmap](09-roadmap-and-delivery-plan.md) |
| Architecture Office | [03 Target architecture (HLD)](03-target-architecture-hld.md) | [ADRs](adr/README.md), [04 LLD approach](04-lld-approach-and-contracts.md), [02 Current state](02-current-state-assessment.md) |
| Information Security / IAM / SOC | [05 Security architecture & threat model](05-security-architecture-and-threat-model.md) | [02 Current state](02-current-state-assessment.md) (findings register), [06 Governance & evals](06-governance-guardrails-evals-observability.md) |
| Technology Approval | [10 Approval pack](10-approval-pack.md) (technology inventory) | [ADRs](adr/README.md) |
| Data Privacy / Legal / Compliance | [10 Approval pack](10-approval-pack.md) (data inventory) | [05 §6 Data protection](05-security-architecture-and-threat-model.md#6-data-protection) |
| Engineers | [04 LLD approach & contracts](04-lld-approach-and-contracts.md) | [07 MCP & A2A](07-interoperability-mcp-a2a.md), [08 Knowledge graph automation](08-knowledge-graph-automation.md) |

## Document map

| # | Document | Purpose |
|---|---|---|
| 01 | [Strategy & positioning](01-strategy-and-positioning.md) | What we aimed for, what exists, what it should be, what we must not do; market context as of Nov 2026 |
| 02 | [Current-state assessment](02-current-state-assessment.md) | Honest as-built review of the POC, with a findings register and readiness scorecard |
| 03 | [Target architecture (HLD)](03-target-architecture-hld.md) | Context, containers, key flows, data, deployment, NFRs, extensibility |
| 04 | [LLD approach & core contracts](04-lld-approach-and-contracts.md) | How we run HLD/LLD; action, policy, audit, approval and agent-package contracts |
| 05 | [Security architecture & threat model](05-security-architecture-and-threat-model.md) | Identity, authorization, data protection, OWASP Agentic Top 10 mapping, MCP/A2A threats |
| 06 | [Governance, guardrails, evals & observability](06-governance-guardrails-evals-observability.md) | Policy lifecycle, risk tiers, guardrail layers, evaluation strategy, telemetry, value measurement |
| 07 | [Interoperability: MCP & A2A](07-interoperability-mcp-a2a.md) | How Omnibus plugs into Copilot Studio, Foundry/Odysseus, IDE agents and other agents |
| 08 | [Knowledge graph automation](08-knowledge-graph-automation.md) | Replacing the static seed with continuous, governed ingestion of institutional knowledge |
| 09 | [Roadmap & delivery plan](09-roadmap-and-delivery-plan.md) | Phases, exit criteria, approval gates, team, KPIs, risks |
| 10 | [Approval pack](10-approval-pack.md) | Per-board concerns and evidence, data inventory, technology inventory, FAQ |
| 11 | [Concepts explained](11-concepts-explained.md) | Plain-language study guide to every technology and idea in this set, with "say it like this" lines |
| 12 | [Demo playbook](12-demo-playbook.md) | Leadership demo: storyline, click path, personas, metrics, runbook, Q&A |
| 13 | [Demo environment, real actions and MCP plan](13-demo-environment-and-real-actions-plan.md) | Mirroring the synthetic LIMS program in Azure DevOps; real Sentinel actions; MCP wrappers; effort |
| 14 | [Production-readiness change plan](14-production-readiness-change-plan.md) | Post-demo code changes by track and file, plus a week-by-week study plan |
| — | [Architecture Decision Records](adr/README.md) | Decisions proposed for Architecture Office sign-off |

## What changed on 28 Nov 2026

- **ALMer agents keep the deterministic `BaseAgent` pipeline** (plan in code, one model call). A workflow engine (LangGraph or Microsoft Agent Framework) is used only for multi-step chains, and agents are exposed as MCP tools ([ADR-002](adr/ADR-002-agent-orchestration-framework.md), revised).
- **The Omnibus app stays a destination** for demos and power users, and is also the governance console ([ADR-001](adr/ADR-001-positioning-governance-and-context-layer.md), revised).
- **No auth changes before the leadership demo.** Identity work is planned in [14](14-production-readiness-change-plan.md) Track C.
- **New:** docs 11–14 and [`scripts/demo_preflight.py`](../../scripts/demo_preflight.py).

## Naming and glossary

The project names collide with real products, so **always qualify them**: write *Omnibus Sentinel*, never just "Sentinel", because the SOC runs *Microsoft Sentinel*. Likewise write *Omnibus Oracle*, never just "Oracle".

| Term | Meaning |
|---|---|
| **Omnibus Sentinel** | Action control plane: Action Gateway (PEP), policy engine, facts service, approvals, adapters, audit ledger |
| **Omnibus Oracle** | Knowledge plane: ingestion, knowledge graph, query service, MCP/GraphQL access |
| **ALMer agents** | Omnibus's own reference agents (workflow-first, versioned packages with evals) |
| **PEP / PDP / PIP** | Policy Enforcement Point (Action Gateway) / Policy Decision Point (OPA) / Policy Information Point (facts service) |
| **Action contract** | Versioned definition of an action an agent may request: schema, risk tier, required facts, adapter |
| **Risk tier (T0–T4)** | Impact class of an action that drives approvals and limits (see [06 §2](06-governance-guardrails-evals-observability.md#2-risk-tiers-and-approval-matrix)) |
| **OBO** | OAuth 2.0 On-Behalf-Of: acting with the requesting user's delegated permissions |
| **MCP** | Model Context Protocol: standard for agents to discover and call tools and context (spec 2026-07-28) |
| **A2A** | Agent2Agent protocol: standard for agent-to-agent task delegation (v1.0) |
| **HITL** | Human-in-the-loop approval |
| **Program** | A delivery program (e.g., a LIMS program); the tenancy unit for data, policies and budgets |

## Conventions

- Docs-as-code: Markdown plus Mermaid diagrams in this repo, changed by pull request and reviewed by the owners in each document header.
- Decisions are recorded as ADRs ([`adr/`](adr/README.md)). A document that contradicts an accepted ADR is wrong until the ADR is superseded.
- Statements about external products carry a date and source link. Re-verify them at each phase gate, because this market moves monthly.
- Targets marked *planning assumption* are proposals for the review boards to confirm, not commitments.
