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
            "agent_type": record.agent_type,
            "correlation_id": record.correlation_id,
            "timestamp": record.timestamp,
            "input_data": json.dumps(record.input_data),
            "cypher_query": record.cypher_query or "",
            "query_result_summary": record.query_result_summary or f"{len(record.query_result or [])} records returned",
            "prompt": (record.prompt or "")[:5000],
            "llm_response": (record.llm_response or "")[:5000],
            "tokens_input": record.tokens.get("input", 0) if record.tokens else 0,
            "tokens_output": record.tokens.get("output", 0) if record.tokens else 0,
            "action_type": record.action.action_type if record.action else (record.action_type or ""),
            "action_payload": json.dumps(record.action.payload) if record.action else "{}",
            "opa_request": json.dumps(record.opa_request) if record.opa_request else "{}",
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

        # Persist AgentExecution node to Neo4j
        if not graph_service._demo_mode:
            query = """
            CREATE (ae:AgentExecution {
                execution_id: $id,
                agent_name: $agent,
                agent_type: $agent_type,
                correlation_id: $correlation_id,
                timestamp: $timestamp,
                input_data: $input_data,
                cypher_query: $cypher_query,
                query_result_summary: $query_result_summary,
                prompt: $prompt,
                llm_response: $llm_response,
                tokens_input: $tokens_input,
                tokens_output: $tokens_output,
                action_type: $action_type,
                action_payload: $action_payload,
                opa_request: $opa_request,
                policy_name: $policy_name,
                policy_result: $policy_result,
                policy_reason: $policy_reason,
                execution_result: $execution_result,
                duration_ms: $duration_ms
            })
            RETURN ae.execution_id AS id
            """
            try:
                graph_service.execute_write(query, record_dict)
            except Exception as e:
                logger.warning("Failed to persist AgentExecution to Neo4j: %s", e)

        return record.id

    def get_execution_records(self, limit: int = 50) -> list[dict]:
        # Try Neo4j first if connected
        if not graph_service._demo_mode:
            try:
                query = """
                MATCH (ae:AgentExecution)
                RETURN ae.execution_id AS id, ae.agent_name AS agent,
                      ae.agent_type AS agent_type,
                       ae.correlation_id AS correlation_id,
                       ae.timestamp AS timestamp, ae.input_data AS input_data,
                       ae.cypher_query AS cypher_query,
                       ae.query_result_summary AS query_result_summary,
                       ae.prompt AS prompt,
                       ae.llm_response AS llm_response,
                       ae.tokens_input AS tokens_input,
                       ae.tokens_output AS tokens_output,
                       ae.action_type AS action_type,
                       ae.action_payload AS action_payload,
                       ae.opa_request AS opa_request,
                       ae.policy_name AS policy_name,
                       ae.policy_result AS policy_result,
                       ae.policy_reason AS policy_reason,
                       ae.execution_result AS execution_result,
                       ae.duration_ms AS duration_ms
                ORDER BY ae.timestamp DESC
                LIMIT $limit
                """
                result = graph_service.execute_query(query, {"limit": limit})
                if result:
                    return result
            except Exception:
                pass
        return self._records[:limit]

    def get_execution_record(self, record_id: str) -> dict | None:
        # Try Neo4j first
        if not graph_service._demo_mode:
            try:
                query = """
                MATCH (ae:AgentExecution {execution_id: $id})
                RETURN ae.execution_id AS id, ae.agent_name AS agent,
                      ae.agent_type AS agent_type,
                       ae.correlation_id AS correlation_id,
                       ae.timestamp AS timestamp, ae.input_data AS input_data,
                       ae.cypher_query AS cypher_query,
                       ae.query_result_summary AS query_result_summary,
                       ae.prompt AS prompt,
                       ae.llm_response AS llm_response,
                       ae.tokens_input AS tokens_input,
                       ae.tokens_output AS tokens_output,
                       ae.action_type AS action_type,
                       ae.action_payload AS action_payload,
                       ae.opa_request AS opa_request,
                       ae.policy_name AS policy_name,
                       ae.policy_result AS policy_result,
                       ae.policy_reason AS policy_reason,
                       ae.execution_result AS execution_result,
                       ae.duration_ms AS duration_ms
                """
                result = graph_service.execute_query(query, {"id": record_id})
                if result:
                    return result[0]
            except Exception:
                pass
        for r in self._records:
            if r["id"] == record_id:
                return r
        return None

    def get_agent_stats(self) -> list[dict]:
        """Get execution statistics grouped by agent."""
        if not graph_service._demo_mode:
            try:
                query = """
                MATCH (ae:AgentExecution)
                WITH CASE
                       WHEN toLower(coalesce(ae.agent_type, 'internal')) = 'external' AND ae.action_type = 'QUERY_GRAPHQL' THEN 'External (GraphQL)'
                       WHEN toLower(coalesce(ae.agent_type, 'internal')) = 'external' THEN 'External (Actions)'
                       ELSE ae.agent_name
                     END AS agent_bucket,
                     ae
                RETURN agent_bucket AS agent,
                       count(*) AS total_executions,
                       avg(ae.duration_ms) AS avg_duration_ms,
                       sum(coalesce(ae.tokens_input, 0)) AS total_tokens_input,
                       sum(coalesce(ae.tokens_output, 0)) AS total_tokens_output,
                       sum(CASE WHEN ae.policy_result = 'ALLOW' THEN 1 ELSE 0 END) AS allowed,
                       sum(CASE WHEN ae.policy_result = 'DENY' THEN 1 ELSE 0 END) AS denied
                ORDER BY total_executions DESC
                """
                return graph_service.execute_query(query)
            except Exception:
                pass
        # Fallback to in-memory stats
        stats: dict[str, dict] = {}
        for r in self._records:
            is_external = str(r.get("agent_type", "internal")).lower() == "external"
            if is_external and r.get("action_type") == "QUERY_GRAPHQL":
                agent = "External (GraphQL)"
            elif is_external:
                agent = "External (Actions)"
            else:
                agent = r.get("agent", "unknown")
            if agent not in stats:
                stats[agent] = {
                    "agent": agent,
                    "total_executions": 0,
                    "allowed": 0,
                    "denied": 0,
                    "total_duration": 0,
                    "total_tokens_input": 0,
                    "total_tokens_output": 0,
                }
            stats[agent]["total_executions"] += 1
            stats[agent]["total_duration"] += r.get("duration_ms", 0)
            stats[agent]["total_tokens_input"] += r.get("tokens_input", 0) or 0
            stats[agent]["total_tokens_output"] += r.get("tokens_output", 0) or 0
            if r.get("policy_result") == "ALLOW":
                stats[agent]["allowed"] += 1
            elif r.get("policy_result") == "DENY":
                stats[agent]["denied"] += 1
        return [
            {**v, "avg_duration_ms": v["total_duration"] / v["total_executions"] if v["total_executions"] else 0}
            for v in stats.values()
        ]


audit_service = AuditService()
