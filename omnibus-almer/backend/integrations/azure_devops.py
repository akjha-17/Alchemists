import httpx
from config import settings


class AzureDevOpsClient:
    """Azure DevOps REST API integration for write operations."""

    def __init__(self):
        self.org_url = settings.ADO_ORG_URL
        self.project = settings.ADO_PROJECT
        self.pat = settings.ADO_PAT
        self.base_url = f"{self.org_url}/{self.project}/_apis"

    @property
    def _headers(self):
        import base64
        encoded = base64.b64encode(f":{self.pat}".encode()).decode()
        return {
            "Authorization": f"Basic {encoded}",
            "Content-Type": "application/json-patch+json",
        }

    async def create_work_item(self, wi_type: str, title: str, description: str = "") -> dict:
        """Create a work item in Azure DevOps."""
        if not self.pat or self.pat == "placeholder":
            return {"id": "MOCK-WI-999", "title": title, "type": wi_type, "status": "simulated"}

        url = f"{self.base_url}/wit/workitems/${wi_type}?api-version=7.0"
        body = [
            {"op": "add", "path": "/fields/System.Title", "value": title},
            {"op": "add", "path": "/fields/System.Description", "value": description},
        ]

        async with httpx.AsyncClient() as client:
            response = await client.post(url, headers=self._headers, json=body)
            return response.json() if response.status_code == 200 else {"error": response.text}

    async def add_pr_comment(self, pr_id: str, comment: str) -> dict:
        """Add a comment to a pull request."""
        if not self.pat or self.pat == "placeholder":
            return {"id": "MOCK-COMMENT", "pr_id": pr_id, "status": "simulated"}

        url = f"{self.base_url}/git/repositories/{self.project}/pullRequests/{pr_id}/threads?api-version=7.0"
        body = {
            "comments": [{"content": comment, "commentType": 1}],
            "status": 1,
        }

        async with httpx.AsyncClient() as client:
            response = await client.post(
                url,
                headers={"Authorization": self._headers["Authorization"], "Content-Type": "application/json"},
                json=body,
            )
            return response.json() if response.status_code == 200 else {"error": response.text}


ado_client = AzureDevOpsClient()
