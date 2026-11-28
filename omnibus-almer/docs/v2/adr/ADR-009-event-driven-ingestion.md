# ADR-009: Event-driven ingestion with landing zone and reconciliation

- Status: Proposed
- Date: 2026-11-26
- Deciders: Omnibus tech lead; CoE Cloud Engineering
- Related: [08 §5](../08-knowledge-graph-automation.md#5-pipeline-architecture)

## Context

The POC graph is a static seed. The goal is freshness in minutes, correctness guaranteed by reconciliation, the ability to rebuild after schema or model changes, and low operational weight for a small team.

## Decision

1. **Connectors** capture changes via service hooks and webhooks (signature-verified) and delta queries (e.g., Microsoft Graph). They emit CloudEvents.
2. **Azure Service Bus** (sessions for per-entity ordering) and **Event Grid** for fan-out.
3. **Immutable landing zone** (ADLS Gen2) for raw payloads with metadata; 90-day rolling retention plus snapshots at schema migrations.
4. **Idempotent graph writer** keyed by canonical URIs, with provenance and ACLs.
5. **Nightly reconciliation** per source; **replay** from the landing zone; dead-letter queues with alerting.
6. Workers on Container Apps or AKS; backfill and reconciliation as scheduled jobs.

## Options considered

| Option | Verdict |
|---|---|
| Nightly batch ETL only | Rejected: freshness |
| Database CDC from sources | Not available for SaaS sources |
| Full data platform (Fabric, Databricks) | Overkill for now; may feed analytics later |
| Kafka | Not needed at this scale; Service Bus suffices |

## Consequences

Event infrastructure to operate; webhook endpoints to secure; rate-limit-aware connectors; replay tooling.

## Revisit when

Volume or fan-out exceeds Service Bus comfort, or the organization offers a managed streaming platform.
