from fastapi import APIRouter
from core.audit_service import audit_service

router = APIRouter(prefix="/api/logs", tags=["logs"])


@router.get("/")
async def get_execution_logs(limit: int = 50):
    """Get recent execution records (audit trail)."""
    records = audit_service.get_execution_records(limit)
    return {"records": records, "total": len(records)}


@router.get("/{record_id}")
async def get_execution_record(record_id: str):
    """Get a specific execution record with full observability details."""
    record = audit_service.get_execution_record(record_id)
    if not record:
        return {"error": "Record not found"}
    return record
