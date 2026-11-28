# ADR-012: Azure hosting via Odysseus Terraform modules

- Status: Proposed (confirm hosting standard with CoE Cloud Engineering)
- Date: 2026-11-26
- Deciders: Omnibus tech lead; CoE Cloud Engineering; DevOps
- Related: [03 §10](../03-target-architecture-hld.md#10-deployment-architecture)

## Context

The POC runs with docker-compose: dev servers with `--reload`, root containers, `:latest` images, published database ports, and an absolute Windows path for policies. The deck's roadmap already targets integration with **Odysseus** (the Foundry Terraform modules owned by CoE Cloud Engineering).

## Decision

1. Provision everything on **Azure via the Odysseus Terraform modules**, extended where needed.
2. Compute: **Azure Container Apps** by default, or **AKS** if that is the CoE standard. Evaluate **Foundry hosted agents** for the ALMer runtime in Phase 1 for closer Odysseus alignment.
3. **Private networking:** private endpoints for data services, APIM in internal mode, egress allow-lists.
4. **Supply chain:** images built in Azure Pipelines, scanned, signed, stored in ACR and deployed by digest. Non-root, read-only file systems.
5. **Environments:** dev, test, prod, plus an isolated `demo` with synthetic data. Configuration via App Configuration and Key Vault; no secrets in the repo.

## Options considered

| Option | Verdict |
|---|---|
| **Container Apps** | Default: low operational load for a small team |
| AKS | Chosen if the CoE standard; more control, more operations |
| Foundry hosted agents for ALMer runtime | Evaluate in Phase 1; may simplify agent identity and hosting |
| VMs | Rejected |

## Consequences

Dependency on CoE module ownership and cadence; Phase 4 module change to register the Oracle and Sentinel MCP servers as Foundry tool connections.

## Revisit when

The CoE changes its hosting standard.
