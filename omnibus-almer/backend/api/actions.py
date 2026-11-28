from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from models import (
    Action,
    ActionType,
    ExecutionRecord,
    ExternalActionRequest,
    ExternalActionResponse,
    PolicyResult,
)
from core.action_dispatcher import action_dispatcher
from core.audit_service import audit_service
from agents.registry import AGENT_REGISTRY
import time
import uuid


router = APIRouter(prefix="/api/actions", tags=["actions"])

INTERNAL_AGENT_NAMES = {name.lower() for name in AGENT_REGISTRY.keys()}


@router.post("/execute", response_model=ExternalActionResponse)
async def execute_external_action(request: ExternalActionRequest):
    """Allow external agents to request governed actions via Omnibus Sentinel."""
    if request.agent_name.lower() in INTERNAL_AGENT_NAMES:
        raise HTTPException(
            status_code=400,
            detail="agent_name matches an internal ALMer agent. Use a distinct external agent name.",
        )

    if request.action_type == ActionType.QUERY_GRAPHQL:
        raise HTTPException(
            status_code=400,
            detail="QUERY_GRAPHQL is reserved for Omnibus Oracle query auditing and cannot be dispatched as an action.",
        )

    correlation_id = request.correlation_id or str(uuid.uuid4())
    start_time = time.time()

    action = Action(
        action_type=request.action_type,
        source_agent=request.agent_name,
        payload=request.payload,
        metadata=request.metadata,
        correlation_id=correlation_id,
    )

    record = ExecutionRecord(
        agent=request.agent_name,
        agent_type="external",
        correlation_id=correlation_id,
        input_data=request.model_dump(exclude_none=True),
        action_type=request.action_type,
        action=action,
    )

    try:
        evaluation, exec_result, policy_input = await action_dispatcher.dispatch(action)
        record.opa_request = policy_input
        record.policy_evaluation = evaluation
        record.execution_result = exec_result
        record.duration_ms = int((time.time() - start_time) * 1000)

        audit_service.store_execution_record(record)

        if evaluation.result == PolicyResult.DENY:
            deny_response = ExternalActionResponse(
                success=False,
                correlation_id=correlation_id,
                action_type=request.action_type,
                policy_evaluation=evaluation,
                execution_result=exec_result,
                execution_record_id=record.id,
                error=evaluation.reason,
            )
            return JSONResponse(status_code=403, content=deny_response.model_dump())

        return ExternalActionResponse(
            success=True,
            correlation_id=correlation_id,
            action_type=request.action_type,
            policy_evaluation=evaluation,
            execution_result=exec_result,
            execution_record_id=record.id,
        )
    except Exception as e:
        record.execution_result = f"ERROR: {str(e)}"
        record.duration_ms = int((time.time() - start_time) * 1000)
        audit_service.store_execution_record(record)

        error_response = ExternalActionResponse(
            success=False,
            correlation_id=correlation_id,
            action_type=request.action_type,
            execution_result=record.execution_result,
            execution_record_id=record.id,
            error=str(e),
        )
        return JSONResponse(status_code=500, content=error_response.model_dump())
