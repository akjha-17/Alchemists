from pydantic import BaseModel, Field
from typing import Any, Optional
from enum import Enum
import uuid
from datetime import datetime


class ActionType(str, Enum):
    CREATE_WORK_ITEM = "CREATE_WORK_ITEM"
    ADD_PR_COMMENT = "ADD_PR_COMMENT"
    CREATE_BUG = "CREATE_BUG"
    STORE_PROMPT = "STORE_PROMPT"
    STORE_TEST_PLAN = "STORE_TEST_PLAN"
    STORE_RELEASE_NOTES = "STORE_RELEASE_NOTES"
    STORE_SPRINT_REPORT = "STORE_SPRINT_REPORT"
    STORE_DEPLOYMENT_PLAN = "STORE_DEPLOYMENT_PLAN"
    STORE_ANALYSIS = "STORE_ANALYSIS"
    STORE_INVESTIGATION = "STORE_INVESTIGATION"
    QUERY_GRAPHQL = "QUERY_GRAPHQL"


class PolicyResult(str, Enum):
    ALLOW = "ALLOW"
    DENY = "DENY"


class Action(BaseModel):
    action_type: ActionType
    source_agent: str
    payload: dict[str, Any]
    correlation_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    metadata: dict[str, Any] = Field(default_factory=dict)


class PolicyEvaluation(BaseModel):
    policy: str
    result: PolicyResult
    reason: str = ""
    evaluated_at: str = Field(default_factory=lambda: datetime.utcnow().isoformat())


class ExecutionRecord(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    agent: str
    agent_type: str = "internal"
    correlation_id: str
    timestamp: str = Field(default_factory=lambda: datetime.utcnow().isoformat())
    input_data: dict[str, Any] = Field(default_factory=dict)
    cypher_query: str = ""
    query_result: Any = None
    query_result_summary: str = ""
    prompt: str = ""
    llm_response: str = ""
    tokens: dict[str, int] = Field(default_factory=dict)
    action_type: str = ""
    action: Optional[Action] = None
    opa_request: Optional[dict[str, Any]] = None
    policy_evaluation: Optional[PolicyEvaluation] = None
    execution_result: str = "PENDING"
    duration_ms: int = 0


class AgentRequest(BaseModel):
    agent_name: str
    input_data: dict[str, Any]


class AgentResponse(BaseModel):
    success: bool
    agent: str
    correlation_id: str
    result: Any = None
    action: Optional[Action] = None
    policy_evaluation: Optional[PolicyEvaluation] = None
    execution_result: str = ""
    execution_record_id: str = ""
    error: str = ""


class ExternalActionRequest(BaseModel):
    agent_name: str = Field(..., min_length=1, max_length=120)
    action_type: ActionType
    payload: dict[str, Any]
    metadata: dict[str, Any] = Field(default_factory=dict)
    correlation_id: Optional[str] = None


class ExternalActionResponse(BaseModel):
    success: bool
    correlation_id: str
    action_type: str
    policy_evaluation: Optional[PolicyEvaluation] = None
    execution_result: str = ""
    execution_record_id: str = ""
    error: str = ""
