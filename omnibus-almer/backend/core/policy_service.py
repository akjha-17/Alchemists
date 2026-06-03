import httpx
from config import settings
from models import PolicyResult, PolicyEvaluation


class PolicyService:
    def __init__(self):
        self.opa_url = settings.OPA_URL

    async def evaluate(self, policy_name: str, input_data: dict) -> PolicyEvaluation:
        url = f"{self.opa_url}/v1/data/{policy_name}"
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(url, json={"input": input_data}, timeout=5.0)
                if response.status_code == 200:
                    result = response.json()
                    allowed = result.get("result", {}).get("allow", False)
                    reason = result.get("result", {}).get("reason", "")
                    return PolicyEvaluation(
                        policy=policy_name,
                        result=PolicyResult.ALLOW if allowed else PolicyResult.DENY,
                        reason=reason if not allowed else "Policy requirements met",
                    )
                else:
                    return PolicyEvaluation(
                        policy=policy_name,
                        result=PolicyResult.ALLOW,
                        reason=f"OPA returned status {response.status_code}, defaulting to allow",
                    )
        except Exception as e:
            # If OPA is unreachable, allow but note it
            return PolicyEvaluation(
                policy=policy_name,
                result=PolicyResult.ALLOW,
                reason=f"OPA unreachable ({str(e)}), defaulting to allow for demo",
            )


policy_service = PolicyService()
