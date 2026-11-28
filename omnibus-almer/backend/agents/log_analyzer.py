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
        exception_summary = {}
        high_risk_flows = []

        for record in graph_context:
            if "flow_id" in record:
                exc_types = record.get("exception_types") or []
                exc_str = ", ".join(exc_types) or "none"
                fragility = record.get("fragility_score") or 0
                risk = record.get("risk_score") or 0
                criticality = record.get("criticality_score") or 0

                flows.append(
                    f"- Flow: {record['flow_id']} [{record.get('environment', '')}]\n"
                    f"  Path: {record.get('path_sequence', 'N/A')}\n"
                    f"  Calls: {record.get('total_calls', 0)} | "
                    f"Exceptions: {record.get('exception_count', 0)} | "
                    f"Fragility: {fragility:.4f} | "
                    f"Criticality: {criticality:.4f} | "
                    f"Risk: {risk:.4f}\n"
                    f"  Exception types: {exc_str}"
                )

                # Aggregate exception types
                for et in exc_types:
                    exception_summary[et] = exception_summary.get(et, 0) + 1

                if risk > 0.5:
                    high_risk_flows.append(f"  ⚠ {record['flow_id']} (risk={risk:.4f})")

        # Build exception breakdown section
        exc_breakdown = "\n".join(
            f"- {name}: appears in {count} flow(s)"
            for name, count in sorted(exception_summary.items(), key=lambda x: -x[1])
        ) or "No exceptions observed."

        # Build high-risk callout
        risk_callout = "\n".join(high_risk_flows) or "No flows above risk threshold 0.5."

        enhanced_prompt = (
            f"## Analysis Type: {input_data.get('analysisType', 'fragility')}\n\n"
            f"## Exception Type Breakdown\n{exc_breakdown}\n\n"
            f"## High-Risk Flows (risk > 0.5)\n{risk_callout}\n\n"
            f"## Flow Metrics (sorted by fragility)\n"
            + ("\n".join(flows) or "No flow data available.")
            + "\n\n## Correlated Incidents\nNo incidents directly linked to flows.\n\n"
            "Analyze these flows and provide:\n"
            "1. A prioritized list of fragile flows with root-cause hypotheses\n"
            "2. Exception correlation analysis (which exception types cluster together)\n"
            "3. Actionable recommendations per high-risk flow\n"
            "4. Trend indicators (criticality vs fragility divergence)"
        )

        return enhanced_prompt

    def _create_action(self, input_data: dict, graph_context: list[dict], llm_response: str) -> Action:
        exception_summary = {}
        flow_data = []
        for r in graph_context:
            if "flow_id" in r:
                flow_data.append({
                    "flow_id": r.get("flow_id", ""),
                    "path_sequence": r.get("path_sequence", ""),
                    "total_calls": r.get("total_calls", 0),
                    "exception_count": r.get("exception_count", 0),
                    "fragility_score": r.get("fragility_score", 0),
                    "criticality_score": r.get("criticality_score", 0),
                    "risk_score": r.get("risk_score", 0),
                    "environment": r.get("environment", ""),
                    "exception_types": r.get("exception_types", []),
                })
                for et in (r.get("exception_types") or []):
                    exception_summary[et] = exception_summary.get(et, 0) + 1

        return Action(
            action_type=ActionType.STORE_ANALYSIS,
            source_agent=self.agent_name,
            payload={
                "analysis": llm_response,
                "analysis_type": input_data.get("analysisType", "fragility"),
                "flows_analyzed": len(flow_data),
                "exception_breakdown": exception_summary,
                "high_risk_count": len([f for f in flow_data if (f.get("risk_score") or 0) > 0.5]),
                "flow_data": flow_data,
            },
            metadata={"trigger": "user_request"},
        )
