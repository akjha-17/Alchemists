# ADR-007: MCP as the primary interface, A2A for agent peers, GraphQL for UI

- Status: Proposed
- Date: 2026-11-26
- Deciders: Omnibus tech lead; GSC Architecture Office; CoE Cloud Engineering
- Related: [07 Interoperability](../07-interoperability-mcp-a2a.md)

## Context

The deck planned GraphQL as the external interface and an "actions-dispatcher endpoint" as a Foundry tool. Agent platforms now consume tools natively through **MCP** (spec 2026-07-28: stateless core, Streamable HTTP, `iss` validation) and delegate to other agents through **A2A** (v1.0 stable). Both are governed by the Linux Foundation and supported across Microsoft, Google, AWS and others.

## Decision

1. **Omnibus Oracle MCP server** (read-only, security-trimmed tools, resources, prompts) and **Omnibus Sentinel MCP server** (one tool per enabled action contract) are the primary agent interfaces.
2. **A2A** publishes selected ALMer agents (signed Agent Cards) and is used for delegation to registered peer agents.
3. **GraphQL** is retained, authenticated, for the console and reporting. **REST/OpenAPI** serves administration and integrations.
4. All endpoints sit **behind the APIM AI Gateway**. Domain contracts stay protocol-neutral.
5. Support the current and previous MCP spec versions; do not build on deprecated features (Roots, Sampling, Logging, HTTP+SSE).

## Options considered

| Option | Verdict |
|---|---|
| GraphQL as the primary agent interface | Rejected as primary: not natively consumed as tools by agent platforms |
| OpenAPI tools only | Possible via connectors, but loses MCP discovery, prompts and the client ecosystem |
| Custom SDK per platform | Rejected: N×M integrations |
| **MCP plus A2A** | Chosen |

## Consequences

Spec tracking and conformance tests; manifest pinning (rug-pull protection); OAuth per the MCP authorization spec; Odysseus module change to register the MCP servers.

## Revisit when

A successor protocol gains equivalent adoption (add an edge adapter; the core is unaffected).
