from agents.base_agent import BaseAgent
from models import Action, ActionType
from data.cypher_queries import SUPPORT_AGENT_QUERY
from data.prompt_templates import SUPPORT_AGENT_SYSTEM, SUPPORT_AGENT_USER


class SupportAgent(BaseAgent):
    agent_name = "SupportAgent"
    requires_llm = True

    def _get_cypher_query(self, input_data: dict) -> str:
        return SUPPORT_AGENT_QUERY

    def _get_query_params(self, input_data: dict) -> dict:
        return {"incident_id": input_data.get("incidentId", "")}

    def _get_system_prompt(self) -> str:
        return SUPPORT_AGENT_SYSTEM

    def _build_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        if not graph_context:
            return (
                f"## Incident ID: {input_data.get('incidentId', 'UNKNOWN')}\n\n"
                "No incident found with this ID in the knowledge graph.\n"
                "Provide a general investigation template noting the incident was not found."
            )

        ctx = graph_context[0]

        # Format related methods
        methods = ctx.get("related_methods") or []
        methods_str = ", ".join(methods) if methods else "None identified"

        # Format flow metrics
        flow_metrics = ctx.get("flow_metrics") or []
        flow_str = "\n".join(
            f"- Flow: {fm.get('flow', 'N/A')} | "
            f"Fragility: {fm.get('fragility', 0):.4f} | "
            f"Risk: {fm.get('risk', 0):.4f} | "
            f"Env: {fm.get('env', 'N/A')}"
            for fm in flow_metrics
            if fm.get("flow")
        ) or "No flow metrics available."

        # Format similar incidents
        similar = ctx.get("similar_incidents") or []
        similar_str = "\n".join(
            f"- {s.get('id', '?')}: {s.get('title', 'N/A')}\n"
            f"  Root Cause: {s.get('root_cause', 'Not documented')}\n"
            f"  Resolution: {s.get('resolution', 'Not documented')}"
            for s in similar
            if s.get("id")
        ) or "No similar historical incidents found."

        # Format related work item
        wi_id = ctx.get("related_wi_id")
        wi_title = ctx.get("related_wi_title")
        related_wi = f"{wi_id}: {wi_title}" if wi_id else "None directly linked"

        return SUPPORT_AGENT_USER.format(
            incident_title=ctx.get("incident_title", "Unknown"),
            severity=ctx.get("incident_severity", "Unknown"),
            environment=ctx.get("incident_environment", "Unknown"),
            status=ctx.get("incident_status", "Unknown"),
            description=ctx.get("incident_description", "No description available"),
            related_methods=methods_str,
            flow_metrics=flow_str,
            similar_incidents=similar_str,
            related_wi=related_wi,
        )

    def _create_action(self, input_data: dict, graph_context: list[dict], llm_response: str) -> Action:
        ctx = graph_context[0] if graph_context else {}
        return Action(
            action_type=ActionType.STORE_INVESTIGATION,
            source_agent=self.agent_name,
            payload={
                "incident_id": input_data.get("incidentId", ""),
                "incident_title": ctx.get("incident_title", "Unknown"),
                "investigation_report": llm_response,
                "related_methods": ctx.get("related_methods") or [],
                "flow_metrics": ctx.get("flow_metrics") or [],
                "similar_incidents_count": len(ctx.get("similar_incidents") or []),
                "references": {
                    "documents": ctx.get("related_documents") or [],
                    "work_items": ctx.get("related_work_items") or [],
                    "bugs": ctx.get("related_bugs") or [],
                    "similar_incidents": ctx.get("similar_incidents") or [],
                },
            },
        )
