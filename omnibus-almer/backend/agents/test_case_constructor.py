from agents.base_agent import BaseAgent
from models import Action, ActionType
from data.cypher_queries import TEST_CASE_CONSTRUCTOR_QUERY
from data.prompt_templates import TEST_CASE_SYSTEM, TEST_CASE_USER


class TestCaseConstructorAgent(BaseAgent):
    agent_name = "TestCaseConstructor"
    requires_llm = True

    def _get_cypher_query(self, input_data: dict) -> str:
        return TEST_CASE_CONSTRUCTOR_QUERY

    def _get_query_params(self, input_data: dict) -> dict:
        return {"work_item_id": input_data.get("workItemId", "")}

    def _get_system_prompt(self) -> str:
        return TEST_CASE_SYSTEM

    def _build_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        ac_text: str | None = None
        seen_methods: set[str] = set()
        seen_tests: set[str] = set()
        methods: list[str] = []
        existing_tests: list[str] = []

        for record in graph_context:
            if ac_text is None and record.get("acceptance_criteria"):
                ac_text = record["acceptance_criteria"]
            if record.get("method_name"):
                key = f"{record.get('class_name', '')}.{record['method_name']}"
                if key not in seen_methods:
                    seen_methods.add(key)
                    methods.append(f"{record.get('class_name', '')}.{record['method_name']}()")
            if record.get("test_name"):
                key = record["test_name"]
                if key not in seen_tests:
                    seen_tests.add(key)
                    existing_tests.append(record["test_name"])

        return TEST_CASE_USER.format(
            acceptance_criteria=ac_text or "N/A",
            methods="\n".join(f"- {m}" for m in methods) or "N/A",
            existing_tests="\n".join(f"- {t}" for t in existing_tests) or "None found.",
        )

    def _create_action(self, input_data: dict, graph_context: list[dict], llm_response: str) -> Action:
        return Action(
            action_type=ActionType.STORE_TEST_PLAN,
            source_agent=self.agent_name,
            payload={
                "test_plan": llm_response,
                "work_item_id": input_data.get("workItemId", ""),
                "methods_covered": len([r for r in graph_context if "method_name" in r]),
            },
            metadata={"trigger": "user_request"},
        )
