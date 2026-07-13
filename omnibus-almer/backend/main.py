from fastapi import FastAPI
from fastapi import Request, Response
from fastapi.middleware.cors import CORSMiddleware
from api.agents import router as agents_router
from api.agent_registry import router as registry_router
from api.logs import router as logs_router
from api.policies import router as policies_router
from api.graph import router as graph_router
from api.actions import router as actions_router
from graphql_api import graphql_router
from contextlib import asynccontextmanager
from integrations.opa import opa_client
from models import ExecutionRecord, ActionType
from core.audit_service import audit_service
import json
import time
import uuid


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load OPA policies on startup
    try:
        await opa_client.load_policies()
    except Exception:
        pass
    yield


app = FastAPI(
    title="Omnibus ALMer API",
    description="Knowledge Graph–powered ALM platform with governed AI agents",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def audit_graphql_requests(request: Request, call_next):
    is_graphql_post = request.url.path == "/graphql" and request.method.upper() == "POST"
    if not is_graphql_post:
        return await call_next(request)

    start_time = time.time()
    correlation_id = str(uuid.uuid4())
    input_data: dict = {}
    graphql_query = ""

    try:
        raw_body = await request.body()
        if raw_body:
            parsed = json.loads(raw_body.decode("utf-8"))
            if isinstance(parsed, dict):
                input_data = parsed
                graphql_query = parsed.get("query", "") or ""
            else:
                input_data = {"raw": parsed}
    except Exception:
        input_data = {}

    response = await call_next(request)

    response_body = b""
    async for chunk in response.body_iterator:
        response_body += chunk

    summary = f"GraphQL response status={response.status_code}"
    error_count = 0
    try:
        parsed_response = json.loads(response_body.decode("utf-8")) if response_body else {}
        if isinstance(parsed_response, dict):
            data_fields = len(parsed_response.get("data", {}) or {}) if isinstance(parsed_response.get("data"), dict) else 0
            error_count = len(parsed_response.get("errors", []) or []) if isinstance(parsed_response.get("errors"), list) else 0
            summary = (
                f"GraphQL response status={response.status_code}; "
                f"data_fields={data_fields}; errors={error_count}"
            )
    except Exception:
        summary = f"GraphQL response status={response.status_code}; bytes={len(response_body)}"

    has_graphql_errors = error_count > 0
    execution_result = "SUCCESS"
    if response.status_code >= 400 or has_graphql_errors:
        execution_result = "ERROR"

    record = ExecutionRecord(
        agent="External Agent",
        agent_type="external",
        correlation_id=correlation_id,
        input_data=input_data,
        cypher_query=graphql_query or "N/A",
        query_result_summary=summary,
        action_type=ActionType.QUERY_GRAPHQL,
        execution_result=execution_result,
        duration_ms=int((time.time() - start_time) * 1000),
    )
    audit_service.store_execution_record(record)

    return Response(
        content=response_body,
        status_code=response.status_code,
        headers=dict(response.headers),
        media_type=response.media_type,
    )

app.include_router(agents_router)
app.include_router(registry_router)
app.include_router(logs_router)
app.include_router(policies_router)
app.include_router(graph_router)
app.include_router(actions_router)

# GraphQL consumer API — POST /graphql with GraphiQL IDE for local dev.
app.include_router(graphql_router, prefix="", tags=["graphql"])


@app.get("/")
async def root():
    return {
        "name": "Omnibus ALMer",
        "version": "1.0.0",
        "planes": {
            "almeer": "Application & Agent Plane",
            "oracle": "Knowledge & Data Plane",
            "sentinel": "Governance & Control Plane",
        },
    }


@app.get("/health")
async def health():
    from core.llm_service import llm_service
    from core.graph_service import graph_service
    return {
        "status": "healthy",
        "service": "omnibus-backend",
        "llm_provider": llm_service.provider,
        "graph_mode": "demo" if graph_service._demo_mode else "live",
    }
