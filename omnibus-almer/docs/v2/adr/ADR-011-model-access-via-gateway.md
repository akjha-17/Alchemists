# ADR-011: Model access only via the gateway to approved Azure endpoints

- Status: Proposed
- Date: 2026-11-26
- Deciders: Omnibus tech lead; GSC InfoSec; Data Privacy
- Related: [02 finding H5](../02-current-state-assessment.md#5-findings-register)

## Context

The POC calls Azure OpenAI and silently falls back to the public OpenAI API, then to canned mock text. That risks data leaving the approved boundary and presents fake output as real.

## Decision

1. All model calls go through the **APIM AI Gateway** to **approved Azure OpenAI / Foundry deployments** in approved regions.
2. Code requests **model profiles** (e.g., `reasoning-standard`, `extraction-fast`, `embedding-standard`), which configuration maps to deployments. No hard-coded deployments.
3. **No public-endpoint fallback; no silent mocks** outside the `demo` environment. A failure surfaces as an error.
4. **Model or profile changes are eval-gated**; quotas and budgets are set per program and agent at the gateway.

## Options considered

| Option | Verdict |
|---|---|
| Direct SDK calls per service | Rejected: no central quota, policy or routing |
| Public API fallback | Rejected: data boundary |
| **Gateway plus profiles** | Chosen; additional providers from the Foundry catalog can be added later if approved |

## Consequences

Dependency on the gateway (minor latency); profile management; clear error handling in agents.

## Revisit when

The organization's AI platform (Odysseus) provides its own model routing layer. Adopt it.
