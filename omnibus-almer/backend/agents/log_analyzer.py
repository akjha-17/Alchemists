from agents.base_agent import BaseAgent
from models import Action, ActionType
from data.cypher_queries import LOG_ANALYZER_QUERY
from data.prompt_templates import LOG_ANALYZER_SYSTEM, LOG_ANALYZER_USER


class LogAnalyzerAgent(BaseAgent):
    agent_name = "LogAnalyzer"
    requires_llm = True

    def _get_cypher_query(self, input_data: dict) -> str:
        return LOG_ANALYZER_QUERY

    def _get_query_params(self, input_data: dict) -> dict:
        return {"limit": input_data.get("limit", 20)}

    def _get_system_prompt(self) -> str:
        return LOG_ANALYZER_SYSTEM

    def _build_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        flows = []
        incidents = []

        for record in graph_context:
            if "flow_id" in record:
                flows.append(
                    f"- Flow {record['flow_id']}: {record.get('path_sequence', '')} | "
                    f"Calls: {record.get('total_calls', 0)} | "
                    f"Exceptions: {record.get('exception_count', 0)} | "
                    f"Fragility: {record.get('fragility_score', 0):.2f}"
                )
            if "incident_title" in record:
                incidents.append(f"- [{record.get('incident_severity', '')}] {record['incident_title']}")

        return LOG_ANALYZER_USER.format(
            flows="\n".join(flows) or "No flow data available.",
            incidents="\n".join(incidents) or "No incidents correlated.",
            analysis_type=input_data.get("analysisType", "fragility"),
        )

    def _create_action(self, input_data: dict, graph_context: list[dict], llm_response: str) -> Action:
        return Action(
            action_type=ActionType.STORE_ANALYSIS,
            source_agent=self.agent_name,
            payload={
                "analysis": llm_response,
                "analysis_type": input_data.get("analysisType", "fragility"),
                "flows_analyzed": len([r for r in graph_context if "flow_id" in r]),
                "flow_data": [
                    {
                        "flow_id": r.get("flow_id", ""),
                        "path_sequence": r.get("path_sequence", ""),
                        "total_calls": r.get("total_calls", 0),
                        "exception_count": r.get("exception_count", 0),
                        "fragility_score": r.get("fragility_score", 0),
                    }
                    for r in graph_context
                    if "flow_id" in r
                ],
            },
            metadata={"trigger": "user_request"},
        )
