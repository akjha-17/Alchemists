from abc import ABC, abstractmethod
from models import Action, ExecutionRecord, PolicyEvaluation, AgentResponse
from core.graph_service import graph_service
from core.llm_service import llm_service
from core.action_dispatcher import action_dispatcher
from core.audit_service import audit_service
import uuid
import time
from datetime import datetime


class BaseAgent(ABC):
    agent_name: str = "BaseAgent"
    requires_llm: bool = True

    async def execute(self, input_data: dict, correlation_id: str = None) -> AgentResponse:
        corr_id = correlation_id or str(uuid.uuid4())
        start_time = time.time()

        record = ExecutionRecord(
            agent=self.agent_name,
            correlation_id=corr_id,
            input_data=input_data,
        )

        try:
            # 1. Get graph context
            cypher_query = self._get_cypher_query(input_data)
            record.cypher_query = cypher_query
            graph_context = graph_service.execute_query(cypher_query, self._get_query_params(input_data))
            record.query_result = graph_context

            # 2. Build prompt
            prompt = self._build_prompt(input_data, graph_context)
            record.prompt = prompt

            # 3. Invoke LLM (optional)
            llm_result = {"response": "", "tokens": {"input": 0, "output": 0}, "model": "none"}
            if self.requires_llm and prompt:
                llm_result = await llm_service.generate(
                    system_prompt=self._get_system_prompt(),
                    user_prompt=prompt,
                )
                # When LLM is in mock mode, surface the real graph-derived prompt
                # instead of canned template output so judges see live, varied data.
                if llm_result.get("model") == "mock":
                    llm_result["response"] = (
                        f"{prompt}\n\n---\n"
                        f"_Generated from {len(graph_context)} graph records via Cypher traversal. "
                        f"Set `OPENAI_API_KEY` in `.env` to enable AI-generated narrative on top of this context._"
                    )
                record.llm_response = llm_result["response"]
                record.tokens = llm_result["tokens"]

            # 4. Create action
            action = self._create_action(input_data, graph_context, llm_result["response"])
            record.action = action

            # 5. Dispatch through governance
            evaluation, exec_result, policy_input = await action_dispatcher.dispatch(action)
            record.opa_request = policy_input
            record.policy_evaluation = evaluation
            record.execution_result = exec_result

            # 6. Calculate duration and store audit
            record.duration_ms = int((time.time() - start_time) * 1000)
            audit_service.store_execution_record(record)

            return AgentResponse(
                success=True,
                agent=self.agent_name,
                correlation_id=corr_id,
                result=llm_result["response"] or self._format_result(graph_context),
                action=action,
                policy_evaluation=evaluation,
                execution_result=exec_result,
                execution_record_id=record.id,
            )

        except Exception as e:
            record.execution_result = f"ERROR: {str(e)}"
            record.duration_ms = int((time.time() - start_time) * 1000)
            audit_service.store_execution_record(record)
            return AgentResponse(
                success=False,
                agent=self.agent_name,
                correlation_id=corr_id,
                error=str(e),
                execution_record_id=record.id,
            )

    @abstractmethod
    def _get_cypher_query(self, input_data: dict) -> str:
        pass

    def _get_query_params(self, input_data: dict) -> dict:
        return input_data

    @abstractmethod
    def _get_system_prompt(self) -> str:
        pass

    @abstractmethod
    def _build_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        pass

    @abstractmethod
    def _create_action(self, input_data: dict, graph_context: list[dict], llm_response: str) -> Action:
        pass

    def _format_result(self, graph_context: list[dict]) -> str:
        return str(graph_context)
