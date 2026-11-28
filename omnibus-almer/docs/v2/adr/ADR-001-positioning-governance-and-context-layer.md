# ADR-001: Position Omnibus as a governance and context layer, not an agent-building platform

- Status: Proposed
- Date: 2026-11-26
- Deciders: Omnibus tech lead, sponsor; GSC Architecture Office (approval)
- Related: [01 Strategy](../01-strategy-and-positioning.md), [03 HLD](../03-target-architecture-hld.md)

## Context

The hackathon pitched Omnibus as a "unified AI intelligence and governance platform" with its own agents, agent builder (dynamic agents and sub-agents) and UI. Since then, agent building (Copilot Studio), hosting (Foundry Agent Service, GA Mar 2026), frameworks (Microsoft Agent Framework 1.0, LangGraph 1.x), identity (Entra Agent ID), inventory (Agent 365) and MCP/A2A gateways (APIM AI Gateway, preview) have become products in the estate we already run. The team is small.

What those products do not provide:

- policy decisions grounded in facts from our delivery estate;
- an evidence chain from AI proposal to executed change;
- a cross-system SDLC and runtime knowledge graph.

## Decision

1. Build **Omnibus Sentinel** (governed actions) and **Omnibus Oracle** (knowledge) as services exposed through MCP and A2A to any agent platform.
2. Reduce **ALMer** to 3–5 evaluated reference agents.
3. Integrate Entra, APIM, Agent 365, Foundry/Odysseus, Azure Monitor and Microsoft Sentinel instead of rebuilding their capabilities.
4. Do not build a general agent builder or chat UI. Custom agents reach production either as reviewed BaseAgent packages or as registered external agents governed by Sentinel. The runtime prompt-only "dynamic agent" builder stays as a demo feature, not a production path.
5. The Omnibus app stays as the showcase and power-user destination and becomes the governance console. Everyday use is also embedded in ADO, Teams, the IDE and Copilot. (Revised 2026-11-28.)

## Options considered

| Option | Verdict |
|---|---|
| A. Full ALM AI platform with builder, runtime and UI | Rejected: duplicates GA products; cost and adoption risk |
| B. Abandon Omnibus; use Copilot Studio only | Rejected: no fact-based action governance, no evidence chain, no cross-system knowledge |
| **C. Governance and context layer (this ADR)** | Chosen: focuses on the differentiators; complements platforms |

## Consequences

- Smaller scope; clearer value story for the boards; alignment with Odysseus.
- Adoption depends on other platforms (Copilot Studio, Foundry, IDE) calling Omnibus. MCP and A2A quality becomes critical.
- Some platform features used are in preview. Re-check quarterly.

## Revisit when

- Platform-native controls cover ≥ 80% of the governance requirements the boards impose (pivot: Oracle-only plus OPA policy packs).
- The pilot misses its value targets at DP3.
