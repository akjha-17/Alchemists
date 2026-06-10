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
        ac_text: str | None = None
        seen_methods: set[str] = set()
        seen_tests: set[str] = set()
        methods_changed: list[str] = []
        test_coverage: list[str] = []

        for record in graph_context:
            # acceptance_criteria is a property on WorkItem — same value on every row.
            if ac_text is None and record.get("acceptance_criteria"):
                ac_text = record["acceptance_criteria"]
            if record.get("method_name"):
                key = f"{record.get('class_name', '')}.{record['method_name']}"
                if key not in seen_methods:
                    seen_methods.add(key)
                    methods_changed.append(f"{record.get('class_name', '')}.{record['method_name']}()")
            if record.get("test_name"):
                key = f"{record['test_name']}|{record.get('tested_method', '')}"
                if key not in seen_tests:
                    seen_tests.add(key)
                    test_coverage.append(f"{record['test_name']} → {record.get('tested_method', '')}")

        return FUNCTIONAL_REVIEWER_USER.format(
            acceptance_criteria=ac_text or "No acceptance criteria found.",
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
