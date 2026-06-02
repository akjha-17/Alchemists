from fastapi import APIRouter, HTTPException
from models import AgentRequest, AgentResponse
from agents.registry import get_agent, list_agents

router = APIRouter(prefix="/api/agents", tags=["agents"])


@router.get("/")
async def get_agents():
    """List all available agents with their metadata."""
    return list_agents()


@router.post("/execute", response_model=AgentResponse)
async def execute_agent(request: AgentRequest):
    """Execute an agent with given input data."""
    agent = get_agent(request.agent_name)
    if not agent:
        raise HTTPException(status_code=404, detail=f"Agent '{request.agent_name}' not found")

    response = await agent.execute(request.input_data)
    return response


@router.post("/execute/{agent_name}", response_model=AgentResponse)
async def execute_agent_by_name(agent_name: str, input_data: dict):
    """Execute a specific agent by name."""
    agent = get_agent(agent_name)
    if not agent:
        raise HTTPException(status_code=404, detail=f"Agent '{agent_name}' not found")

    response = await agent.execute(input_data)
    return response
