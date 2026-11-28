# ADR-003: Fail-closed, non-bypassable PEP with authoritative policy facts

- Status: Proposed
- Date: 2026-11-26
- Deciders: Omnibus tech lead; GSC InfoSec; GSC Architecture Office
- Related: [02 findings C3, C4, C5, H1, H2](../02-current-state-assessment.md#5-findings-register), [04 §4](../04-lld-approach-and-contracts.md#4-core-contracts)

## Context

In the POC:

- the policy check allows when OPA is unreachable;
- the actions policy allows any unknown agent;
- one agent writes to ADO without going through the dispatcher;
- policy inputs (`qa_approved`, `coverage`, `critical_vulnerabilities`) are supplied by the requester and can even overwrite `source_agent` and `action_type`.

A governance layer with these properties provides no assurance.

## Decision

1. The **Action Gateway is the only path** to write adapters. This is enforced in code (import rules), identity (only Sentinel holds write scopes or OBO consent) and network (egress controls where feasible).
2. **Default deny.** An action is allowed only if an active, verified agent holds the capability, the contract permits it and no deny rule fires.
3. **Fail closed.** If the PDP, ledger or required facts are unavailable or stale, the action is denied or queued for retry, never executed.
4. **The PEP builds the policy input** from validated tokens (actor, subject), the registry and the facts service. Each fact carries `source` and `as_of`. Requester data appears only under `action.params`.
5. **Write-ahead evidence.** `requested` and `decided` ledger events are durable before execution.

## Options considered

| Option | Verdict |
|---|---|
| Policy checks inside each agent | Rejected: bypassable; inconsistent |
| Gateway RBAC only (APIM tool allow-lists) | Insufficient: no domain facts or approvals; kept as an outer layer |
| Fail-open with alerting | Rejected: an attacker can disable governance by disrupting the PDP |

## Consequences

- Sentinel availability is on the critical path for agent writes, though not for business operations. This needs HA and SLOs.
- The facts service needs freshness guarantees; stale facts produce denials, which must be visible in the console.

## Revisit when

Never for the fail-closed principle. Mechanisms (for example the queueing strategy) may change.
