from agents.base_agent import BaseAgent
from models import Action, ActionType
from data.cypher_queries import RELEASE_PLANNER_QUERY
from data.prompt_templates import RELEASE_PLANNER_SYSTEM, RELEASE_PLANNER_USER


class ReleasePlannerAgent(BaseAgent):
    agent_name = "ReleasePlanner"
    requires_llm = True

    def _get_cypher_query(self, input_data: dict) -> str:
        return RELEASE_PLANNER_QUERY

    def _get_query_params(self, input_data: dict) -> dict:
        return {"iteration_name": input_data.get("iteration", "Sprint 1 - Sample Management")}

    def _get_system_prompt(self) -> str:
        return RELEASE_PLANNER_SYSTEM

    def _build_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        components = []
        pipelines = []

        for record in graph_context:
            if "file_path" in record:
                components.append(f"- {record['file_path']} (changed in {record.get('commit_hash', '???')[:7]})")
            if "pipeline_name" in record:
                pipelines.append(f"- {record['pipeline_name']} (release: {record.get('release_name', 'N/A')})")

        return RELEASE_PLANNER_USER.format(
            iteration=input_data.get("iteration", "Sprint 1 - Sample Management"),
            changed_components="\n".join(components) or "No file changes tracked.",
            pipelines="\n".join(pipelines) or "No pipelines identified.",
        )

    def _create_action(self, input_data: dict, graph_context: list[dict], llm_response: str) -> Action:
        return Action(
            action_type=ActionType.STORE_DEPLOYMENT_PLAN,
            source_agent=self.agent_name,
            payload={
                "plan": llm_response,
                "iteration": input_data.get("iteration", "Sprint 1 - Sample Management"),
                "components_affected": len([r for r in graph_context if "file_path" in r]),
            },
            metadata={"trigger": "user_request"},
        )
