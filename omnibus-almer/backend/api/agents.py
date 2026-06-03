from fastapi import APIRouter, HTTPException
from models import AgentRequest, AgentResponse
from agents.registry import get_agent, list_agents
from agents.dynamic_agent import execute_dynamic_agent, execute_sub_agent_dag

router = APIRouter(prefix="/api/agents", tags=["agents"])


@router.get("/")
async def get_agents():
    """List all available agents (built-in + dynamic) with their metadata."""
    builtin = list_agents()

    # Also fetch dynamic agents from Neo4j
    from core.graph_service import graph_service
    try:
        dynamic = graph_service.execute_query(
            """
            MATCH (a:DynamicAgent)
            OPTIONAL MATCH (a)-[:HAS_SUB_AGENT]->(s:SubAgent)
            RETURN a.agent_id AS name,
                   a.display_name AS display_name,
                   a.description AS description,
                   a.execution_mode AS execution_mode,
                   a.trigger_type AS trigger,
                   collect(s { .id, .name, .description, .connected_to }) AS sub_agents
            """
        )
        for d in dynamic:
            builtin.append({
                "name": d["name"],
                "display_name": d.get("display_name", d["name"]),
                "description": d.get("description", ""),
                "requires_llm": d.get("execution_mode") == "llm",
                "dynamic": True,
                "trigger": d.get("trigger", "manual"),
                "sub_agents": d.get("sub_agents", []),
            })
    except Exception:
        pass  # Neo4j might not have DynamicAgent nodes yet

    return builtin


@router.post("/execute", response_model=AgentResponse)
async def execute_agent(request: AgentRequest):
    """Execute an agent with given input data."""
    # Try built-in agents first
    agent = get_agent(request.agent_name)
    if agent:
        response = await agent.execute(request.input_data)
        return response

    # Try dynamic agent
    response = await execute_dynamic_agent(request.agent_name, request.input_data)
    if response.success or "not found" not in (response.error or ""):
        return response

    raise HTTPException(status_code=404, detail=f"Agent '{request.agent_name}' not found")


@router.post("/execute/{agent_name}", response_model=AgentResponse)
async def execute_agent_by_name(agent_name: str, input_data: dict):
    """Execute a specific agent by name."""
    # Try built-in agents first
    agent = get_agent(agent_name)
    if agent:
        response = await agent.execute(input_data)
        return response

    # Try dynamic agent
    response = await execute_dynamic_agent(agent_name, input_data)
    if response.success or "not found" not in (response.error or ""):
        return response

    raise HTTPException(status_code=404, detail=f"Agent '{agent_name}' not found")


@router.post("/execute/{agent_name}/sub-agents")
async def execute_agent_sub_agents(agent_name: str, input_data: dict):
    """Execute all sub-agents for a given agent in DAG order."""
    result = await execute_sub_agent_dag(agent_name, input_data)
    return result
