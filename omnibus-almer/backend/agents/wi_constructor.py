from agents.base_agent import BaseAgent
from models import Action, ActionType
from data.cypher_queries import WI_CONSTRUCTOR_QUERY
from data.prompt_templates import WI_CONSTRUCTOR_SYSTEM, WI_CONSTRUCTOR_USER


class WIConstructorAgent(BaseAgent):
    agent_name = "WIConstructor"
    requires_llm = True

    def _get_cypher_query(self, input_data: dict) -> str:
        return WI_CONSTRUCTOR_QUERY

    def _get_query_params(self, input_data: dict) -> dict:
        return {"search_text": input_data.get("description", "")}

    def _get_system_prompt(self) -> str:
        return WI_CONSTRUCTOR_SYSTEM

    def _build_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        doc_sections = "\n".join(
            [f"- {r.get('heading', 'N/A')}: {r.get('content', '')[:200]}" for r in graph_context]
        )
        return WI_CONSTRUCTOR_USER.format(
            description=input_data.get("description", ""),
            context=doc_sections or "No related documentation found.",
        )

    def _create_action(self, input_data: dict, graph_context: list[dict], llm_response: str) -> Action:
        return Action(
            action_type=ActionType.CREATE_WORK_ITEM,
            source_agent=self.agent_name,
            payload={
                "content": llm_response,
                "input_description": input_data.get("description", ""),
                "related_docs": len(graph_context),
            },
            metadata={"trigger": "user_request"},
        )
