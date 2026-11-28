# Omnibus ALMer — Documentation

## Current: v2 (organization-level)

Start at **[v2/README.md](v2/README.md)**. The v2 set covers strategy, current-state assessment, target architecture (HLD), LLD approach and contracts, security and threat model, governance and evals, MCP/A2A interoperability, knowledge graph automation, the roadmap, the approval pack, and the ADRs.

## Historical: hackathon set (TIC-Novate 2.0)

Kept unchanged as a record of the original intent. Where the two sets disagree, v2 wins.

| Document | Status | Use instead / alongside |
|---|---|---|
| [00-idea-submission-form.md](00-idea-submission-form.md) | Historical | [v2/01](v2/01-strategy-and-positioning.md) |
| [00-omnibus-almer-executive-summary.md](00-omnibus-almer-executive-summary.md) | Superseded | [v2/01](v2/01-strategy-and-positioning.md) |
| [01-poc-architecture.md](01-poc-architecture.md) | Superseded (describes the POC) | [v2/02](v2/02-current-state-assessment.md), [v2/03](v2/03-target-architecture-hld.md) |
| [02-backend-architecture.md](02-backend-architecture.md) | Outdated (file layout differs from code) | [v2/04](v2/04-lld-approach-and-contracts.md) |
| [04-omnibus-oracle-executive-summary.md](04-omnibus-oracle-executive-summary.md) | Superseded | [v2/08](v2/08-knowledge-graph-automation.md) |
| [05-knowledge-graph.md](05-knowledge-graph.md) | **Reference**: source for ontology v1 | [v2/08 §7](v2/08-knowledge-graph-automation.md#7-ontology-as-code) |
| [10-agent-catalog.md](10-agent-catalog.md), [11](11-prompt-engineer-agent.md)–[21](21-support-agent.md) agent docs | **Reference** for agent behaviour | Pilot agents are re-specified as agent packages: [v2/04 §5](v2/04-lld-approach-and-contracts.md#5-agent-package-lld) |
| [98-poc-graphql-spec.md](98-poc-graphql-spec.md) | Reference (GraphQL retained for the console) | [v2/adr/ADR-007](v2/adr/ADR-007-mcp-and-a2a-interfaces.md) |
| [99-enterprise-architecture-vision.md](99-enterprise-architecture-vision.md) | Superseded | [v2/03](v2/03-target-architecture-hld.md) |
| [poc_test_data/](poc_test_data/) | Synthetic fixtures for tests and demos only | [v2/08 §17](v2/08-knowledge-graph-automation.md#17-what-happens-to-the-poc-artifacts) |
