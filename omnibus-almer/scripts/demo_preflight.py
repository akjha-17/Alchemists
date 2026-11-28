"""
Omnibus ALMer - demo preflight check.

Read-only health check of everything the demo depends on. Prints status only,
never secret values. Safe to run as often as you like; it creates no data.

Usage (from omnibus-almer/):
    backend/.venv/Scripts/python scripts/demo_preflight.py          # Windows
    backend/.venv/bin/python scripts/demo_preflight.py              # macOS/Linux

Options:
    --skip-llm   don't make the (tiny) LLM test call
    --skip-ado   don't call Azure DevOps
"""
from __future__ import annotations

import argparse
import base64
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BACKEND = ROOT / "backend"

try:
    import httpx
    from dotenv import dotenv_values
except ImportError:  # pragma: no cover
    print("Run this with the backend virtualenv: backend/.venv/Scripts/python scripts/demo_preflight.py")
    sys.exit(2)

OK, WARN, FAIL, SKIP = "OK  ", "WARN", "FAIL", "SKIP"
results: list[tuple[str, str, str]] = []


def report(status: str, check: str, detail: str = "") -> None:
    results.append((status, check, detail))
    print(f"[{status}] {check}{(' - ' + detail) if detail else ''}")


def load_settings() -> dict[str, str]:
    """Same precedence as the backend: real environment overrides backend/.env."""
    values = {k: v for k, v in dotenv_values(BACKEND / ".env").items() if v is not None}
    values.update({k: v for k, v in os.environ.items() if k.isupper()})
    # Corporate TLS inspection: the backend trusts the CA bundle named in SSL_CERT_FILE
    # (relative to backend/). Mirror that here so HTTPS checks verify certificates.
    if values.get("SSL_CERT_FILE"):
        bundle = Path(values["SSL_CERT_FILE"])
        bundle = bundle if bundle.is_absolute() else BACKEND / bundle
        if bundle.exists():
            os.environ["SSL_CERT_FILE"] = str(bundle)
        else:
            print(f"[WARN] SSL_CERT_FILE points to a missing file: {bundle}")
    # The ADO PAT currently lives in docker-compose.yml (demo only). Fall back to it
    # so the check matches what the containerised backend would use.
    if not values.get("ADO_PAT"):
        compose = ROOT / "docker-compose.yml"
        if compose.exists():
            for key in ("ADO_PAT", "ADO_ORG_URL", "ADO_PROJECT"):
                m = re.search(rf"^\s*-\s*{key}=(\S+)\s*$", compose.read_text(encoding="utf-8"), re.M)
                if m and not m.group(1).startswith("${") and not values.get(key):
                    values[key] = m.group(1)
                    values[f"{key}__source"] = "docker-compose.yml"
    return values


def check_neo4j(s: dict[str, str]) -> None:
    try:
        from neo4j import GraphDatabase
    except ImportError:
        report(FAIL, "Neo4j driver", "neo4j package missing in venv")
        return
    uri = s.get("NEO4J_URI", "bolt://localhost:7687")
    try:
        with GraphDatabase.driver(uri, auth=(s.get("NEO4J_USER", "neo4j"), s.get("NEO4J_PASSWORD", ""))) as drv:
            drv.verify_connectivity()
            with drv.session() as session:
                rows = session.run(
                    "MATCH (n) RETURN labels(n)[0] AS label, count(*) AS c ORDER BY c DESC"
                ).data()
                total = sum(r["c"] for r in rows)
                report(OK if total else WARN, "Neo4j reachable", f"{uri}, {total} nodes, {len(rows)} labels")
                if rows:
                    print("       " + ", ".join(f"{r['label']}={r['c']}" for r in rows[:14]))
                missing = {"WorkItem", "DocumentSection", "Method", "PullRequest", "Flow", "Incident"} - {r["label"] for r in rows}
                if missing:
                    report(WARN, "Seed data", f"missing labels {sorted(missing)} - re-run the seed (README 'Seed the Knowledge Graph')")
                emb = session.run(
                    "MATCH (s:DocumentSection) RETURN count(s) AS n, "
                    "sum(CASE WHEN size(coalesce(s.embedding_vector, [])) > 0 THEN 1 ELSE 0 END) AS e"
                ).single()
                scored = session.run(
                    "MATCH ()-[r:REFERENCES]->() WHERE r.similarity_score IS NOT NULL RETURN count(r) AS c"
                ).single()["c"]
                report(OK if scored else WARN, "Precomputed similarity links", f"{scored} scored REFERENCES edges (used by agents at runtime)")
                if emb and emb["n"] and emb["e"] < emb["n"]:
                    print(f"       note: {emb['e']}/{emb['n']} DocumentSection embeddings stored; only needed to recompute similarity links")
                stats = session.run(
                    "MATCH (ae:AgentExecution) RETURN ae.agent_name AS agent, count(*) AS runs, "
                    "round(avg(coalesce(ae.tokens_input,0))) AS avg_in, round(avg(coalesce(ae.tokens_output,0))) AS avg_out "
                    "ORDER BY runs DESC"
                ).data()
                report(OK, "Audit history (AgentExecution)", f"{sum(r['runs'] for r in stats)} records")
                for r in stats[:12]:
                    print(f"       {r['agent']}: runs={r['runs']} avg_tokens_in={r['avg_in']} avg_tokens_out={r['avg_out']}")
    except Exception as e:  # noqa: BLE001
        report(FAIL, "Neo4j reachable", f"{uri}: {type(e).__name__}: {str(e)[:160]}")


def check_opa(s: dict[str, str]) -> None:
    url = s.get("OPA_URL", "http://localhost:8181")
    try:
        r = httpx.get(f"{url}/health", timeout=3)
        report(OK if r.status_code == 200 else FAIL, "OPA health", f"{url} -> {r.status_code}")
        pols = httpx.get(f"{url}/v1/policies", timeout=3).json().get("result", [])
        pkgs = sorted({p.get("id", "") for p in pols})
        expected = {"actions", "security", "testing", "deployment", "release"}
        found = {Path(p).stem for p in pkgs}
        report(OK if expected <= found else WARN, "OPA policies loaded", ", ".join(sorted(found)) or "none")
        d = httpx.post(
            f"{url}/v1/data/omnibus/actions",
            json={"input": {"source_agent": "PromptEngineer", "action_type": "STORE_PROMPT"}},
            timeout=3,
        ).json().get("result", {})
        report(OK if d.get("allow") is True else WARN, "OPA sample decision", f"PromptEngineer/STORE_PROMPT -> allow={d.get('allow')}")
    except Exception as e:  # noqa: BLE001
        report(FAIL, "OPA reachable", f"{url}: {type(e).__name__}")


def check_llm(s: dict[str, str]) -> None:
    try:
        import openai
    except ImportError:
        report(FAIL, "OpenAI SDK", "openai package missing in venv")
        return
    prompt = [{"role": "user", "content": "Reply with the single word OK."}]
    az_key, az_ep, az_dep = s.get("AZURE_OPENAI_API_KEY"), s.get("AZURE_OPENAI_ENDPOINT"), s.get("AZURE_OPENAI_DEPLOYMENT")
    azure_configured = bool(az_key and az_ep and az_dep)
    azure_ok = openai_ok = False
    if azure_configured:
        host = httpx.URL(az_ep).host
        try:
            import socket
            socket.getaddrinfo(host, 443)
        except OSError:
            report(FAIL, "Azure OpenAI", f"endpoint host '{host}' does not resolve (resource deleted, or private DNS/VPN needed)")
        else:
            try:
                client = openai.AzureOpenAI(
                    api_key=az_key, azure_endpoint=az_ep, max_retries=0,
                    api_version=s.get("AZURE_OPENAI_API_VERSION", "2024-12-01-preview"),
                )
                # Same call shape as backend/core/llm_service.py (temperature=0.3).
                resp = client.chat.completions.create(model=az_dep, messages=prompt, temperature=0.3)
                azure_ok = True
                report(OK, "Azure OpenAI", f"deployment '{az_dep}' answered ({resp.usage.total_tokens} tokens)")
            except Exception as e:  # noqa: BLE001
                report(FAIL, "Azure OpenAI", f"deployment '{az_dep}': {type(e).__name__}: {str(e)[:180]}")
    else:
        report(SKIP, "Azure OpenAI", "not configured (AZURE_OPENAI_* missing)")
    if s.get("OPENAI_API_KEY"):
        # A real (tiny) completion: GET /v1/models returns 200 even when the account has no credits.
        try:
            client = openai.OpenAI(api_key=s["OPENAI_API_KEY"], max_retries=0)
            model = s.get("OPENAI_MODEL", "gpt-4o-mini")
            resp = client.chat.completions.create(model=model, messages=prompt, temperature=0.3)
            openai_ok = True
            report(OK, "OpenAI (fallback)", f"model '{model}' answered ({resp.usage.total_tokens} tokens)")
        except Exception as e:  # noqa: BLE001
            msg = str(e)
            hint = "no credits left on the OpenAI account" if "insufficient_quota" in msg or "credit" in msg else msg[:160]
            report(FAIL, "OpenAI (fallback)", f"{type(e).__name__}: {hint}")
    else:
        report(SKIP, "OpenAI (fallback)", "not configured")
    if azure_configured and not azure_ok and s.get("OPENAI_API_KEY"):
        report(WARN, "LLM fallback", "backend/core/llm_service.py only creates the OpenAI client when Azure is NOT configured, "
               "so with a broken Azure config the backend goes straight to MOCK. Comment out AZURE_OPENAI_* in backend/.env.")
    if not (azure_ok or openai_ok):
        report(FAIL, "LLM usable", "no working provider - LLM agents will return MOCK text (the prompt itself)")


def check_ado(s: dict[str, str]) -> None:
    pat, org, project = s.get("ADO_PAT"), s.get("ADO_ORG_URL", ""), s.get("ADO_PROJECT", "")
    if not pat:
        report(WARN, "Azure DevOps", "no ADO_PAT - external actions will be SIMULATED")
        return
    src = s.get("ADO_PAT__source", "env/.env")
    auth = {"Authorization": "Basic " + base64.b64encode(f":{pat}".encode()).decode()}
    try:
        r = httpx.get(f"{org}/_apis/projects?api-version=7.0", headers=auth, timeout=10, follow_redirects=False)
        if r.status_code == 200:
            names = [p["name"] for p in r.json().get("value", [])]
            has = project in names
            report(OK if has else WARN, "Azure DevOps PAT", f"valid for {org} (from {src}); project '{project}' {'found' if has else 'NOT found'}")
        elif r.status_code in (203, 302, 401):
            report(FAIL, "Azure DevOps PAT", f"{org} -> {r.status_code}: PAT expired, revoked or wrong org (from {src})")
        else:
            report(FAIL, "Azure DevOps PAT", f"{org} -> {r.status_code}")
    except Exception as e:  # noqa: BLE001
        report(FAIL, "Azure DevOps", f"{type(e).__name__}")


def check_http(name: str, url: str) -> None:
    try:
        r = httpx.get(url, timeout=3)
        report(OK if r.status_code < 400 else FAIL, name, f"{url} -> {r.status_code}")
        return r
    except Exception:  # noqa: BLE001
        report(WARN, name, f"{url} not running")
        return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-llm", action="store_true")
    ap.add_argument("--skip-ado", action="store_true")
    args = ap.parse_args()
    s = load_settings()

    print("== Infrastructure")
    check_neo4j(s)
    check_opa(s)
    print("== External services")
    if args.skip_llm:
        report(SKIP, "LLM", "--skip-llm")
    else:
        check_llm(s)
    if args.skip_ado:
        report(SKIP, "Azure DevOps", "--skip-ado")
    else:
        check_ado(s)
    print("== Application")
    r = check_http("Backend /health", "http://localhost:8000/health")
    if r is not None and r.status_code == 200:
        h = r.json()
        mode_ok = h.get("graph_mode") == "live" and h.get("llm_provider") != "mock"
        report(OK if mode_ok else WARN, "Backend modes", f"graph_mode={h.get('graph_mode')}, llm_provider={h.get('llm_provider')}")
    check_http("Frontend", "http://localhost:5173")

    fails = sum(1 for st, _, _ in results if st == FAIL)
    warns = sum(1 for st, _, _ in results if st == WARN)
    print(f"\nSummary: {fails} failed, {warns} warnings, {len(results)} checks")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
