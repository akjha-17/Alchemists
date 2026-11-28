# ADR-004: Open Policy Agent as the policy decision point

- Status: Proposed
- Date: 2026-11-26
- Deciders: Omnibus tech lead; GSC InfoSec; Technology Approval
- Related: [04 §4.4](../04-lld-approach-and-contracts.md#44-policy-sketch-rego-v1-and-tests), [06 §1](../06-governance-guardrails-evals-observability.md#1-governance-model-and-policy-lifecycle)

## Context

Policies must be expressive (facts, tiers, limits, obligations), testable, owned by several teams, versioned and auditable. The POC already uses OPA with Rego v1 syntax, but with an unpinned `:latest` image and no tests. OPA remains an active CNCF graduated project with regular 1.x releases through 2026 ([releases](https://github.com/open-policy-agent/opa/releases)).

## Decision

1. OPA 1.x as a **sidecar** to the Action Gateway, with a pinned version and image digest and a quarterly upgrade cadence.
2. **Signed bundles** per policy layer (baseline, domain, program), built in CI and served from storage. Signature verification is enforced.
3. Mandatory **`opa check --strict`, Regal lint and `opa test --coverage`** gates; shadow mode for new restrictive rules.
4. **Decision logs** (with masking) shipped to Microsoft Sentinel; every bundle activation recorded in the ledger.
5. Row-level knowledge trimming is done by the query service with ACL predicates, not by calling OPA per row.

## Options considered

| Option | Verdict |
|---|---|
| **OPA / Rego** | Chosen: general-purpose, data-rich decisions; mature tooling; team familiarity |
| Cedar | Good for authorization with formal analysis; less suited to fact-heavy decisions with obligations; reconsider if non-engineer authoring becomes key |
| OpenFGA (relationship-based) | Good for relationship permissions; not a general policy engine; possible future complement for knowledge ACLs |
| APIM policies only | Transport-level; kept as the outer layer |
| Custom code | Rejected: untestable by policy owners, unauditable |

## Consequences

Rego skills for policy owners (training, templates); bundle build and signing pipeline; versioned policy releases.

## Revisit when

The organization standardizes on another policy engine; policy authoring by non-engineers becomes a hard requirement.
