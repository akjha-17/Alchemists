# Architecture Decision Records

Decisions proposed for Omnibus ALMer v2. Status values: *Proposed* → *Accepted* / *Rejected* → *Superseded by ADR-NNN*. The GSC Architecture Office accepts ADRs at phase gates; the tech lead may accept ADRs that stay inside an accepted HLD.

| ADR | Title | Status |
|---|---|---|
| [ADR-001](ADR-001-positioning-governance-and-context-layer.md) | Position Omnibus as a governance and context layer, not an agent-building platform | Proposed |
| [ADR-002](ADR-002-agent-orchestration-framework.md) | Keep the deterministic BaseAgent pipeline; workflow engine only for multi-step chains (revised 28 Nov) | Proposed |
| [ADR-003](ADR-003-fail-closed-pep-and-authoritative-facts.md) | Fail-closed, non-bypassable PEP with authoritative policy facts | Proposed |
| [ADR-004](ADR-004-policy-engine-opa.md) | Open Policy Agent as the policy decision point | Proposed |
| [ADR-005](ADR-005-audit-ledger.md) | Append-only, hash-chained audit ledger separate from the knowledge graph | Proposed |
| [ADR-006](ADR-006-identity-and-delegation.md) | Entra ID, Entra Agent ID and On-Behalf-Of delegation; no PATs | Proposed |
| [ADR-007](ADR-007-mcp-and-a2a-interfaces.md) | MCP as the primary interface, A2A for agent peers, GraphQL for UI | Proposed |
| [ADR-008](ADR-008-knowledge-store.md) | Neo4j (Enterprise/Aura) as the knowledge store, behind a query service | Proposed |
| [ADR-009](ADR-009-event-driven-ingestion.md) | Event-driven ingestion with landing zone and reconciliation | Proposed |
| [ADR-010](ADR-010-observability-and-evals.md) | OpenTelemetry GenAI telemetry and eval gates | Proposed |
| [ADR-011](ADR-011-model-access-via-gateway.md) | Model access only via the gateway to approved Azure endpoints | Proposed |
| [ADR-012](ADR-012-hosting-and-iac.md) | Azure hosting via Odysseus Terraform modules | Proposed |

## Template

```markdown
# ADR-NNN: Title

- Status: Proposed | Accepted | Rejected | Superseded by ADR-NNN
- Date: YYYY-MM-DD
- Deciders: <roles>
- Related: <docs, ADRs>

## Context
What forces are at play; what is true today.

## Decision
What we will do, stated so that it can be checked.

## Options considered
Each option with why it was chosen or rejected.

## Consequences
Positive, negative, and follow-up work.

## Revisit when
Concrete triggers that would reopen this decision.
```
