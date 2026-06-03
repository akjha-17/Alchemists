from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.agents import router as agents_router
from api.agent_registry import router as registry_router
from api.logs import router as logs_router
from api.policies import router as policies_router
from api.graph import router as graph_router

app = FastAPI(
    title="Omnibus ALMer API",
    description="Knowledge Graph–powered ALM platform with governed AI agents",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(agents_router)
app.include_router(registry_router)
app.include_router(logs_router)
app.include_router(policies_router)
app.include_router(graph_router)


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
