# ADR-002: Keep the deterministic BaseAgent pipeline; use a workflow engine only for multi-step chains

- Status: Proposed (revised 2026-11-28; replaces the 2026-11-26 draft that proposed migrating agents to LangGraph)
- Date: 2026-11-28
- Deciders: Omnibus tech lead; GSC Architecture Office
- Related: [11 Concepts B1–B5](../11-concepts-explained.md#part-b--agents-and-why-your-design-is-a-strength), [13 §7](../13-demo-environment-and-real-actions-plan.md#7-mcp-wrappers-oracle-sentinel-and-almer-agents-as-tools), [ADR-001](ADR-001-positioning-governance-and-context-layer.md)

## Context

ALMer agents implement `BaseAgent`. That is a fixed, code-defined plan per agent:

1. a curated Cypher query;
2. a prompt template;
3. **one** LLM call (zero for the Prompt Engineer);
4. a typed action;
5. Omnibus Sentinel.

This was a deliberate choice for **well-defined SDLC processes**. It keeps token use small and predictable (the audit log shows roughly 250–670 input tokens per LLM agent run). It also keeps behaviour testable and governable.

LLM-driven agents with MCP tool loops call the model at every step and re-send growing context: that is typically tens of thousands of tokens per task, with more variance. The industry guidance agrees with our choice: use workflows where the process is known, and LLM-driven agents where it is not (Microsoft Agent Framework's *workflows*, Anthropic's agent guidance, Salesforce's deterministic scripting).

The earlier draft of this ADR proposed rebuilding agents on LangGraph to get durable state, human interrupts, retries and tracing. Those needs can be met without changing the agent model:

- **Approvals:** handled asynchronously by Omnibus Sentinel. The agent run ends with "pending approval", and Sentinel executes after a human approves. A single-step agent never needs to wait.
- **Retries, timeouts, budgets, tracing:** a small hardening of `BaseAgent.execute` (doc 14, D7).

A workflow engine only adds value when tasks become **multi-step chains** whose later steps depend on earlier outputs or human decisions. Examples: today's sub-agent DAG, or a future "draft work item → draft tests → review → publish" chain. LangGraph's `StateGraph` and Microsoft Agent Framework's *workflows* are both deterministic graph engines. Neither requires an LLM to choose the steps, and each node can be an existing BaseAgent.

## Decision

1. **BaseAgent stays the contract for ALMer agents:** plan in code, curated context, at most one LLM call per step, structured output, typed action to Sentinel.
2. **No LLM-driven tool-calling loops inside ALMer agents.** If an agent must choose a branch, it makes one classification-style LLM call, and the branches remain in code.
3. **Approvals are asynchronous in Sentinel**; agents do not wait.
4. **Harden BaseAgent:** per-step timeouts, token budgets, structured-output validation, OpenTelemetry spans, idempotency keys on actions.
5. **Multi-step chains** run on a deterministic workflow engine, LangGraph `StateGraph` or Microsoft Agent Framework workflows, with BaseAgents as nodes. Choose when the first chain goes beyond the demo; prefer Microsoft Agent Framework if Odysseus standardizes on it.
6. **Expose each ALMer agent as an MCP tool** (e.g., `run_test_case_constructor(work_item_id)`), and later as an A2A skill. LLM-driven assistants elsewhere (Copilot Studio, Foundry, IDE agents) then delegate a scoped SDLC task in one call and inherit our token efficiency and governance.
7. **No LangChain chains or agent abstractions in the core.**

## Options considered

| Option | Verdict |
|---|---|
| LLM-driven agents with MCP tools for every SDLC task | Rejected: token-hungry, less predictable, harder to govern for well-defined processes; appropriate for open-ended tasks in Copilot Studio |
| Rebuild all agents on LangGraph now | Rejected: no benefit for single-step agents; churn before the leadership demo |
| **Keep BaseAgent; workflow engine only for chains; agents as MCP tools** | Chosen |
| Microsoft Agent Framework workflows for chains | Equal alternative to LangGraph; decide at the first production chain |

## Consequences

- We keep and maintain a small amount of custom runtime code (hardening is about a week).
- A clear story: **deterministic where the process is known, LLM-driven where it isn't, and our agents callable from both worlds.**
- The token-efficiency claim should be **measured**: the same tasks run by an LLM-driven agent vs the Omnibus agent, comparing tokens in the audit log.

## Revisit when

- Agent tasks become open-ended rather than process-bound.
- Multi-step chains multiply.
- Odysseus mandates Microsoft Agent Framework.
