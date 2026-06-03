from models import ExecutionRecord
from core.graph_service import graph_service
import json
import logging

logger = logging.getLogger(__name__)


class AuditService:
    def __init__(self):
        # In-memory store for demo mode (when Neo4j is unavailable)
        self._records: list[dict] = []

    def store_execution_record(self, record: ExecutionRecord) -> str:
        record_dict = {
            "id": record.id,
            "agent": record.agent,
            "correlation_id": record.correlation_id,
            "timestamp": record.timestamp,
            "input_data": json.dumps(record.input_data),
            "cypher_query": record.cypher_query or "",
            "query_result": json.dumps(record.query_result) if record.query_result else "{}",
            "prompt": (record.prompt or "")[:5000],
            "llm_response": (record.llm_response or "")[:5000],
            "tokens_input": record.tokens.get("input", 0) if record.tokens else 0,
            "tokens_output": record.tokens.get("output", 0) if record.tokens else 0,
            "action_type": record.action.action_type if record.action else "",
            "action_payload": json.dumps(record.action.payload) if record.action else "{}",
            "policy_name": record.policy_evaluation.policy if record.policy_evaluation else "",
            "policy_result": record.policy_evaluation.result if record.policy_evaluation else "",
            "policy_reason": record.policy_evaluation.reason if record.policy_evaluation else "",
            "execution_result": record.execution_result or "",
            "duration_ms": record.duration_ms or 0,
        }

        # Store in-memory (always available for API)
        self._records.insert(0, record_dict)
        # Keep only last 200 records in memory
        self._records = self._records[:200]

        # Also attempt to persist to Neo4j
        if not graph_service._demo_mode:
            query = """
            CREATE (e:ExecutionRecord {
                id: $id, agent: $agent, correlation_id: $correlation_id,
                timestamp: $timestamp, input_data: $input_data,
                cypher_query: $cypher_query, query_result: $query_result,
                prompt: $prompt, llm_response: $llm_response,
                tokens_input: $tokens_input, tokens_output: $tokens_output,
                action_type: $action_type, action_payload: $action_payload,
                policy_name: $policy_name, policy_result: $policy_result,
                policy_reason: $policy_reason, execution_result: $execution_result,
                duration_ms: $duration_ms
            }) RETURN e.id AS id
            """
            try:
                graph_service.execute_write(query, record_dict)
            except Exception as e:
                logger.warning("Failed to persist audit record to Neo4j: %s", e)

        return record.id

    def get_execution_records(self, limit: int = 50) -> list[dict]:
        return self._records[:limit]

    def get_execution_record(self, record_id: str) -> dict | None:
        for r in self._records:
            if r["id"] == record_id:
                return r
        return None


audit_service = AuditService()
