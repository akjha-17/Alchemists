import httpx
from config import settings


class OPAClient:
    """Direct OPA REST API client for policy evaluation."""

    def __init__(self):
        self.base_url = settings.OPA_URL

    async def query(self, policy_path: str, input_data: dict) -> dict:
        """Query OPA for a policy decision."""
        url = f"{self.base_url}/v1/data/{policy_path}"
        async with httpx.AsyncClient() as client:
            response = await client.post(url, json={"input": input_data}, timeout=5.0)
            if response.status_code == 200:
                return response.json().get("result", {})
            return {"allow": True, "reason": f"OPA query failed: {response.status_code}"}

    async def health(self) -> bool:
        """Check if OPA is healthy."""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(f"{self.base_url}/health", timeout=2.0)
                return response.status_code == 200
        except Exception:
            return False


opa_client = OPAClient()
