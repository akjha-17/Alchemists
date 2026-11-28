from agents.base_agent import BaseAgent
from models import Action, ActionType
from data.cypher_queries import PROMPT_ENGINEER_QUERY
from data.prompt_templates import PROMPT_ENGINEER_SYSTEM


PROMPT_ENGINEER_REMEDIATION_QUERY = """
MATCH (pr:PullRequest {pr_id: $pr_id})
    -[:CONTAINS]->(c:Commit)
    -[:MODIFIES]->(f:File)
    -[:CONTAINS]->(cls:Class)
    -[:CONTAINS]->(m:Method)
OPTIONAL MATCH (m)-[:HAS_FINDING]->(sf:SecurityFinding)
OPTIONAL MATCH (ut:UnitTest)-[:TESTS]->(m)
OPTIONAL MATCH (pr)<-[:ASSOCIATED_WITH]-(wi:WorkItem)
RETURN
    pr.title AS pr_title,
    pr.pr_id AS pr_id,
    wi.title AS wi_title,
    wi.acceptance_criteria AS wi_ac,
    f.path AS file_path,
    cls.name AS class_name,
    m.name AS method_name,
    m.signature AS method_signature,
    sf.rule_id AS finding_rule,
    sf.severity AS finding_severity,
    sf.line_number AS finding_line,
    sf.status AS finding_status,
    sf.source AS finding_source,
    ut.name AS test_name
LIMIT 50
"""


class PromptEngineerAgent(BaseAgent):
    agent_name = "PromptEngineer"
    requires_llm = False  # Primarily graph traversal + template assembly

    def _get_cypher_query(self, input_data: dict) -> str:
        mode = input_data.get("mode", "implementation")
        if mode == "remediation":
            return PROMPT_ENGINEER_REMEDIATION_QUERY
        return PROMPT_ENGINEER_QUERY

    def _get_query_params(self, input_data: dict) -> dict:
        mode = input_data.get("mode", "implementation")
        if mode == "remediation":
            return {"pr_id": input_data.get("prId", "PR-108")}
        return {"work_item_id": input_data.get("workItemId", "")}

    def _get_system_prompt(self) -> str:
        return PROMPT_ENGINEER_SYSTEM

    def _build_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        mode = input_data.get("mode", "implementation")
        if mode == "remediation":
            return self._assemble_remediation_prompt(input_data, graph_context)
        return self._assemble_coding_prompt(input_data, graph_context)

    def _assemble_coding_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        """Pure graph traversal result → structured coding prompt template.

        Cypher cross-joins (WorkItem → DocumentSection x PR → Method x Bug)
        produce one row per Cartesian combination, so we de-duplicate per list.
        """
        wi_info = ""
        seen_docs: set[str] = set()
        seen_methods: set[str] = set()
        seen_bugs: set[str] = set()
        seen_tests: set[str] = set()
        doc_sections: list[str] = []
        methods: list[str] = []
        bugs: list[str] = []
        tests: list[str] = []

        for record in graph_context:
            if record.get("wi_title") and not wi_info:
                wi_info = f"**{record['wi_title']}**\n\n{record.get('wi_description', '') or ''}\n\n**Acceptance Criteria:**\n{record.get('wi_ac', 'N/A') or 'N/A'}"
            if record.get("doc_heading"):
                key = record["doc_heading"]
                if key not in seen_docs:
                    seen_docs.add(key)
                    doc_sections.append(f"- **{record['doc_heading']}**: {(record.get('doc_content', '') or '')[:300]}")
            if record.get("method_name"):
                key = f"{record.get('class_name', '')}.{record['method_name']}"
                if key not in seen_methods:
                    seen_methods.add(key)
                    methods.append(f"- `{record.get('class_name', '')}.{record['method_name']}()` in `{record.get('file_path', '')}`")
            if record.get("bug_title"):
                key = record.get("bug_id") or record["bug_title"]
                if key not in seen_bugs:
                    seen_bugs.add(key)
                    bugs.append(f"- [{record.get('bug_id', '')}] {record['bug_title']}: {record.get('bug_root_cause', '')}")
            if record.get("test_name"):
                key = f"{record['test_name']}|{record.get('tested_method', '')}"
                if key not in seen_tests:
                    seen_tests.add(key)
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
        mode = input_data.get("mode", "implementation")
        return Action(
            action_type=ActionType.STORE_PROMPT,
            source_agent=self.agent_name,
            payload={
                "prompt": llm_response,
                "work_item_id": input_data.get("workItemId", ""),
                "pr_id": input_data.get("prId", ""),
                "mode": mode,
                "graph_nodes_used": len(graph_context),
                "llm_used": False,
            },
            metadata={"mode": mode},
        )

    def _format_result(self, graph_context: list[dict]) -> str:
        return self._assemble_coding_prompt({}, graph_context)

    def _assemble_remediation_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        """Assemble a remediation prompt from security/functional review findings."""
        pr_title = ""
        wi_info = ""
        findings = {}  # severity -> list of findings
        affected_methods = []
        existing_tests = []

        for record in graph_context:
            if record.get("pr_title") and not pr_title:
                pr_title = record["pr_title"]
            if record.get("wi_title") and not wi_info:
                wi_info = f"**{record['wi_title']}**\nAC: {record.get('wi_ac', 'N/A') or 'N/A'}"

            if record.get("finding_rule"):
                severity = record.get("finding_severity", "Unknown")
                if severity not in findings:
                    findings[severity] = []
                entry = (
                    f"- **{record['finding_rule']}** ({severity}) "
                    f"in `{record.get('class_name', '')}.{record.get('method_name', '')}()` "
                    f"at line {record.get('finding_line', '?')} "
                    f"[Source: {record.get('finding_source', 'unknown')}]"
                )
                if entry not in findings[severity]:
                    findings[severity].append(entry)

            if record.get("method_name"):
                method_entry = f"- `{record.get('class_name', '')}.{record['method_name']}()` in `{record.get('file_path', '')}`"
                if method_entry not in affected_methods:
                    affected_methods.append(method_entry)

            if record.get("test_name"):
                test_entry = f"- `{record['test_name']}`"
                if test_entry not in existing_tests:
                    existing_tests.append(test_entry)

        # Format findings by severity
        findings_str = ""
        for severity in ["Critical", "High", "Medium", "Low"]:
            if severity in findings:
                findings_str += f"\n### {severity}\n" + "\n".join(findings[severity]) + "\n"

        prompt = f"""# Remediation Prompt for PR: {input_data.get('prId', '')}

## PR Context
**Title:** {pr_title or 'Unknown PR'}
{wi_info or ''}

## Security & Review Findings to Fix
{findings_str or 'No findings detected — this PR may have passed review.'}

## Affected Methods (must be remediated)
{chr(10).join(affected_methods) if affected_methods else 'No methods identified.'}

## Existing Tests (must pass after fix)
{chr(10).join(existing_tests) if existing_tests else 'No existing tests — new tests should be created.'}

## Remediation Instructions
- Address ALL findings above, starting with Critical severity
- Do NOT change method signatures unless required for the fix
- Ensure existing unit tests continue to pass
- Add new test cases for each remediated finding
- Document the fix rationale in code comments
"""
        return prompt
