from agents.base_agent import BaseAgent
from models import Action, ActionType
from data.cypher_queries import SECURITY_REVIEWER_QUERY
from data.prompt_templates import SECURITY_REVIEWER_SYSTEM, SECURITY_REVIEWER_USER


class SecurityReviewerAgent(BaseAgent):
    agent_name = "SecurityReviewer"
    requires_llm = True

    def _get_cypher_query(self, input_data: dict) -> str:
        return SECURITY_REVIEWER_QUERY

    def _get_query_params(self, input_data: dict) -> dict:
        return {"pr_id": input_data.get("prId", "")}

    def _get_system_prompt(self) -> str:
        return SECURITY_REVIEWER_SYSTEM

    def _build_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        seen: set[str] = set()
        findings: list[str] = []
        for record in graph_context:
            rule = record.get("finding_rule")
            if not rule:
                continue
            # Cartesian fan-out (one row per (finding, method) pair) duplicates findings.
            key = f"{rule}|{record.get('method_name', '')}|{record.get('line_number', '')}"
            if key in seen:
                continue
            seen.add(key)
            findings.append(
                f"- [{record.get('finding_severity', 'Medium')}] {rule} "
                f"in {record.get('method_name', 'unknown')} (line {record.get('line_number', '?')})"
            )

        return SECURITY_REVIEWER_USER.format(
            findings="\n".join(findings) or "No security findings detected.",
            pr_id=input_data.get("prId", ""),
        )

    def _create_action(self, input_data: dict, graph_context: list[dict], llm_response: str) -> Action:
        # De-duplicate findings before counting so cartesian fan-out doesn't inflate critical_vulnerabilities.
        unique_findings: dict[str, dict] = {}
        for r in graph_context:
            rule = r.get("finding_rule")
            if not rule:
                continue
            key = f"{rule}|{r.get('method_name', '')}|{r.get('line_number', '')}"
            unique_findings.setdefault(key, r)
        has_critical = any(r.get("finding_severity") == "Critical" for r in unique_findings.values())
        return Action(
            action_type=ActionType.CREATE_BUG if has_critical else ActionType.ADD_PR_COMMENT,
            source_agent=self.agent_name,
            payload={
                "pr_id": input_data.get("prId", ""),
                "content": llm_response,
                "critical_vulnerabilities": sum(1 for r in unique_findings.values() if r.get("finding_severity") == "Critical"),
                "total_findings": len(unique_findings),
            },
            metadata={"has_critical": has_critical},
        )
