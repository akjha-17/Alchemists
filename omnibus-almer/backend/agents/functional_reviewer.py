from agents.base_agent import BaseAgent
from models import Action, ActionType
from data.cypher_queries import FUNCTIONAL_REVIEWER_QUERY
from data.prompt_templates import FUNCTIONAL_REVIEWER_SYSTEM, FUNCTIONAL_REVIEWER_USER


class FunctionalReviewerAgent(BaseAgent):
    agent_name = "FunctionalReviewer"
    requires_llm = True

    def _get_cypher_query(self, input_data: dict) -> str:
        return FUNCTIONAL_REVIEWER_QUERY

    def _get_query_params(self, input_data: dict) -> dict:
        return {"pr_id": input_data.get("prId", ""), "work_item_id": input_data.get("workItemId", "")}

    def _get_system_prompt(self) -> str:
        return FUNCTIONAL_REVIEWER_SYSTEM

    def _build_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        ac_list = []
        methods_changed = []
        test_coverage = []

        for record in graph_context:
            if "acceptance_criteria" in record:
                ac_list.append(record["acceptance_criteria"])
            if "method_name" in record:
                methods_changed.append(f"{record.get('class_name', '')}.{record['method_name']}()")
            if "test_name" in record:
                test_coverage.append(f"{record['test_name']} → {record.get('tested_method', '')}")

        return FUNCTIONAL_REVIEWER_USER.format(
            acceptance_criteria="\n".join(ac_list) or "No acceptance criteria found.",
            methods_changed="\n".join(f"- {m}" for m in methods_changed) or "No methods identified.",
            test_coverage="\n".join(f"- {t}" for t in test_coverage) or "No test mappings found.",
        )

    def _create_action(self, input_data: dict, graph_context: list[dict], llm_response: str) -> Action:
        return Action(
            action_type=ActionType.ADD_PR_COMMENT,
            source_agent=self.agent_name,
            payload={
                "pr_id": input_data.get("prId", ""),
                "comment": llm_response,
                "review_type": "functional_coverage",
            },
            metadata={"work_item_id": input_data.get("workItemId", "")},
        )
