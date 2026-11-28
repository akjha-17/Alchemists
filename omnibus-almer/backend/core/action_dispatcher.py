from models import Action, ActionType, PolicyEvaluation, PolicyResult
from core.policy_service import policy_service
from core.graph_service import graph_service
import json


# Map action types to OPA policy packages
ACTION_POLICY_MAP = {
    ActionType.CREATE_WORK_ITEM: "omnibus/actions",
    ActionType.ADD_PR_COMMENT: "omnibus/actions",
    ActionType.CREATE_BUG: "omnibus/security",
    ActionType.STORE_PROMPT: "omnibus/actions",
    ActionType.STORE_TEST_PLAN: "omnibus/testing",
    ActionType.STORE_RELEASE_NOTES: "omnibus/actions",
    ActionType.STORE_SPRINT_REPORT: "omnibus/actions",
    ActionType.STORE_DEPLOYMENT_PLAN: "omnibus/deployment",
    ActionType.STORE_ANALYSIS: "omnibus/actions",
    ActionType.STORE_INVESTIGATION: "omnibus/actions",
}


class ActionDispatcher:
    async def dispatch(self, action: Action) -> tuple[PolicyEvaluation, str, dict]:
        """
        The single enforcement point. Every agent action flows through here.
        Returns (policy_evaluation, execution_result).
        """
        # 1. Determine which policy to evaluate
        policy_name = ACTION_POLICY_MAP.get(action.action_type, "omnibus/actions")

        # 2. Build policy input — surface payload + metadata fields at top level
        #    so Rego rules can read `input.critical_vulnerabilities`, `input.coverage`,
        #    `input.qa_approved`, etc. directly.
        policy_input = {
            "action_type": action.action_type,
            "source_agent": action.source_agent,
            "payload": action.payload,
            "metadata": action.metadata,
            **{k: v for k, v in (action.payload or {}).items() if not isinstance(v, (dict, list))},
            **{k: v for k, v in (action.metadata or {}).items() if not isinstance(v, (dict, list))},
        }

        # 3. Evaluate policy via OPA
        evaluation = await policy_service.evaluate(policy_name, policy_input)

        # 4. Execute if allowed
        if evaluation.result == PolicyResult.ALLOW:
            exec_result = await self._execute_action(action)
        else:
            exec_result = f"DENIED: {evaluation.reason}"

        return evaluation, exec_result, policy_input

    async def _execute_action(self, action: Action) -> str:
        """Route action to appropriate handler."""
        if action.action_type in (
            ActionType.STORE_PROMPT,
            ActionType.STORE_TEST_PLAN,
            ActionType.STORE_RELEASE_NOTES,
            ActionType.STORE_SPRINT_REPORT,
            ActionType.STORE_DEPLOYMENT_PLAN,
            ActionType.STORE_ANALYSIS,
            ActionType.STORE_INVESTIGATION,
        ):
            return self._store_internal(action)
        elif action.action_type in (
            ActionType.CREATE_WORK_ITEM,
            ActionType.ADD_PR_COMMENT,
            ActionType.CREATE_BUG,
        ):
            return self._execute_external(action)
        return "UNKNOWN_ACTION"

    def _store_internal(self, action: Action) -> str:
        """Store artifact in Neo4j."""
        query = """
        CREATE (a:AgentArtifact {
            id: $id,
            action_type: $action_type,
            source_agent: $source_agent,
            payload: $payload,
            correlation_id: $correlation_id,
            created_at: datetime()
        })
        RETURN a.id AS id
        """
        params = {
            "id": action.correlation_id,
            "action_type": action.action_type,
            "source_agent": action.source_agent,
            "payload": json.dumps(action.payload),
            "correlation_id": action.correlation_id,
        }
        graph_service.execute_write(query, params)
        return "STORED"

    def _execute_external(self, action: Action) -> str:
        """Execute external action (Azure DevOps). For POC, simulates success."""
        # In production, this calls azure_devops integration
        return f"EXECUTED_EXTERNAL:{action.action_type}"


action_dispatcher = ActionDispatcher()
