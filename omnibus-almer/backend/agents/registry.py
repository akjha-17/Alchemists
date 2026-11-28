from agents.wi_constructor import WIConstructorAgent
from agents.prompt_engineer import PromptEngineerAgent
from agents.functional_reviewer import FunctionalReviewerAgent
from agents.security_reviewer import SecurityReviewerAgent
from agents.test_case_constructor import TestCaseConstructorAgent
from agents.documentor import DocumentorAgent
from agents.release_planner import ReleasePlannerAgent
from agents.log_analyzer import LogAnalyzerAgent
from agents.support_agent import SupportAgent
from agents.base_agent import BaseAgent


AGENT_REGISTRY: dict[str, BaseAgent] = {
    "WIConstructor": WIConstructorAgent(),
    "PromptEngineer": PromptEngineerAgent(),
    "FunctionalReviewer": FunctionalReviewerAgent(),
    "SecurityReviewer": SecurityReviewerAgent(),
    "TestCaseConstructor": TestCaseConstructorAgent(),
    "Documentor": DocumentorAgent(),
    "ReleasePlanner": ReleasePlannerAgent(),
    "LogAnalyzer": LogAnalyzerAgent(),
    "SupportAgent": SupportAgent(),
}


def get_agent(name: str) -> BaseAgent | None:
    return AGENT_REGISTRY.get(name)


def list_agents() -> list[dict]:
    return [
        {
            "name": agent.agent_name,
            "requires_llm": agent.requires_llm,
            "description": _get_description(agent.agent_name),
        }
        for agent in AGENT_REGISTRY.values()
    ]


def _get_description(name: str) -> str:
    descriptions = {
        "WIConstructor": "Generates work items (Epics, Features, Stories, Tasks) from natural language descriptions using documentation context.",
        "PromptEngineer": "Assembles comprehensive coding prompts by traversing the knowledge graph — no LLM required. Pure graph intelligence.",
        "FunctionalReviewer": "Maps PR code changes to acceptance criteria coverage. Identifies uncovered ACs and missing test updates.",
        "SecurityReviewer": "Analyzes security findings from SonarQube/Trivy, maps to code methods, and generates fix recommendations.",
        "TestCaseConstructor": "Generates test plans from work item acceptance criteria, existing code methods, and historical test patterns.",
        "Documentor": "Produces sprint reports and release notes by consolidating all work items and documentation changes in an iteration.",
        "ReleasePlanner": "Creates deployment plans mapping changed components to pipelines and environments with rollback strategies.",
        "LogAnalyzer": "Analyzes production flow metrics to identify fragile paths, anomalies, and correlate with incidents.",
        "SupportAgent": "Investigates incidents by correlating historical context, operational metrics, and release information from the knowledge graph.",
    }
    return descriptions.get(name, "")
