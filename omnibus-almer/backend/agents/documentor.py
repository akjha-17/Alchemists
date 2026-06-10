from agents.base_agent import BaseAgent
from models import Action, ActionType
from data.cypher_queries import DOCUMENTOR_QUERY
from data.prompt_templates import DOCUMENTOR_SYSTEM, DOCUMENTOR_USER


class DocumentorAgent(BaseAgent):
    agent_name = "Documentor"
    requires_llm = True

    def _get_cypher_query(self, input_data: dict) -> str:
        return DOCUMENTOR_QUERY

    def _get_query_params(self, input_data: dict) -> dict:
        return {"iteration_name": input_data.get("iteration", "Sprint 1 - Sample Management")}

    def _get_system_prompt(self) -> str:
        return DOCUMENTOR_SYSTEM

    def _build_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        seen_wi: set[str] = set()
        seen_docs: set[str] = set()
        work_items: list[str] = []
        doc_sections: list[str] = []

        for record in graph_context:
            if record.get("wi_title"):
                key = record["wi_title"]
                if key not in seen_wi:
                    seen_wi.add(key)
                    work_items.append(
                        f"- [{record.get('wi_type', 'Story')}] {record['wi_title']} ({record.get('wi_state', 'Done')})"
                    )
            if record.get("doc_heading"):
                key = f"{record.get('doc_name', '')}|{record['doc_heading']}"
                if key not in seen_docs:
                    seen_docs.add(key)
                    doc_sections.append(f"- {record.get('doc_name', '')}: {record['doc_heading']}")

        report_type = input_data.get("reportType", "sprint_report")
        return DOCUMENTOR_USER.format(
            report_type=report_type,
            iteration=input_data.get("iteration", "Sprint 1 - Sample Management"),
            work_items="\n".join(work_items) or "No work items found.",
            doc_sections="\n".join(doc_sections) or "No documentation sections affected.",
        )

    def _create_action(self, input_data: dict, graph_context: list[dict], llm_response: str) -> Action:
        report_type = input_data.get("reportType", "sprint_report")
        action_type = (
            ActionType.STORE_RELEASE_NOTES if report_type == "release_notes"
            else ActionType.STORE_SPRINT_REPORT
        )
        return Action(
            action_type=action_type,
            source_agent=self.agent_name,
            payload={
                "content": llm_response,
                "report_type": report_type,
                "iteration": input_data.get("iteration", "Sprint 1 - Sample Management"),
            },
            metadata={"work_items_included": len([r for r in graph_context if "wi_title" in r])},
        )
