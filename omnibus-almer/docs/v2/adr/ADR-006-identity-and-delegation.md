# ADR-006: Entra ID, Entra Agent ID and On-Behalf-Of delegation; no PATs

- Status: Proposed
- Date: 2026-11-26
- Deciders: Omnibus tech lead; IAM team; GSC InfoSec
- Related: [05 §3–4](../05-security-architecture-and-threat-model.md#3-identity-architecture), [02 findings C1, C2, C4, H4](../02-current-state-assessment.md#5-findings-register)

## Context

The POC has no authentication. Agents identify themselves with a free-text name, and every ADO write uses a single PAT. That gives no per-user accountability in ADO, creates a confused-deputy risk, and puts a long-lived secret in configuration. Entra Agent ID and Agent 365 are now GA.

## Decision

1. **Users:** Entra ID (OIDC) with MFA and Conditional Access; app roles per [05 §4](../05-security-architecture-and-threat-model.md#4-authorization-model).
2. **Agents:** every agent allowed to call Sentinel has an **Entra Agent ID** (or, for platform agents, its platform identity) registered in the Sentinel registry with an owner and capabilities. Self-declared names are ignored.
3. **Services:** managed identities; no client secrets in configuration.
4. **Delegated writes:** OAuth 2.0 **On-Behalf-Of** to ADO (Entra OAuth) and Microsoft Graph, so systems of record enforce the user's own permissions.
5. **Autonomous writes:** only for contracts marked `auth: agent_identity`, with minimal scopes.
6. **No PATs, no shared service accounts, no token passthrough.**

## Options considered

| Option | Verdict |
|---|---|
| Broad service principal for all writes | Rejected: confused deputy; no per-user accountability |
| PAT per user | Rejected: unmanageable secrets; poor revocation |
| **OBO plus agent identities** | Chosen |

## Consequences

App registrations and admin consent (IAM, IT Tools); token caching per user and scope; UI sign-in via MSAL; agent onboarding process tied to the registry and Agent 365.

## Revisit when

Delegation constraints block necessary background actions. In that case, use narrowly scoped agent identities with stricter policy.
