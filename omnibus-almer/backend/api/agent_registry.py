"""
Agent Registry API — CRUD for dynamic agents and sub-agents.
Persists to Neo4j so agents survive restarts.
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from core.graph_service import graph_service
import uuid

router = APIRouter(prefix="/api/agents/registry", tags=["agent-registry"])


# ─── Models ───────────────────────────────────────────────────────────────────

class RegisterAgentRequest(BaseModel):
    name: str
    display_name: str = ""
    description: str = ""
    execution_mode: str = "llm"  # llm | rule | webhook
    trigger: str = "manual"  # manual | on_pr | on_work_item | scheduled
    input_requirements: list[str] = Field(default_factory=list)  # e.g. ["Pull Requests", "Work Items"]
    policy_gate: str = "omnibus/actions"
    position_after: str = ""  # displayName of agent before
    position_before: str = ""  # displayName of agent after
    webhook_url: str = ""
    system_prompt: str = ""  # Custom system prompt for LLM mode


class SubAgentRequest(BaseModel):
    id: str = Field(default_factory=lambda: f"sub_{uuid.uuid4().hex[:8]}")
    name: str
    description: str = ""
    connected_to: list[str] = Field(default_factory=list)  # IDs of other sub-agents


class UpdateSubAgentsRequest(BaseModel):
    sub_agents: list[SubAgentRequest]


# ─── Endpoints ────────────────────────────────────────────────────────────────

@router.post("/register")
async def register_agent(req: RegisterAgentRequest):
    """Register a new dynamic agent. Persists to Neo4j."""
    # Sanitize name — alphanumeric only
    agent_id = req.name.replace(" ", "")

    # Check if agent already exists
    existing = graph_service.execute_query(
        "MATCH (a:DynamicAgent {agent_id: $id}) RETURN a",
        {"id": agent_id},
    )
    if existing:
        raise HTTPException(status_code=409, detail=f"Agent '{agent_id}' already exists")

    # Create agent node in Neo4j
    graph_service.execute_write(
        """
        CREATE (a:DynamicAgent {
            agent_id: $agent_id,
            name: $name,
            display_name: $display_name,
            description: $description,
            execution_mode: $execution_mode,
            trigger_type: $trigger,
            input_requirements: $input_requirements,
            policy_gate: $policy_gate,
            position_after: $position_after,
            position_before: $position_before,
            webhook_url: $webhook_url,
            system_prompt: $system_prompt,
            created_at: datetime()
        })
        RETURN a
        """,
        {
            "agent_id": agent_id,
            "name": req.name,
            "display_name": req.display_name or req.name,
            "description": req.description,
            "execution_mode": req.execution_mode,
            "trigger": req.trigger,
            "input_requirements": req.input_requirements,
            "policy_gate": req.policy_gate,
            "position_after": req.position_after,
            "position_before": req.position_before,
            "webhook_url": req.webhook_url,
            "system_prompt": req.system_prompt,
        },
    )

    # Create FOLLOWS relationships if positions specified
    if req.position_after:
        graph_service.execute_write(
            """
            MATCH (prev:DynamicAgent {display_name: $after})
            MATCH (curr:DynamicAgent {agent_id: $id})
            MERGE (prev)-[:FOLLOWS]->(curr)
            """,
            {"after": req.position_after, "id": agent_id},
        )
    if req.position_before:
        graph_service.execute_write(
            """
            MATCH (curr:DynamicAgent {agent_id: $id})
            MATCH (next:DynamicAgent {display_name: $before})
            MERGE (curr)-[:FOLLOWS]->(next)
            """,
            {"id": agent_id, "before": req.position_before},
        )

    return {
        "success": True,
        "agent_id": agent_id,
        "message": f"Agent '{req.name}' registered successfully",
    }


@router.get("/list")
async def list_dynamic_agents():
    """List all dynamically registered agents."""
    agents = graph_service.execute_query(
        """
        MATCH (a:DynamicAgent)
        OPTIONAL MATCH (a)-[:HAS_SUB_AGENT]->(s:SubAgent)
        RETURN a.agent_id AS agent_id,
               a.name AS name,
               a.display_name AS display_name,
               a.description AS description,
               a.execution_mode AS execution_mode,
               a.trigger_type AS trigger,
               a.policy_gate AS policy_gate,
               a.position_after AS position_after,
               a.position_before AS position_before,
               a.system_prompt AS system_prompt,
               collect(s { .id, .name, .description, .connected_to }) AS sub_agents
        """,
    )
    return agents


@router.delete("/{agent_id}")
async def unregister_agent(agent_id: str):
    """Remove a dynamic agent and its sub-agents."""
    result = graph_service.execute_write(
        """
        MATCH (a:DynamicAgent {agent_id: $id})
        OPTIONAL MATCH (a)-[:HAS_SUB_AGENT]->(s:SubAgent)
        DETACH DELETE a, s
        RETURN count(a) AS deleted
        """,
        {"id": agent_id},
    )
    if not result or result[0].get("deleted", 0) == 0:
        raise HTTPException(status_code=404, detail=f"Agent '{agent_id}' not found")
    return {"success": True, "message": f"Agent '{agent_id}' unregistered"}


# ─── Sub-Agent Endpoints ──────────────────────────────────────────────────────

@router.put("/{agent_id}/sub-agents")
async def update_sub_agents(agent_id: str, req: UpdateSubAgentsRequest):
    """Replace all sub-agents for a given agent."""
    # Verify agent exists
    existing = graph_service.execute_query(
        "MATCH (a:DynamicAgent {agent_id: $id}) RETURN a",
        {"id": agent_id},
    )
    if not existing:
        raise HTTPException(status_code=404, detail=f"Agent '{agent_id}' not found")

    # Delete existing sub-agents
    graph_service.execute_write(
        """
        MATCH (a:DynamicAgent {agent_id: $id})-[:HAS_SUB_AGENT]->(s:SubAgent)
        DETACH DELETE s
        """,
        {"id": agent_id},
    )

    # Create new sub-agents
    for sub in req.sub_agents:
        graph_service.execute_write(
            """
            MATCH (a:DynamicAgent {agent_id: $agent_id})
            CREATE (s:SubAgent {
                id: $sub_id,
                name: $name,
                description: $description,
                connected_to: $connected_to
            })
            CREATE (a)-[:HAS_SUB_AGENT]->(s)
            """,
            {
                "agent_id": agent_id,
                "sub_id": sub.id,
                "name": sub.name,
                "description": sub.description,
                "connected_to": sub.connected_to,
            },
        )

    # Create CONNECTS_TO relationships between sub-agents
    for sub in req.sub_agents:
        for target_id in sub.connected_to:
            graph_service.execute_write(
                """
                MATCH (s1:SubAgent {id: $from_id})
                MATCH (s2:SubAgent {id: $to_id})
                MERGE (s1)-[:CONNECTS_TO]->(s2)
                """,
                {"from_id": sub.id, "to_id": target_id},
            )

    return {
        "success": True,
        "agent_id": agent_id,
        "sub_agent_count": len(req.sub_agents),
    }


@router.get("/{agent_id}/sub-agents")
async def get_sub_agents(agent_id: str):
    """Get all sub-agents for an agent."""
    subs = graph_service.execute_query(
        """
        MATCH (a:DynamicAgent {agent_id: $id})-[:HAS_SUB_AGENT]->(s:SubAgent)
        RETURN s.id AS id, s.name AS name, s.description AS description, s.connected_to AS connected_to
        """,
        {"id": agent_id},
    )
    return subs
