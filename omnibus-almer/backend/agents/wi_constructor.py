from agents.base_agent import BaseAgent
from models import Action, ActionType
from data.cypher_queries import WI_CONSTRUCTOR_QUERY
from data.prompt_templates import WI_CONSTRUCTOR_SYSTEM, WI_CONSTRUCTOR_USER


WI_SECURITY_ISSUE_QUERY = """
MATCH (sf:SecurityFinding {rule_id: $finding_id})<-[:HAS_FINDING]-(m:Method)
    <-[:CONTAINS]-(cls:Class)<-[:CONTAINS]-(f:File)
OPTIONAL MATCH (f)<-[:MODIFIES]-(c:Commit)<-[:CONTAINS]-(pr:PullRequest)
    <-[:ASSOCIATED_WITH]-(wi:WorkItem)
OPTIONAL MATCH (wi)-[:REFERENCES]->(ds:DocumentSection)
RETURN
    sf.rule_id AS finding_rule, sf.severity AS finding_severity,
    m.name AS method_name, cls.name AS class_name, f.path AS file_path,
    wi.title AS related_wi_title, wi.work_item_id AS related_wi_id,
    ds.title AS doc_heading, ds.content AS doc_content
LIMIT 20
"""

WI_FLOW_REMEDIATION_QUERY = """
MATCH (flow:Flow {name: $flow_name})-[:HAS_METRIC]->(fm:FlowMetric)-[:OBSERVED_IN]->(env:Environment)
WHERE fm.period_type = 'MONTHLY'
WITH flow, fm, env ORDER BY fm.period_start DESC
WITH flow, collect(fm)[0] AS latest, env
OPTIONAL MATCH (flow)-[:HAS_METRIC]->(fm2:FlowMetric)-[:HAS_EXCEPTION]->(exc:ExceptionType)
OPTIONAL MATCH (flow)-[:STARTS_WITH|CONTAINS*1..3]->(m:Method)<-[:CONTAINS]-(cls:Class)
OPTIONAL MATCH (m)<-[:MODIFIES]-(c:Commit)<-[:CONTAINS]-(pr:PullRequest)<-[:ASSOCIATED_WITH]-(wi:WorkItem)
RETURN DISTINCT
    flow.name AS flow_name, flow.flow_signature AS flow_signature,
    latest.fragility_score AS fragility_score, latest.risk_score AS risk_score,
    latest.exception_count AS exception_count, latest.total_calls AS total_calls,
    env.name AS environment,
    collect(DISTINCT exc.exception_name) AS exception_types,
    m.name AS method_name, cls.name AS class_name,
    wi.title AS related_wi_title, wi.work_item_id AS related_wi_id
LIMIT 20
"""

WI_CANDIDATE_SYSTEM = """You are a Work Item Candidate Discovery agent. Analyze the provided input and identify candidate work items.

For each candidate, generate:
- candidate_type: Feature | Bug | Technical Improvement | Action Item
- candidate_title: concise title
- candidate_summary: 1-2 sentence description
- candidate_keywords: comma-separated keywords for context retrieval
- evidence: the specific input text that supports this candidate

Output as a numbered list with these fields clearly labeled. Identify ALL distinct candidates — do not merge multiple items."""

WI_DRAFT_SYSTEM = """You are a Work Item Constructor agent. Given approved candidates and their retrieved context from the knowledge graph, generate implementation-ready Work Item drafts.

For each candidate, generate:
- Title
- Description (detailed implementation description)
- Acceptance Criteria (numbered, testable)
- Priority Recommendation (Critical/High/Medium/Low with justification)
- Related Entities (the graph nodes that informed this WI)

Be specific. Each AC must be independently testable."""


class WIConstructorAgent(BaseAgent):
    agent_name = "WIConstructor"
    requires_llm = True

    def _get_cypher_query(self, input_data: dict) -> str:
        mode = input_data.get("mode", "description")
        if mode == "security_issue":
            return WI_SECURITY_ISSUE_QUERY
        elif mode == "flow_remediation":
            return WI_FLOW_REMEDIATION_QUERY
        return WI_CONSTRUCTOR_QUERY

    def _get_query_params(self, input_data: dict) -> dict:
        mode = input_data.get("mode", "description")
        if mode == "security_issue":
            return {"finding_id": input_data.get("findingId", "")}
        elif mode == "flow_remediation":
            return {"flow_name": input_data.get("flowName", "")}
        return {"search_text": input_data.get("description", "")}

    def _get_system_prompt(self) -> str:
        return WI_CANDIDATE_SYSTEM

    def _build_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        mode = input_data.get("mode", "description")

        if mode == "security_issue":
            return self._build_security_prompt(input_data, graph_context)
        elif mode == "flow_remediation":
            return self._build_flow_prompt(input_data, graph_context)
        elif mode == "transcript":
            return self._build_transcript_prompt(input_data, graph_context)
        else:
            # Original description mode
            doc_sections = "\n".join(
                [f"- {r.get('heading', 'N/A')}: {r.get('content', '')[:200]}" for r in graph_context]
            )
            return WI_CONSTRUCTOR_USER.format(
                description=input_data.get("description", ""),
                context=doc_sections or "No related documentation found.",
            )

    def _build_transcript_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        transcript = input_data.get("transcript", input_data.get("description", ""))
        doc_context = "\n".join(
            f"- {r.get('heading', 'N/A')}: {r.get('content', '')[:200]}" for r in graph_context
        )
        return f"""## Meeting Transcript
{transcript}

## Related Documentation Context
{doc_context or 'No related documentation found.'}

## Instructions
Analyze this meeting transcript and identify ALL candidate work items:
- Features discussed
- Bugs reported
- Technical improvements mentioned
- Action items assigned

For each candidate, provide: candidate_type, candidate_title, candidate_summary, candidate_keywords, and evidence (quote from transcript)."""

    def _build_security_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        findings_info = []
        related_wis = []
        doc_context = []

        for record in graph_context:
            if record.get("finding_rule"):
                findings_info.append(
                    f"- {record['finding_rule']} ({record.get('finding_severity', '')}) "
                    f"in {record.get('class_name', '')}.{record.get('method_name', '')}() "
                    f"[{record.get('file_path', '')}]"
                )
            if record.get("related_wi_id"):
                related_wis.append(f"- [{record['related_wi_id']}] {record.get('related_wi_title', '')}")
            if record.get("doc_heading"):
                doc_context.append(f"- {record['doc_heading']}: {(record.get('doc_content', '') or '')[:200]}")

        return f"""## Security Finding
{chr(10).join(findings_info) or 'Finding not found in graph.'}

## Related Historical Work Items
{chr(10).join(related_wis) or 'None found.'}

## Related Documentation
{chr(10).join(doc_context) or 'None found.'}

## Instructions
Generate a remediation Work Item draft for this security finding. Include:
- Title (clear remediation action)
- Description (what needs to be fixed and why)
- Acceptance Criteria (how to verify the fix)
- Priority based on severity
- Related methods that need modification"""

    def _build_flow_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        flow_info = ""
        exception_types = set()
        methods = []
        related_wis = []

        for record in graph_context:
            if record.get("flow_name") and not flow_info:
                flow_info = (
                    f"Flow: {record['flow_name']}\n"
                    f"Signature: {record.get('flow_signature', 'N/A')}\n"
                    f"Environment: {record.get('environment', 'N/A')}\n"
                    f"Fragility: {record.get('fragility_score', 0):.4f}\n"
                    f"Risk: {record.get('risk_score', 0):.4f}\n"
                    f"Calls: {record.get('total_calls', 0)} | Exceptions: {record.get('exception_count', 0)}"
                )
            for et in (record.get("exception_types") or []):
                exception_types.add(et)
            if record.get("method_name"):
                methods.append(f"- {record.get('class_name', '')}.{record['method_name']}()")
            if record.get("related_wi_id"):
                related_wis.append(f"- [{record['related_wi_id']}] {record.get('related_wi_title', '')}")

        return f"""## Fragile Flow Analysis
{flow_info or 'Flow not found.'}

## Exception Types Observed
{chr(10).join(f'- {et}' for et in exception_types) or 'None'}

## Methods in Flow
{chr(10).join(methods) or 'None identified'}

## Historical Work Items
{chr(10).join(related_wis) or 'None'}

## Instructions
Generate remediation Work Item(s) to improve the resilience of this flow. Consider:
- Exception handling improvements
- Timeout/retry patterns
- Circuit breaker implementation
- Monitoring enhancements
Each WI should be independently deliverable."""

    def _create_action(self, input_data: dict, graph_context: list[dict], llm_response: str) -> Action:
        return Action(
            action_type=ActionType.CREATE_WORK_ITEM,
            source_agent=self.agent_name,
            payload={
                "content": llm_response,
                "mode": input_data.get("mode", "description"),
                "input_description": input_data.get("description", ""),
                "related_docs": len(graph_context),
            },
            metadata={"trigger": "user_request", "mode": input_data.get("mode", "description")},
        )
