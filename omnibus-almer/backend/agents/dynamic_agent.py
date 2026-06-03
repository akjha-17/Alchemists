"""
Dynamic Agent — executes any registered agent using its description/system_prompt
as the LLM system prompt. Supports sub-agent DAG execution.
"""
from agents.base_agent import BaseAgent
from models import Action, ActionType
from core.graph_service import graph_service
from core.llm_service import llm_service
from core.policy_service import policy_service
from core.audit_service import audit_service
from models import PolicyResult, PolicyEvaluation, ExecutionRecord, AgentResponse
import uuid
import time
import logging

logger = logging.getLogger(__name__)

# Input requirement → Cypher query mapping
INPUT_QUERIES = {
    "Work Items": "MATCH (w:WorkItem) RETURN w.id AS id, w.title AS title, w.type AS type, w.state AS state LIMIT 10",
    "Pull Requests": "MATCH (pr:PullRequest) RETURN pr.id AS id, pr.title AS title, pr.state AS state, pr.author AS author LIMIT 10",
    "Security Findings": "MATCH (sf:SecurityFinding) RETURN sf.id AS id, sf.title AS title, sf.severity AS severity, sf.status AS status LIMIT 10",
    "Files": "MATCH (f:File) RETURN f.path AS path, f.language AS language LIMIT 10",
    "Methods": "MATCH (m:Method) RETURN m.name AS name, m.complexity AS complexity LIMIT 10",
    "Tests": "MATCH (t:UnitTest) RETURN t.name AS name, t.status AS status LIMIT 10",
    "Documents": "MATCH (d:Document)-[:HAS_SECTION]->(ds:DocumentSection) RETURN d.title AS doc, ds.heading AS section LIMIT 10",
    "Incidents": "MATCH (i:Incident) RETURN i.id AS id, i.title AS title, i.severity AS severity LIMIT 10",
    "Iterations": "MATCH (it:Iteration) RETURN it.name AS name, it.state AS state LIMIT 5",
    "Pipelines": "MATCH (p:Pipeline) RETURN p.name AS name, p.status AS status LIMIT 5",
}


class DynamicAgent(BaseAgent):
    """Runtime-constructed agent from Neo4j DynamicAgent node."""

    def __init__(self, agent_def: dict):
        self.agent_name = agent_def.get("agent_id", "DynamicAgent")
        self._display_name = agent_def.get("display_name", self.agent_name)
        self._description = agent_def.get("description", "")
        self._execution_mode = agent_def.get("execution_mode", "llm")
        self._policy_gate = agent_def.get("policy_gate", "omnibus/actions")
        self._input_requirements = agent_def.get("input_requirements") or []
        self._system_prompt_override = agent_def.get("system_prompt", "")
        self._webhook_url = agent_def.get("webhook_url", "")
        self.requires_llm = self._execution_mode == "llm"

    def _get_cypher_query(self, input_data: dict) -> str:
        """Build combined cypher from input requirements."""
        queries = []
        for req in self._input_requirements:
            if req in INPUT_QUERIES:
                queries.append(INPUT_QUERIES[req])
        if queries:
            return queries[0]  # Use first relevant query
        # Default: get general context
        return "MATCH (n) RETURN labels(n)[0] AS type, count(*) AS count ORDER BY count DESC LIMIT 10"

    def _get_query_params(self, input_data: dict) -> dict:
        return input_data

    def _get_system_prompt(self) -> str:
        if self._system_prompt_override:
            return self._system_prompt_override
        return (
            f"You are {self._display_name}, an AI agent in the Omnibus ALMer SDLC platform.\n"
            f"Your role: {self._description}\n\n"
            f"Analyze the provided context from the knowledge graph and produce actionable, "
            f"structured output relevant to your role. Be specific, reference data points, "
            f"and provide recommendations where applicable.\n\n"
            f"Format your response in markdown with clear sections."
        )

    def _build_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        context_str = "\n".join(
            [str(record) for record in graph_context[:20]]
        )
        user_input = input_data.get("prompt", input_data.get("description", ""))
        return (
            f"## Knowledge Graph Context\n{context_str}\n\n"
            f"## User Request\n{user_input or 'Perform your standard analysis on the current context.'}\n\n"
            f"Produce your analysis now."
        )

    def _create_action(self, input_data: dict, graph_context: list[dict], llm_response: str) -> Action:
        return Action(
            action_type=ActionType.STORE_ANALYSIS,
            source_agent=self.agent_name,
            payload={
                "content": llm_response,
                "context_records": len(graph_context),
                "agent_type": "dynamic",
            },
            metadata={"execution_mode": self._execution_mode},
        )

    def _format_result(self, graph_context: list[dict]) -> str:
        return f"Analyzed {len(graph_context)} graph records."


async def execute_dynamic_agent(agent_id: str, input_data: dict) -> AgentResponse:
    """Load a DynamicAgent definition from Neo4j and execute it."""
    # Fetch agent definition
    results = graph_service.execute_query(
        "MATCH (a:DynamicAgent {agent_id: $id}) RETURN a",
        {"id": agent_id},
    )
    if not results:
        return AgentResponse(
            success=False,
            agent=agent_id,
            correlation_id=str(uuid.uuid4()),
            error=f"Dynamic agent '{agent_id}' not found in registry",
        )

    agent_def = results[0].get("a", results[0])
    agent = DynamicAgent(agent_def)
    response = await agent.execute(input_data)
    return response


async def execute_sub_agent_dag(agent_id: str, input_data: dict) -> dict:
    """
    Execute all sub-agents for a given agent in topological order.
    Each sub-agent's output feeds into the next via connectedTo links.
    """
    # Fetch sub-agents
    subs = graph_service.execute_query(
        """
        MATCH (a:DynamicAgent {agent_id: $id})-[:HAS_SUB_AGENT]->(s:SubAgent)
        RETURN s.id AS id, s.name AS name, s.description AS description, s.connected_to AS connected_to
        """,
        {"id": agent_id},
    )
    if not subs:
        return {"message": "No sub-agents configured", "results": {}}

    # Topological sort
    ordered = _topological_sort(subs)

    # Execute in order, passing upstream results
    results = {}
    for sub in ordered:
        # Gather upstream outputs
        upstream_context = ""
        for dep_id in (sub.get("connected_to") or []):
            if dep_id in results:
                upstream_context += f"\n### Output from {dep_id}:\n{results[dep_id]}\n"

        # Build sub-agent as mini dynamic agent
        sub_def = {
            "agent_id": f"{agent_id}__{sub['id']}",
            "display_name": sub["name"],
            "description": sub.get("description", ""),
            "execution_mode": "llm",
            "policy_gate": "omnibus/actions",
            "input_requirements": [],
        }
        sub_agent = DynamicAgent(sub_def)

        # Execute with upstream context
        sub_input = {
            **input_data,
            "prompt": (
                f"{input_data.get('prompt', 'Perform analysis.')}\n\n"
                f"## Upstream Sub-Agent Outputs\n{upstream_context}"
                if upstream_context else input_data.get("prompt", "Perform analysis.")
            ),
        }
        response = await sub_agent.execute(sub_input)
        results[sub["id"]] = response.result if response.success else f"ERROR: {response.error}"

    return {"results": results, "execution_order": [s["id"] for s in ordered]}


def _topological_sort(sub_agents: list[dict]) -> list[dict]:
    """Kahn's algorithm for topological ordering of sub-agent DAG."""
    # Build adjacency and in-degree
    id_to_sub = {s["id"]: s for s in sub_agents}
    in_degree = {s["id"]: 0 for s in sub_agents}
    adjacency = {s["id"]: [] for s in sub_agents}

    for sub in sub_agents:
        for target in (sub.get("connected_to") or []):
            if target in id_to_sub:
                adjacency[sub["id"]].append(target)
                in_degree[target] += 1

    # Start with nodes that have no incoming edges
    queue = [sid for sid, deg in in_degree.items() if deg == 0]
    ordered = []

    while queue:
        current = queue.pop(0)
        ordered.append(id_to_sub[current])
        for neighbor in adjacency.get(current, []):
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    # If not all nodes are ordered, there's a cycle — append remaining
    remaining = [id_to_sub[sid] for sid in id_to_sub if sid not in [s["id"] for s in ordered]]
    ordered.extend(remaining)

    return ordered
