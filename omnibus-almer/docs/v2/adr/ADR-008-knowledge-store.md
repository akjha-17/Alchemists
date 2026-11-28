# ADR-008: Neo4j (Enterprise/Aura) as the knowledge store, behind a query service

- Status: Proposed (licensing decision required from Technology Approval)
- Date: 2026-11-26
- Deciders: Omnibus tech lead; Technology Approval; GSC Architecture Office
- Related: [08 Knowledge graph automation](../08-knowledge-graph-automation.md)

## Context

The POC runs Neo4j 5 Community (GPLv3), which lacks clustering, online backup, role-based security and multi-database support. The workload needs:

- multi-hop traversals (traceability, impact);
- native vector search;
- rich provenance properties;
- moderate scale (millions of nodes);
- private networking and backups;
- separate databases where segregation is mandated.

The team already knows Cypher, and the deck listed PostgreSQL + Apache AGE as the alternate.

## Decision

1. **Neo4j 5.** Preferably **Aura** (an enterprise-grade tier reachable over a private endpoint), otherwise **Neo4j Enterprise** self-managed on AKS if Aura networking or compliance does not fit.
2. Use **native vector indexes** for embeddings.
3. **All access goes through the knowledge query service** (named templates, ACL trimming). No agent or external client sends Cypher, so the store remains swappable.

## Options considered

| Option | Verdict |
|---|---|
| **Neo4j Aura / Enterprise** | Chosen: best fit for graph traversals and GraphRAG tooling; team skills |
| PostgreSQL + Apache AGE + pgvector | Viable fallback: fewer licences; weaker tooling and performance for deep traversals |
| Azure Cosmos DB for Apache Gremlin | Less mature GraphRAG ecosystem; new query language for the team |
| Keep Neo4j Community | Rejected for production: no HA, online backup or security features |

## Consequences

Licence cost and procurement; vendor support; backup and restore runbooks; the query service is a mandatory layer.

## Revisit when

Licensing is not approved; scale, cost or performance outgrow the chosen tier; the organization adopts a strategic graph platform.
