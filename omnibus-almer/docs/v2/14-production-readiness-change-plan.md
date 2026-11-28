# 14 — Production-Readiness Change Plan (post-demo study companion)

**For:** the Omnibus team. **When:** after the leadership demo. Nothing here should be done before it.
**How to read it:** each track lists the code changes, the file(s), which finding it fixes (IDs from [02 §5](02-current-state-assessment.md#5-findings-register)), what to learn first (sections of [11 Concepts](11-concepts-explained.md)), and a size: **S** = a day or less, **M** = 2–5 days, **L** = 1–3 weeks.

---

## Track A — Make governance real (Omnibus Sentinel core)

| # | Change | Files | Fixes | Learn first | Size |
|---|---|---|---|---|---|
| A1 | Fail closed: if OPA errors or is unreachable, **deny** (or queue) instead of allow | `core/policy_service.py`, `integrations/opa.py` | C3 | D3 | S |
| A2 | `default allow := false`; unknown agents are denied; external agents must be registered with allowed actions | `opa/policies/actions.rego`, `api/actions.py` | C4 | D1, D2 | S |
| A3 | Sentinel builds the policy input itself: request data only under `input.action.params`; facts looked up from the graph (a first "facts service") | `core/action_dispatcher.py`, new `core/facts_service.py`, Rego updates | H1, H2 | D2 | M |
| A4 | Action contracts: a YAML/JSON Schema per action, validated at dispatch, replacing the hard-coded map | new `contracts/`, `models.py`, `core/action_dispatcher.py` | H2 | doc 04 §4.1 | M |
| A5 | Policy unit tests (`*_test.rego`), Regal lint, run in CI | `opa/policies/`, pipeline YAML | H2, L1 | D1 | S |
| A6 | Approvals: high-risk actions become *pending*; approve in the app (later Teams); Sentinel executes after approval | new `core/approval_service.py`, PostgreSQL, UI page | — | B6, D4 | L |
| A7 | Kill switch: agent status in the registry, checked by policy | `api/agent_registry.py`, Rego | H6 | D9 | S |

## Track B — Evidence you could hand to an auditor

| # | Change | Files | Fixes | Learn first | Size |
|---|---|---|---|---|---|
| B1 | Write the audit record **before** executing (requested → decided → executed); never swallow audit write failures | `agents/base_agent.py`, `core/audit_service.py` | H3 | D5 | S–M |
| B2 | Move audit out of Neo4j into an append-only, hash-chained ledger (PostgreSQL), with prompts and outputs in encrypted storage | new `ledger/` module | H3 | D5, ADR-005 | L |
| B3 | Export security-relevant events to Microsoft Sentinel (SIEM) | ledger relay | — | Part H | M |

## Track C — Identity (needs IAM; the part we're deliberately not touching before the demo)

| # | Change | Files | Fixes | Learn first | Size |
|---|---|---|---|---|---|
| C1 | Entra sign-in in the UI (MSAL) and token validation on every API route; app roles | `main.py` (auth dependency), `frontend/src/lib/api.ts` | C2 | Part E | M |
| C2 | Act **on behalf of the user** in ADO (OBO); remove PATs | `integrations/azure_devops.py` | C1, H4 | Part E (OBO) | M–L |
| C3 | Every agent that may request actions has an identity (Entra Agent ID); the registry requires it | `api/agent_registry.py`, `api/actions.py` | C4, H6 | Part E | L |
| C4 | MCP endpoints authenticated per the MCP authorization spec, behind APIM | MCP mount in `main.py` | — | C1, C4 | M–L |

## Track D — Reliability and hygiene

| # | Change | Files | Fixes | Learn first | Size |
|---|---|---|---|---|---|
| D1 | No silent fallbacks: demo data or mock LLM only with an explicit `DEMO_MODE=true`; fix the LLM fallback logic | `core/graph_service.py`, `core/llm_service.py`, `integrations/azure_devops.py` | M1, H5 | — | S |
| D2 | Async Neo4j and OpenAI clients, with timeouts and retries | `core/graph_service.py`, `core/llm_service.py` | M2 | — | M |
| D3 | Remove `verify=False`; trust the corporate CA bundle instead (already set up in `backend/.certs/`) | `integrations/azure_devops.py` | H4 | — | S |
| D4 | Demo-only endpoints (inject/clear findings) behind `DEMO_MODE` | `api/graph.py` | H7 | — | S |
| D5 | Structured outputs (JSON Schema) for the Work Item Constructor instead of regex parsing | `agents/wi_constructor.py`, `data/prompt_templates.py` | M3 | A3 | S–M |
| D6 | Containers: non-root, no `--reload`, pinned image versions, no default passwords, no published DB ports | Dockerfiles, `docker-compose.yml` | M4 | — | S |
| D7 | BaseAgent hardening: per-step timeouts, token budgets, OpenTelemetry spans, idempotency keys on actions | `agents/base_agent.py` | — | B2, F2 | M |

## Track E — Knowledge automation

Replace the seed with live ingestion, starting with one program: ontology as code, ADO connector, landing zone, documents. Detail in [08](08-knowledge-graph-automation.md), phases K0–K2. Size **L**.
The demo replay ([13](13-demo-environment-and-real-actions-plan.md)) is a stepping stone: its `writeback` gives nodes real `ado_id`/`ado_url` values, which is what a live connector would also produce.

## Track F — Interoperability hardening

The MCP wrappers built for the demo get authentication (C4), deployment behind APIM, registration in Copilot Studio and the Odysseus Foundry module, and an A2A endpoint. Detail in [07](07-interoperability-mcp-a2a.md). Size **M–L**.

## Track G — Quality

Golden datasets and an eval harness for the three pilot agents, with CI gates; OpenTelemetry tracing to Azure Monitor. Detail in [06 §4–5](06-governance-guardrails-evals-observability.md#4-evaluation-strategy). Size **M**.

## Track H — Platform

Terraform through Odysseus, dev/test/prod environments, CI/CD with security scans. Detail in [ADR-012](adr/ADR-012-hosting-and-iac.md). Size **L**.

---

## Suggested order after the demo

1. **D1, D3, D4, D6, A1, A2, A5, B1.** Small, high value, no new infrastructure.
2. **A3, A4, D5, D7.** Contracts and facts; still no new infrastructure.
3. **C1–C2 with IAM.** Identity, the biggest review item.
4. **A6, B2, G.** Approvals, ledger, evals: needs PostgreSQL and a CI pipeline.
5. **E, F, H.** Per the roadmap ([09](09-roadmap-and-delivery-plan.md)).

---

## Study plan (2–4 hours a week)

| Week | Read | Then try |
|---|---|---|
| 1 | Concepts Parts A and B; re-read `agents/base_agent.py` with B2/B3 in mind | Compute tokens per run from the Audit Trail for each agent |
| 2 | Concepts Part C; the [MCP 2026-07-28 release post](https://blog.modelcontextprotocol.io/posts/2026-07-28/); the [A2A v1.0 announcement](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year) | Connect VS Code to the Omnibus MCP server (after doc 13 step 2) |
| 3 | Concepts Part D; [OPA documentation](https://www.openpolicyagent.org/docs/) (policy language basics) | Write one `*_test.rego` for `actions.rego` and run `opa test` |
| 4 | Concepts Part E; Microsoft Learn: [OAuth 2.0 On-Behalf-Of flow](https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-on-behalf-of-flow), [Entra Agent ID – what's new](https://learn.microsoft.com/en-us/entra/agent-id/whats-new-agent-id), [Agent 365 overview](https://learn.microsoft.com/en-gb/microsoft-agent-365/overview) | Sketch how a Work Item Constructor call would carry your identity to ADO |
| 5 | Concepts Part F; [OpenTelemetry GenAI conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/); doc 06 | Write 10 golden test items for the Test Case Constructor |
| 6 | Doc 03 (HLD), doc 08 (knowledge graph automation); [APIM AI Gateway](https://techcommunity.microsoft.com/blog/integrationsonazureblog/ai-gateway-tier-of-api-management-now-in-public-preview/4540170) | Explain the container diagram to a teammate without notes |
| 7 | Doc 05 skim; [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/); the ADRs | Pick three OWASP items and explain how Omnibus handles each |
