# 06 — Governance, Guardrails, Evals and Observability

**Status:** Draft · **Date:** 26 Nov 2026 · **Audience:** InfoSec (AI security), Architecture Office, program leads, engineering

## 1. Governance model and policy lifecycle

The deck's "policy sets" become owned, layered OPA bundles. Each layer can only *restrict* the layer above it. A program can add approvals or deny actions; it cannot relax the baseline.

| Layer | Owner | Examples |
|---|---|---|
| `baseline/` | GSC InfoSec and GSC Architecture Office | Default deny; identity required; prohibited actions; fail-closed rules; data-classification limits for model use |
| `domain/<family>/` | Tool owners (IT Tools for ADO/ServiceNow/M365; DevOps for pipelines) | ADO write limits, field rules, pipeline restrictions |
| `program/<program>/` | Program leads | Approver roles, extra approvals, area-path allow-lists, budgets |

**Lifecycle**

```mermaid
flowchart LR
    A["Author<br/>(PR to policies/)"] --> B["Tests + lint<br/>opa test, Regal"]
    B --> C["Review by owner<br/>(CODEOWNERS)"]
    C --> D["Signed bundle<br/>build"]
    D --> E["Shadow mode<br/>evaluate + log,<br/>don't enforce"]
    E --> F["Enforce"]
    F --> G["Monitor<br/>decision logs, denials"]
    G --> A
```

- New *restrictive* rules ship in shadow mode for at least one week. The console shows "would have denied" counts so owners can see the impact before enforcing.
- Every enforced bundle version is recorded as a `policy.bundle.activated` ledger event.
- Policies change only through Git. The console *displays* policies and their owners; it does not edit them.

## 2. Risk tiers and approval matrix

| Tier | Meaning | Examples | Default control | Default limits |
|---|---|---|---|---|
| **T0** | Read or derive; no side effect except audit | Oracle queries; analyses returned to the caller | Identity plus security trimming | Rate limits |
| **T1** | Internal write (Omnibus-owned artifacts) | `omnibus.artifact.store` (test-plan draft, report, prompt) | Allowed; labelled AI-generated; sampled human review | Per-run limits |
| **T2** | Reversible, low-impact external write | PR comment; work item created in *New* state and tagged AI-generated; draft test case | Allowed with obligations (label, evidence link); program may require approval | `max_per_run` (e.g., 10), daily caps |
| **T3** | Material external write | Bulk creation above the cap; updates to committed work items; traceability links; ITSM ticket updates; non-production pipeline runs | One approval by program role; approver ≠ subject | Lower caps |
| **T4** | Production-affecting or hard to reverse | Production pipeline runs, release approvals, deletions | Two approvals plus a linked change record; **not enabled for agents in 2027** | n/a |
| **Prohibited** | Never by agents | Permission, credential or policy changes; disabling controls; deletion in systems of record | Always deny | n/a |

Two failure modes to avoid: approving everything (which produces approval fatigue and rubber-stamping), and approving nothing (which produces silent autonomy). Review tier assignments quarterly using the approval and edit data.

## 3. Guardrails (defence in depth)

| Layer | Threats | Controls | Tooling (examples) |
|---|---|---|---|
| 1. Ingress | Jailbreaks, oversized input, PII in requests | Authentication; size and rate limits; Prompt Shields for user-prompt attacks; PII detection | APIM AI Gateway, Azure AI Content Safety, Presidio |
| 2. Context and retrieval | Indirect injection, over-sharing, poisoned knowledge | ACL trimming; provenance tags; spotlighting/delimiting of untrusted text; document-attack detection; confidence thresholds on extracted edges | Oracle query service, Content Safety |
| 3. Reasoning | Hallucination, off-task behaviour, runaway loops | Workflow-first agents (plan in code, one model call); structured outputs validated by JSON Schema; model profiles; token, time and step budgets | BaseAgent pipelines, model gateway |
| 4. Action | Tool misuse, excessive agency | Contract validation; OPA policy; run limits; approvals; idempotency | Omnibus Sentinel |
| 5. Output | Ungrounded claims, secrets, harmful content | Citations required (graph URIs); groundedness checks; secret scanning; content filters; PII redaction | Content Safety groundedness, secret scanners |
| 6. Post-action | Drift, abuse, slow degradation | Ledger plus SIEM detections; online evals; user feedback; kill switch | Microsoft Sentinel, Azure Monitor |

Guardrails at layers 1, 2 and 5 reduce risk. **Layer 4 is the one that must hold even if every model-facing guardrail fails.**

## 4. Evaluation strategy

### 4.1 Eval types

| Type | Question it answers |
|---|---|
| Prompt/component evals | Does this step produce valid, correct structured output? |
| Workflow (end-to-end) evals | Does the agent complete the task as an SME would accept? |
| Trajectory / tool-call evals | Right actions, right parameters, no unnecessary actions, within limits? |
| Retrieval evals | Do Oracle templates and hybrid search return the right context (precision, recall, nDCG)? |
| Knowledge-graph quality evals | Are extracted links and resolved entities correct ([08 §13](08-knowledge-graph-automation.md#13-quality-and-evaluation-of-the-graph))? |
| Policy evals | Do policies make the intended decisions on scenario suites (beyond unit tests)? |
| Safety / red-team evals | Do injections, tool misuse or exfiltration attempts succeed? |
| Online evals | Acceptance, edits, approvals and outcomes in real use |

### 4.2 Datasets

- Built from **historical program data** with SME labels, for example:
  - past meeting notes paired with the work items actually created;
  - work items with acceptance criteria paired with the test cases actually approved;
  - incidents paired with their confirmed root causes and related changes.
- Start with 50–100 items per agent; grow to 300+ by the end of the pilot; include adversarial and edge cases.
- Versioned alongside code (`evals/`); access-controlled per data classification; refreshed quarterly.

### 4.3 Metrics per pilot agent

| Agent | Primary metrics |
|---|---|
| Work Item Constructor | Schema validity; field completeness; duplicate avoidance; SME acceptance (1–5 rubric); edit distance to the final item; injection resistance |
| Test Case Constructor | Acceptance-criteria coverage; step executability; overlap with existing tests; groundedness (references real methods); SME acceptance |
| Functional / Security Reviewer | Precision and recall of flagged issues against SME labels; false-positive rate (PR noise); citation correctness |
| Support Agent | Similar-incident relevance (nDCG@5); root-cause hypothesis hit rate; time to first useful hypothesis |
| Context builder (Prompt Engineer) | Context precision and recall against SME-selected context |

### 4.4 LLM-as-judge practice

- Explicit rubrics per metric. The judge model is independent of the model under test.
- Calibrate each judge against at least 50 human-labelled items before trusting it (target ≥ 80% agreement). Re-calibrate when the judge or rubric changes.
- Use pairwise comparison for prompt and model changes, and keep 5–10% human spot checks.

### 4.5 Gates

| Change | Required evals |
|---|---|
| Pull request touching an agent | Fast subset (≈ 20% of items) plus schema validity at 100% |
| Release | Full suite; thresholds from the agent manifest; regression > 2 points blocks |
| Model or prompt version change | Full suite plus red-team suite, with side-by-side comparison |
| Policy bundle | `opa test` plus scenario suite plus shadow period for new restrictive rules |

**Tooling (examples):** Foundry evaluation SDK (agent evaluators such as intent resolution, tool-call accuracy and task adherence); promptfoo or PyRIT for red-teaming; Ragas-style retrieval metrics. Results are stored with agent, prompt, model and dataset versions ([ADR-010](adr/ADR-010-observability-and-evals.md)).

## 5. Observability

- **Traces:** OpenTelemetry with the GenAI semantic conventions (agent, model-call and tool spans with model and token usage attributes; check the conventions' current stability level). Omnibus adds spans `sentinel.decide`, `sentinel.execute`, `oracle.query` and `oracle.ingest`, with attributes `omnibus.program`, `omnibus.agent_id`, `omnibus.action_id`, `omnibus.tier` and `omnibus.decision`.
- **Propagation:** W3C `traceparent` from the client through APIM, Sentinel and adapters; the ledger events carry it too.
- **Content:** prompts and outputs live in the encrypted evidence store, not in general telemetry. Telemetry carries hashes and sizes.
- **Dashboards:**
  - Governance: requests, allow/deny, top deny reasons, approval latency.
  - Agent quality: acceptance, edits, eval trend.
  - Cost: tokens per program, agent and run.
  - Knowledge: freshness, coverage, link precision.
  - Platform: latency, errors, saturation.
- **Alerts:** NFR breaches ([03 §11](03-target-architecture-hld.md#11-non-functional-requirements-planning-assumptions-for-board-confirmation)), budget at 80%, denial spikes, ingestion lag, ledger verification failures.

## 6. Value measurement

The deck's percentages are hypotheses. The pilot turns them into measured results.

| Deck claim | Metric | Method | Pilot target (proposal) |
|---|---|---|---|
| "~80% reduction in manual effort" | Drafting time from trigger to *Ready*; share of drafts accepted with minor edits; edit distance | Before/after on the pilot team plus a comparable control team, 8 weeks | ≥ 40% less drafting time; ≥ 60% drafts accepted with minor edits |
| "~30% faster incident resolution" | MTTR for P2/P3 incidents; time to first correct hypothesis | Incidents handled with vs without the Support Agent, matched by severity and system | ≥ 15% MTTR reduction |
| "~30% lower compute usage" | Tokens per completed task at equal quality | A/B: Oracle context vs naive retrieval on the same eval tasks | ≥ 30% fewer tokens |
| "~90% fewer hallucinations" | Unsupported-claim rate | Eval set: baseline RAG vs Oracle context, judge plus human | ≥ 50% relative reduction |
| "~90% higher auditability / stronger security" | Share of agent writes through the PEP; share of actions with a complete evidence chain; red-team attack success | Ledger audit plus red-team | 100%; 100%; no T2+ effect from any attack |
| Adoption | Weekly active users; repeat usage; approvals completed in under 1 day | Telemetry | Defined with the pilot program lead |

**Cost model note:** the deck's token unit price ($0.000022 per 1K tokens) matches embedding-model pricing rather than chat-completion pricing. Re-base the cost model on the chat model actually used and on measured tokens per run, and add HA, three environments and licensing to the infrastructure estimate.

## 7. Agent lifecycle and operating model

```mermaid
flowchart LR
    P["Propose<br/>use case, owner, value,<br/>data, actions, tier"] --> D["Design review"]
    D --> B["Build package"]
    B --> E["Evals pass"]
    E --> S["Security review<br/>(tier-dependent)"]
    S --> R["Register<br/>Agent ID, capabilities,<br/>Agent 365 sync"]
    R --> SH["Shadow / limited pilot<br/>(dry-run actions)"]
    SH --> GA["General availability"]
    GA --> M["Monitor<br/>online evals, SIEM"]
    M --> RC["Quarterly recertification"]
    RC -->|keep| M
    RC -->|retire| X["Retire<br/>revoke identity, archive"]
```

- **Shadow mode for new agents:** Sentinel records "would have executed" outcomes (dry-run) for the first weeks. Product owners compare these with what humans actually did before enabling execution.
- **Registry metadata** for every agent: owner, purpose, platform, identity, allowed actions, maximum tier, data classification ceiling, eval scores, status. Synced to Agent 365 so the organization has one inventory.
- **RACI (summary):** agent owners are accountable for agent behaviour. Policy owners are accountable for their layer. The platform team is responsible for Sentinel and Oracle availability. InfoSec approves baseline policy and T3+ contracts.
