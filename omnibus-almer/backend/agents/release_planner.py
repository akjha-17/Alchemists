from agents.base_agent import BaseAgent
from models import Action, ActionType
from data.cypher_queries import RELEASE_PLANNER_QUERY
from data.prompt_templates import RELEASE_PLANNER_SYSTEM, RELEASE_PLANNER_USER


def _fmt_list(items: list[str], empty: str = "None") -> str:
    return "\n".join(items) if items else empty


class ReleasePlannerAgent(BaseAgent):
    agent_name = "ReleasePlanner"
    requires_llm = True

    def _get_cypher_query(self, input_data: dict) -> str:
        return RELEASE_PLANNER_QUERY

    def _get_query_params(self, input_data: dict) -> dict:
        return {"iteration_name": input_data.get("iteration", "Sprint 1 - Sample Management")}

    def _get_system_prompt(self) -> str:
        return RELEASE_PLANNER_SYSTEM

    def _build_prompt(self, input_data: dict, graph_context: list[dict]) -> str:
        iteration = input_data.get("iteration", "Sprint 1 - Sample Management")
        record = graph_context[0] if graph_context else {}

        work_items = [w for w in (record.get("work_items") or []) if w.get("id")]
        files = [f for f in (record.get("files") or []) if f.get("path")]
        triggered = [p for p in (record.get("triggered_pipelines") or []) if p.get("pipeline_id")]
        release_pipes = [p for p in (record.get("release_pipelines") or []) if p.get("pipeline_id")]
        artifacts = [a for a in (record.get("artifacts") or []) if a.get("id")]

        # Merge pipelines (triggered + release-deploys), dedupe by pipeline_id, keep ordering
        merged_pipelines: dict[str, dict] = {}
        for p in triggered + release_pipes:
            pid = p["pipeline_id"]
            if pid not in merged_pipelines:
                merged_pipelines[pid] = {**p, "sources": [p.get("source", "")]}
            else:
                src = p.get("source", "")
                if src and src not in merged_pipelines[pid]["sources"]:
                    merged_pipelines[pid]["sources"].append(src)
        pipelines = list(merged_pipelines.values())

        # Group files by pull request for readability
        prs: dict[str, dict] = {}
        for f in files:
            pid = f.get("pr_id") or "UNKNOWN-PR"
            if pid not in prs:
                prs[pid] = {"pr_id": pid, "pr_title": f.get("pr_title", ""), "files": []}
            prs[pid]["files"].append(f["path"])

        # ---- Render sections ----
        wi_lines = [
            f"- [{w.get('id', '')}] ({w.get('type', '')}) {w.get('title', '')} \u2014 {w.get('state', '')}"
            + (f" \u00b7 priority: {w['priority']}" if w.get("priority") else "")
            for w in work_items
        ]

        file_lines: list[str] = []
        for pr in prs.values():
            file_lines.append(f"- {pr['pr_id']}: {pr['pr_title']}")
            for path in sorted(set(pr["files"])):
                file_lines.append(f"  - {path}")

        pipeline_lines = [
            f"- {p.get('name', '')} ({p.get('pipeline_id', '')}) \u2014 yaml: {p.get('yaml_path', 'N/A')}"
            for p in pipelines
        ]

        artifact_lines = [
            f"- {a.get('name', '')} v{a.get('version', '')} ({a.get('type', '')})"
            + (f" \u2014 built by {a['produced_by']}" if a.get("produced_by") else "")
            for a in artifacts
        ]

        # Flow of pipeline executions: pipeline -> produced artifacts; release inclusion
        release_name = record.get("release_name") or "Unreleased (no Release node yet for this iteration)"
        release_number = record.get("release_number") or ""
        prev_rel = record.get("previous_release") or "N/A"
        next_rel = record.get("next_release") or "N/A"

        # Build artifact-per-pipeline map
        producer_to_artifacts: dict[str, list[str]] = {}
        for a in artifacts:
            prod = a.get("produced_by") or "(unknown pipeline)"
            producer_to_artifacts.setdefault(prod, []).append(f"{a.get('name', '')} v{a.get('version', '')}")

        flow_lines: list[str] = []
        flow_lines.append(f"1. Source ready: {len(files)} file(s) across {len(prs)} pull request(s) merged for iteration `{iteration}`")
        if pipelines:
            for idx, p in enumerate(pipelines, start=2):
                pname = p.get("name", "")
                arts = producer_to_artifacts.get(pname, [])
                arts_str = (", ".join(arts)) if arts else "no artifact recorded"
                flow_lines.append(f"{idx}. Pipeline runs: `{pname}` ({p.get('pipeline_id', '')}) \u2192 {arts_str}")
        else:
            flow_lines.append("2. No build pipelines could be derived from changed files (and no release-attached pipelines).")
        flow_lines.append(f"{len(flow_lines) + 1}. Artifacts bundled into release: {len(artifacts)}")
        flow_lines.append(f"{len(flow_lines) + 1}. Release `{release_name}` is deployed to target environments (Production US / Production EU per environment policy)")

        changed_components_block = _fmt_list(file_lines, "No file changes tracked for this iteration.")
        pipelines_block = _fmt_list(pipeline_lines, "No pipelines identified.")
        work_items_block = _fmt_list(wi_lines, "No work items in this iteration.")
        artifacts_block = _fmt_list(artifact_lines, "No artifacts attached to the release for this iteration.")
        flow_block = _fmt_list(flow_lines)
        release_context_block = (
            f"- Release: {release_name}"
            + (f" ({release_number})" if release_number else "")
            + f"\n- Previous release: {prev_rel}"
            + f"\n- Next release: {next_rel}"
        )

        return RELEASE_PLANNER_USER.format(
            iteration=iteration,
            work_items=work_items_block,
            changed_components=changed_components_block,
            pipelines=pipelines_block,
            artifacts=artifacts_block,
            release_context=release_context_block,
            flow=flow_block,
        )

    def _create_action(self, input_data: dict, graph_context: list[dict], llm_response: str) -> Action:
        record = graph_context[0] if graph_context else {}
        work_items = [w for w in (record.get("work_items") or []) if w.get("id")]
        files = [f for f in (record.get("files") or []) if f.get("path")]
        pipelines = {p["pipeline_id"]: p for p in (record.get("triggered_pipelines") or []) + (record.get("release_pipelines") or []) if p.get("pipeline_id")}
        artifacts = [a for a in (record.get("artifacts") or []) if a.get("id")]

        return Action(
            action_type=ActionType.STORE_DEPLOYMENT_PLAN,
            source_agent=self.agent_name,
            payload={
                "plan": llm_response,
                "iteration": input_data.get("iteration", "Sprint 1 - Sample Management"),
                "release_name": record.get("release_name"),
                "release_number": record.get("release_number"),
                "work_items_count": len(work_items),
                "files_changed": len(files),
                "pipelines_count": len(pipelines),
                "artifacts_count": len(artifacts),
            },
            metadata={"trigger": "user_request"},
        )
