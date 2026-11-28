# ADR-005: Append-only, hash-chained audit ledger separate from the knowledge graph

- Status: Proposed
- Date: 2026-11-26
- Deciders: Omnibus tech lead; GSC InfoSec; Compliance
- Related: [02 finding H3](../02-current-state-assessment.md#5-findings-register), [04 §4.5](../04-lld-approach-and-contracts.md#45-ledger-event)

## Context

The POC writes `AgentExecution` nodes into the same Neo4j that holds the knowledge graph. They are mutable, written after execution, best-effort (failures are swallowed) and truncated. Auditors, compliance and the SOC need records that are complete, tamper-evident and access-controlled separately from operational data.

## Decision

1. **Ledger in PostgreSQL**, in a separate database or schema with an insert-only role (no UPDATE or DELETE grants for application identities).
2. Events use the **CloudEvents** envelope with hash chaining (`ledgerprevhash`, `ledgerhash`). They are written **in the same transaction** as the action state change (write-ahead plus transactional outbox).
3. **Evidence** (prompts, outputs, approval previews) is encrypted in **immutable Blob storage** (WORM, legal hold capable) and referenced by pointer plus hash.
4. A **daily anchor** of the chain head goes to the immutable store and the SIEM. A nightly job verifies chain integrity and the invariant "no execution without a decision".
5. Security-relevant events are exported to **Microsoft Sentinel**.

## Options considered

| Option | Verdict |
|---|---|
| **PostgreSQL plus hash chain plus WORM anchor** | Chosen: transactional with action state; simple; open |
| Azure SQL Database ledger tables | Good alternative with native tamper evidence; choose it if the organization prefers SQL Server |
| Azure Confidential Ledger | Strong guarantees; higher cost and complexity; consider for regulated programs if required |
| Keep in Neo4j | Rejected: mutable, mixed with knowledge, wrong access model |
| Log Analytics only | Rejected as source of truth: not transactional with actions; retention cost; kept as an analytics copy |

## Consequences

Separate auditor access path; retention and storage cost; verification job and alerting; evidence redaction procedures for data-subject requests.

## Revisit when

Compliance requires an external notarization or confidential-ledger service.
