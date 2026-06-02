from agents.base_agent import BaseAgent
from models import Action, ActionType
from data.cypher_queries import PROMPT_ENGINEER_QUERY
from data.prompt_templates import PROMPT_ENGINEER_SYSTEM


class PromptEngineerAgent(BaseAgent):
    agent_name = "PromptEngineer"
    requires_llm = False  # Primarily graph traversal + template assembly

    def _get_cypher_query(self, input_data: dict) -> str:
        return PROMPT_ENGINEER_QUERY

    def _get_query_params(self, input_data: dict) -> dict:
        return {"work_item_id": input_data.get("workItemId", "")}

    def _get_system_prompt(self) -> str:
        return PROMPT_ENGINEER_SYSTEM

    def _build_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        # This agent assembles a prompt FROM graph context, not FOR an LLM
        return self._assemble_coding_prompt(input_data, graph_context)

    def _assemble_coding_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        """Pure graph traversal result → structured coding prompt template."""
        wi_info = ""
        doc_sections = []
        methods = []
        bugs = []
        tests = []

        for record in graph_context:
            if record.get("wi_title") and not wi_info:
                wi_info = f"**{record['wi_title']}**\n\n{record.get('wi_description', '') or ''}\n\n**Acceptance Criteria:**\n{record.get('wi_ac', 'N/A') or 'N/A'}"
            if record.get("doc_heading"):
                doc_sections.append(f"- **{record['doc_heading']}**: {(record.get('doc_content', '') or '')[:300]}")
            if record.get("method_name"):
                methods.append(f"- `{record.get('class_name', '')}.{record['method_name']}()` in `{record.get('file_path', '')}`")
            if record.get("bug_title"):
                bugs.append(f"- [{record.get('bug_id', '')}] {record['bug_title']}: {record.get('bug_root_cause', '')}")
            if record.get("test_name"):
                tests.append(f"- `{record['test_name']}` covers `{record.get('tested_method', '')}`")

        prompt = f"""# Coding Prompt for Work Item

## Business Context
{wi_info or 'No work item details available.'}

## Related Documentation
{chr(10).join(doc_sections) if doc_sections else 'No related documentation found.'}

## Technical Context (Candidate Code Areas)
{chr(10).join(methods) if methods else 'No existing methods identified.'}

## Historical Defects in This Area
{chr(10).join(bugs) if bugs else 'No historical bugs found in related code.'}

## Unit Tests Likely Affected
{chr(10).join(tests) if tests else 'No existing unit tests mapped to these methods.'}

## Implementation Notes
- Follow existing patterns in the codebase
- Ensure all acceptance criteria are addressed
- Update/create unit tests for any modified methods
- Consider edge cases from historical bugs above
"""
        return prompt

    def _create_action(self, input_data: dict, graph_context: list[dict], llm_response: str) -> Action:
        return Action(
            action_type=ActionType.STORE_PROMPT,
            source_agent=self.agent_name,
            payload={
                "prompt": llm_response,  # This IS the assembled prompt
                "work_item_id": input_data.get("workItemId", ""),
                "graph_nodes_used": len(graph_context),
                "llm_used": False,
            },
            metadata={"mode": "graph_traversal_only"},
        )

    def _format_result(self, graph_context: list[dict]) -> str:
        return self._assemble_coding_prompt({}, graph_context)
