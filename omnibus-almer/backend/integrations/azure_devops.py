import base64
from urllib.parse import quote
import httpx
from config import settings

# ADO Scrum process type names
_TYPE_MAP = {
    "user story": "Product Backlog Item",
    "pbi": "Product Backlog Item",
    "product backlog item": "Product Backlog Item",
    "feature": "Feature",
    "epic": "Epic",
    "bug": "Bug",
    "task": "Task",
}


class AzureDevOpsClient:
    """Azure DevOps REST API integration for write operations."""

    def __init__(self):
        self.org_url = settings.ADO_ORG_URL
        self.project = settings.ADO_PROJECT
        self.pat = settings.ADO_PAT

    @property
    def _base_url(self) -> str:
        return f"{self.org_url}/{quote(self.project)}/_apis"

    @property
    def _headers(self) -> dict:
        encoded = base64.b64encode(f":{self.pat}".encode()).decode()
        return {
            "Authorization": f"Basic {encoded}",
            "Content-Type": "application/json-patch+json",
        }

    def _resolve_type(self, wi_type: str) -> str:
        return _TYPE_MAP.get(wi_type.lower(), wi_type)

    async def create_work_item(
        self,
        wi_type: str,
        title: str,
        description: str = "",
        acceptance_criteria: str = "",
    ) -> dict:
        """Create a work item in Azure DevOps via JSON Patch."""
        if not self.pat or self.pat in ("placeholder", ""):
            return {"id": "MOCK-WI-999", "title": title, "type": wi_type, "status": "simulated"}

        resolved_type = self._resolve_type(wi_type)
        url = f"{self._base_url}/wit/workitems/${quote(resolved_type)}?api-version=7.0"

        body = [
            {"op": "add", "path": "/fields/System.Title", "value": title},
            {"op": "add", "path": "/fields/System.Description", "value": description or ""},
        ]
        if acceptance_criteria:
            body.append({
                "op": "add",
                "path": "/fields/Microsoft.VSTS.Common.AcceptanceCriteria",
                "value": acceptance_criteria,
            })

        async with httpx.AsyncClient(timeout=15.0, verify=False) as client:
            response = await client.patch(url, headers=self._headers, json=body)

        if response.status_code in (200, 201):
            data = response.json()
            ado_url = data.get("_links", {}).get("html", {}).get("href", "")
            return {"id": data.get("id"), "url": ado_url, "title": title, "type": resolved_type}
        return {"error": response.text, "status_code": response.status_code}

    async def add_pr_comment(self, pr_id: str, comment: str) -> dict:
        """Add a comment to a pull request."""
        if not self.pat or self.pat in ("placeholder", ""):
            return {"id": "MOCK-COMMENT", "pr_id": pr_id, "status": "simulated"}

        url = f"{self._base_url}/git/pullRequests/{pr_id}/threads?api-version=7.0"
        body = {
            "comments": [{"content": comment, "commentType": 1}],
            "status": 1,
        }

        async with httpx.AsyncClient(timeout=15.0, verify=False) as client:
            response = await client.post(
                url,
                headers={"Authorization": self._headers["Authorization"], "Content-Type": "application/json"},
                json=body,
            )
        return response.json() if response.status_code in (200, 201) else {"error": response.text}


ado_client = AzureDevOpsClient()
