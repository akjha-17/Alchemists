from fastapi import APIRouter
from core.policy_service import policy_service

router = APIRouter(prefix="/api/policies", tags=["policies"])


@router.get("/")
async def list_policies():
    """List available OPA policies."""
    return {
        "policies": [
            {
                "name": "omnibus/actions",
                "description": "General action governance - validates all agent actions before execution",
                "rules": ["allow", "reason"],
                "ownership": "publisher: omnibus-almer",
                "requirement": "Mandatory",
            },
            {
                "name": "omnibus/security",
                "description": "Security gate - blocks deployment if critical vulnerabilities exist",
                "rules": ["allow", "reason"],
                "ownership": "publisher: gsc-information-security-soc",
                "requirement": "Mandatory",
            },
            {
                "name": "omnibus/testing",
                "description": "Testing gate - requires minimum test coverage before release",
                "rules": ["allow", "reason"],
                "ownership": "publisher: program-app-team",
                "requirement": "Mandatory",
            },
            {
                "name": "omnibus/deployment",
                "description": "Deployment gate - requires QA approval and security clearance",
                "rules": ["allow", "reason"],
                "ownership": "publisher: program-app-team",
                "requirement": "Mandatory",
            },
        ]
    }


@router.post("/evaluate")
async def evaluate_policy(policy_name: str, input_data: dict):
    """Manually evaluate a policy with given input (for demo/testing)."""
    result = await policy_service.evaluate(policy_name, input_data)
    return result


@router.post("/test")
async def test_policy_scenarios():
    """Run predefined policy test scenarios for demo."""
    scenarios = [
        {
            "name": "Security Gate - Critical Finding",
            "policy": "omnibus/security",
            "input": {"critical_vulnerabilities": 2, "action_type": "CREATE_BUG", "source_agent": "SecurityReviewer"},
        },
        {
            "name": "Security Gate - Clean",
            "policy": "omnibus/security",
            "input": {"critical_vulnerabilities": 0, "action_type": "ADD_PR_COMMENT", "source_agent": "SecurityReviewer"},
        },
        {
            "name": "Testing Gate - Below Threshold",
            "policy": "omnibus/testing",
            "input": {"coverage": 65, "action_type": "STORE_TEST_PLAN", "source_agent": "TestCaseConstructor"},
        },
        {
            "name": "Deployment Gate - Not Approved",
            "policy": "omnibus/deployment",
            "input": {"qa_approved": False, "security_gate_passed": True, "action_type": "STORE_DEPLOYMENT_PLAN"},
        },
        {
            "name": "Deployment Gate - Approved",
            "policy": "omnibus/deployment",
            "input": {"qa_approved": True, "security_gate_passed": True, "action_type": "STORE_DEPLOYMENT_PLAN"},
        },
    ]

    results = []
    for scenario in scenarios:
        evaluation = await policy_service.evaluate(scenario["policy"], scenario["input"])
        results.append({
            "scenario": scenario["name"],
            "policy": scenario["policy"],
            "input": scenario["input"],
            "result": evaluation.result,
            "reason": evaluation.reason,
        })

    return {"scenarios": results}
