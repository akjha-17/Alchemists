from agents.base_agent import BaseAgent
from models import Action, ActionType, AgentResponse, ExecutionRecord
from data.cypher_queries import WI_CONSTRUCTOR_QUERY
from data.prompt_templates import WI_CONSTRUCTOR_SYSTEM, WI_CONSTRUCTOR_USER
import uuid
import time
import json
import re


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

WI_CANDIDATE_SYSTEM = WI_CONSTRUCTOR_SYSTEM  # retained for back-compat; same content now

WI_DRAFT_SYSTEM = WI_CONSTRUCTOR_SYSTEM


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
        return WI_CONSTRUCTOR_SYSTEM

    def _build_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        mode = input_data.get("mode", "description")

        if mode == "security_issue":
            return self._build_security_prompt(input_data, graph_context)
        elif mode == "flow_remediation":
            return self._build_flow_prompt(input_data, graph_context)
        elif mode == "transcript":
            return self._build_transcript_prompt(input_data, graph_context)
        else:
            # Original description mode — dedupe by heading to avoid repeats from doc-search overlap.
            seen: set[str] = set()
            lines: list[str] = []
            for r in graph_context:
                heading = r.get("heading", "N/A")
                if heading in seen:
                    continue
                seen.add(heading)
                lines.append(f"- {heading}: {(r.get('content', '') or '')[:200]}")
            doc_sections = "\n".join(lines)
            return WI_CONSTRUCTOR_USER.format(
                description=input_data.get("description", ""),
                context=doc_sections or "No related documentation found.",
            )

    def _build_transcript_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        transcript = input_data.get("transcript", input_data.get("description", ""))
        seen: set[str] = set()
        lines: list[str] = []
        for r in graph_context:
            heading = r.get("heading", "N/A")
            if heading in seen:
                continue
            seen.add(heading)
            lines.append(f"- {heading}: {(r.get('content', '') or '')[:200]}")
        doc_context = "\n".join(lines)
        return f"""## Meeting Transcript
{transcript}

## Related Documentation Context
{doc_context or 'No related documentation found.'}

## Instructions
Analyse this transcript and produce a JSON array of implementation-ready Work Items.
Return ONLY a valid JSON array — no markdown fences, no other text.
Each item MUST include these exact keys:
  work_item_type (Epic | Feature | User Story | Task | Bug),
  title, description, acceptance_criteria, priority, keywords (array of strings), evidence.
Example structure:
[{{"work_item_type": "Epic", "title": "...", "description": "...", "acceptance_criteria": "...", "priority": "High", "keywords": [], "evidence": "..."}}]"""

    def _build_security_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        seen_findings: set[str] = set()
        seen_wis: set[str] = set()
        seen_docs: set[str] = set()
        findings_info: list[str] = []
        related_wis: list[str] = []
        doc_context: list[str] = []

        for record in graph_context:
            if record.get("finding_rule"):
                key = f"{record['finding_rule']}|{record.get('class_name', '')}.{record.get('method_name', '')}|{record.get('file_path', '')}"
                if key not in seen_findings:
                    seen_findings.add(key)
                    findings_info.append(
                        f"- {record['finding_rule']} ({record.get('finding_severity', '')}) "
                        f"in {record.get('class_name', '')}.{record.get('method_name', '')}() "
                        f"[{record.get('file_path', '')}]"
                    )
            if record.get("related_wi_id") and record["related_wi_id"] not in seen_wis:
                seen_wis.add(record["related_wi_id"])
                related_wis.append(f"- [{record['related_wi_id']}] {record.get('related_wi_title', '')}")
            if record.get("doc_heading") and record["doc_heading"] not in seen_docs:
                seen_docs.add(record["doc_heading"])
                doc_context.append(f"- {record['doc_heading']}: {(record.get('doc_content', '') or '')[:200]}")

        return f"""## Security Finding
{chr(10).join(findings_info) or 'Finding not found in graph.'}

## Related Historical Work Items
{chr(10).join(related_wis) or 'None found.'}

## Related Documentation
{chr(10).join(doc_context) or 'None found.'}

## Instructions
Produce ONE remediation Work Item using the standard fields:
work_item_type (Bug or Task), title, description, acceptance_criteria,
priority (based on severity), keywords, evidence (the finding line above),
and related_documents."""

    def _build_flow_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        flow_info = ""
        exception_types: set[str] = set()
        seen_methods: set[str] = set()
        seen_wis: set[str] = set()
        methods: list[str] = []
        related_wis: list[str] = []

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
                key = f"{record.get('class_name', '')}.{record['method_name']}"
                if key not in seen_methods:
                    seen_methods.add(key)
                    methods.append(f"- {record.get('class_name', '')}.{record['method_name']}()")
            if record.get("related_wi_id") and record["related_wi_id"] not in seen_wis:
                seen_wis.add(record["related_wi_id"])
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
Generate one or more remediation Work Item(s) using the standard fields:
work_item_type, title, description, acceptance_criteria, priority, keywords,
evidence (the flow + exception data above), and related_documents.
Cover exception handling, timeout/retry, circuit breakers, and monitoring as separate WIs where appropriate."""

    # ------------------------------------------------------------------
    # Multi-item parser — handles JSON array and the numbered text format
    # ------------------------------------------------------------------
    _ADO_TYPE_MAP = {
        "user story": "Product Backlog Item",
        "pbi": "Product Backlog Item",
        "product backlog item": "Product Backlog Item",
        "feature": "Feature",
        "epic": "Epic",
        "bug": "Bug",
        "task": "Task",
    }

    def _parse_work_items(self, llm_response: str) -> list[dict]:
        """Parse LLM output into a list of work item dicts (JSON or numbered text)."""
        # 1. Try JSON array
        try:
            json_match = re.search(r'\[\s*\{[\s\S]+?\}\s*\]', llm_response)
            raw = json_match.group(0) if json_match else llm_response.strip()
            items = json.loads(raw)
            if isinstance(items, dict):
                items = [items]
            resolved = []
            for it in items:
                raw_type = it.get("work_item_type", "Product Backlog Item")
                it["work_item_type"] = self._ADO_TYPE_MAP.get(raw_type.lower(), raw_type)
                resolved.append(it)
            return resolved
        except Exception:
            pass

        # 2. Fall back: parse the numbered `field: value` text format
        items = []
        blocks = re.split(r'(?m)^\d+\.\s+work_item_type:', llm_response)
        for block in blocks[1:]:
            def _field(name: str) -> str:
                m = re.search(
                    rf'(?mi)^{re.escape(name)}:\s*\n?(.*?)(?=\n[a-zA-Z_]+:|\Z)',
                    block, re.DOTALL
                )
                return m.group(1).strip() if m else ""

            raw_type = block.split('\n')[0].strip()
            items.append({
                "work_item_type": self._ADO_TYPE_MAP.get(raw_type.lower(), "Product Backlog Item"),
                "title": _field("title"),
                "description": _field("description"),
                "acceptance_criteria": _field("acceptance_criteria"),
                "priority": _field("priority"),
            })

        return items or [{"work_item_type": "Product Backlog Item",
                         "title": "Work Item from Transcript",
                         "description": llm_response[:500]}]

    # ------------------------------------------------------------------
    # Override execute for transcript mode — creates ALL items in ADO
    # ------------------------------------------------------------------
    async def execute(self, input_data: dict, correlation_id: str = None) -> AgentResponse:
        if input_data.get("mode") != "transcript":
            return await super().execute(input_data, correlation_id)

        from core.graph_service import graph_service
        from core.llm_service import llm_service
        from core.audit_service import audit_service
        from integrations.azure_devops import AzureDevOpsClient

        corr_id = correlation_id or str(uuid.uuid4())
        start = time.time()
        record = ExecutionRecord(
            agent=self.agent_name,
            correlation_id=corr_id,
            input_data=input_data,
        )

        try:
            # Graph context
            graph_context = graph_service.execute_query(
                self._get_cypher_query(input_data),
                self._get_query_params(input_data),
            )

            # LLM
            prompt = self._build_prompt(input_data, graph_context)
            record.prompt = prompt
            llm_result = await llm_service.generate(
                system_prompt=self._get_system_prompt(),
                user_prompt=prompt,
            )
            llm_response = llm_result["response"]
            record.llm_response = llm_response
            record.tokens = llm_result["tokens"]

            # Parse ALL work items
            items = self._parse_work_items(llm_response)

            # Create each one in ADO
            ado = AzureDevOpsClient()
            created_ids: list[str] = []
            errors: list[str] = []
            for item in items:
                result = await ado.create_work_item(
                    wi_type=item.get("work_item_type", "Product Backlog Item"),
                    title=item.get("title", "Work Item")[:255],
                    description=item.get("description", ""),
                    acceptance_criteria=item.get("acceptance_criteria", ""),
                )
                if result.get("id") and str(result["id"]) != "MOCK-WI-999":
                    created_ids.append(f"#{result['id']} ({item.get('work_item_type')}: {item.get('title','')[:60]})")
                elif result.get("error"):
                    errors.append(str(result["error"])[:120])

            exec_result = (
                f"ADO_CREATED {len(created_ids)}/{len(items)} items: " + ", ".join(created_ids)
                if created_ids else f"ADO_ERROR: {'; '.join(errors)}"
            )
            record.execution_result = exec_result
            record.duration_ms = int((time.time() - start) * 1000)
            audit_service.store_execution_record(record)

            return AgentResponse(
                success=True,
                agent=self.agent_name,
                correlation_id=corr_id,
                result=llm_response,
                execution_result=exec_result,
                execution_record_id=record.id,
            )

        except Exception as e:
            record.execution_result = f"ERROR: {e}"
            record.duration_ms = int((time.time() - start) * 1000)
            audit_service.store_execution_record(record)
            return AgentResponse(
                success=False,
                agent=self.agent_name,
                correlation_id=corr_id,
                error=str(e),
                execution_record_id=record.id,
            )

    def _create_action(self, input_data: dict, graph_context: list[dict], llm_response: str) -> Action:
        import json, re

        # Defaults
        title = (input_data.get("description") or "New Work Item from Agent")[:120]
        description = ""
        acceptance_criteria = ""
        work_item_type = "Product Backlog Item"

        # Try to parse structured JSON produced by the LLM
        try:
            json_match = re.search(r'```json\s*([\s\S]+?)\s*```', llm_response)
            raw = json_match.group(1) if json_match else llm_response
            parsed = json.loads(raw)
            if isinstance(parsed, list):
                parsed = parsed[0]  # take first item when LLM returns a list
            _type_map = {
                "user story": "Product Backlog Item",
                "pbi": "Product Backlog Item",
                "product backlog item": "Product Backlog Item",
                "feature": "Feature",
                "epic": "Epic",
                "bug": "Bug",
                "task": "Task",
            }
            raw_type = parsed.get("work_item_type", "User Story")
            work_item_type = _type_map.get(raw_type.lower(), "Product Backlog Item")
            title = parsed.get("title", title)[:255]
            description = parsed.get("description", "")
            acceptance_criteria = parsed.get("acceptance_criteria", "")
        except Exception:
            pass  # fall back to defaults above

        return Action(
            action_type=ActionType.CREATE_WORK_ITEM,
            source_agent=self.agent_name,
            payload={
                "work_item_type": work_item_type,
                "title": title,
                "description": description,
                "acceptance_criteria": acceptance_criteria,
                "content": llm_response,
                "mode": input_data.get("mode", "description"),
            },
            metadata={"trigger": "user_request", "mode": input_data.get("mode", "description")},
        )
