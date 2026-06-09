import httpx
from pathlib import Path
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
                result = response.json().get("result", {})
                # If no result (policies not loaded), default to ALLOW
                if not result:
                    return {"allow": True, "reason": "No policy result — defaulting to allow"}
                return result
            return {"allow": True, "reason": f"OPA query failed: {response.status_code}"}

    async def health(self) -> bool:
        """Check if OPA is healthy."""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(f"{self.base_url}/health", timeout=2.0)
                return response.status_code == 200
        except Exception:
            return False

    async def load_policies(self):
        """Load .rego policy files from opa/policies/ into OPA."""
        policy_dir = Path(__file__).parent.parent.parent / "opa" / "policies"
        if not policy_dir.exists():
            return
        async with httpx.AsyncClient() as client:
            for f in policy_dir.glob("*.rego"):
                body = f.read_text(encoding="utf-8")
                await client.put(
                    f"{self.base_url}/v1/policies/{f.stem}",
                    content=body,
                    headers={"Content-Type": "text/plain"},
                    timeout=5.0,
                )


opa_client = OPAClient()
