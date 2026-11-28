# ADR-010: OpenTelemetry GenAI telemetry and eval gates

- Status: Proposed
- Date: 2026-11-26
- Deciders: Omnibus tech lead; DevOps; GSC InfoSec (evidence handling)
- Related: [06 §4–5](../06-governance-guardrails-evals-observability.md#4-evaluation-strategy)

## Context

The POC has no tracing, metrics or evals; quality claims are unmeasured. Agents need end-to-end traces (client → gateway → Sentinel → adapter), cost visibility, and regression protection for prompts, models and policies.

## Decision

1. Instrument with **OpenTelemetry**, using the GenAI semantic conventions for agent, model and tool spans plus Omnibus attributes. Export to **Azure Monitor / Application Insights**. Propagate W3C `traceparent` into ledger events.
2. **Prompts and outputs** are stored only in the encrypted evidence store; telemetry carries hashes and sizes.
3. **Eval harness:** Foundry evaluation SDK (agent evaluators) plus OSS (promptfoo or PyRIT for red-teaming), with versioned datasets and results stored with agent, prompt, model and dataset versions.
4. **Gates:** fast subset on pull requests; full suite on release; full suite plus red-team on model or prompt changes; thresholds from agent manifests.
5. Developer trace tooling (e.g., self-hosted Langfuse, or LangSmith) is optional and only with Data Privacy approval.

## Options considered

| Option | Verdict |
|---|---|
| **OTel to Azure Monitor plus eval gates** | Chosen: org-standard backend; vendor-neutral instrumentation |
| LangSmith as primary | SaaS data residency and lock-in concerns |
| Logging only | Rejected: no traces, no cost attribution, no regression control |

## Consequences

Instrumentation effort; GenAI conventions are still evolving (track their stability); dataset curation is ongoing work for SMEs.

## Revisit when

The organization standardizes on another observability platform.
