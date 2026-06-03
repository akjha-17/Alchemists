from fastapi import APIRouter
from core.graph_service import graph_service
from data.cypher_queries import TRACEABILITY_QUERY

router = APIRouter(prefix="/api/graph", tags=["graph"])


@router.get("/stats")
async def get_graph_stats():
    """Get knowledge graph statistics — node and relationship counts."""
    return graph_service.get_graph_stats()


@router.get("/work-items")
async def get_work_items():
    """Get all work items from the graph."""
    query = """
    MATCH (wi:WorkItem)
    OPTIONAL MATCH (wi)-[:BELONGS_TO]->(iter:Iteration)
    RETURN wi.id AS id, wi.title AS title, wi.workItemType AS type,
           wi.state AS state, wi.description AS description,
           wi.acceptanceCriteria AS acceptanceCriteria,
           iter.name AS iteration
    ORDER BY wi.id
    """
    return graph_service.execute_query(query)


@router.get("/work-items/{wi_id}")
async def get_work_item_detail(wi_id: str):
    """Get detailed work item with all graph connections."""
    return graph_service.execute_query(TRACEABILITY_QUERY, {"work_item_id": wi_id})


@router.get("/pull-requests")
async def get_pull_requests():
    """Get all pull requests."""
    query = """
    MATCH (pr:PullRequest)
    OPTIONAL MATCH (wi:WorkItem)-[:LINKED_TO]->(pr)
    RETURN pr.id AS id, pr.title AS title, pr.status AS status,
           wi.id AS work_item_id, wi.title AS work_item_title
    """
    return graph_service.execute_query(query)


@router.get("/flows")
async def get_flows():
    """Get all flows with metrics for dashboard visualization."""
    query = """
    MATCH (f:Flow)
    OPTIONAL MATCH (f)-[:HAS_METRIC]->(fm:FlowMetric)
    OPTIONAL MATCH (inc:Incident)-[:TRACED_TO]->(f)
    RETURN f.flow_id AS flow_id, f.path_sequence AS path_sequence,
           f.total_calls AS total_calls, f.exception_count AS exception_count,
           f.fragility_score AS fragility_score,
           collect(DISTINCT {time_window: fm.time_window, calls: fm.calls_in_window, exceptions: fm.exceptions_in_window}) AS metrics,
           collect(DISTINCT inc.title) AS incidents
    ORDER BY f.fragility_score DESC
    """
    return graph_service.execute_query(query)


@router.get("/security-findings")
async def get_security_findings():
    """Get all security findings."""
    query = """
    MATCH (sf:SecurityFinding)<-[:HAS_FINDING]-(m:Method)<-[:CONTAINS]-(cls:Class)<-[:CONTAINS]-(f:File)
    RETURN sf.rule_id AS rule, sf.severity AS severity, sf.line_number AS line,
           sf.status AS status, sf.source AS source,
           m.name AS method, cls.name AS class_name, f.path AS file
    ORDER BY
        CASE sf.severity WHEN 'Critical' THEN 0 WHEN 'High' THEN 1 WHEN 'Medium' THEN 2 ELSE 3 END
    """
    return graph_service.execute_query(query)


@router.get("/iterations")
async def get_iterations():
    """Get iterations with work item counts."""
    query = """
    MATCH (iter:Iteration)
    OPTIONAL MATCH (wi:WorkItem)-[:BELONGS_TO]->(iter)
    RETURN iter.name AS name, iter.start_date AS start_date, iter.end_date AS end_date,
           count(wi) AS work_item_count
    ORDER BY iter.start_date DESC
    """
    return graph_service.execute_query(query)


# --- LIVE GOVERNANCE DEMO ENDPOINTS ---

@router.post("/inject-critical-finding")
async def inject_critical_finding(pr_id: str = "PR-450"):
    """
    Inject a Critical SecurityFinding into the graph attached to a method
    changed by the given PR. Used to demonstrate live OPA gating —
    after injection, SecurityReviewer will detect it and OPA will DENY
    the resulting action.
    """
    query = """
    MATCH (pr:PullRequest {id: $pr_id})-[:CONTAINS_COMMIT]->(c:Commit)-[:CHANGED_FILE]->(f:File)-[:CONTAINS]->(cls:Class)-[:CONTAINS]->(m:Method)
    WITH m LIMIT 1
    CREATE (sf:SecurityFinding {
        rule_id: 'INJECTED_DEMO_CRITICAL',
        severity: 'Critical',
        line_number: 999,
        status: 'Open',
        source: 'LiveDemo',
        injected: true
    })
    CREATE (m)-[:HAS_FINDING]->(sf)
    RETURN m.name AS method_name, sf.rule_id AS rule, sf.severity AS severity
    """
    result = graph_service.execute_write(query, {"pr_id": pr_id})
    return {"injected": True, "pr_id": pr_id, "result": result}


@router.delete("/injected-findings")
async def clear_injected_findings():
    """Remove all injected demo SecurityFindings."""
    query = """
    MATCH (sf:SecurityFinding {injected: true})
    DETACH DELETE sf
    RETURN count(sf) AS removed
    """
    result = graph_service.execute_write(query)
    return {"cleared": True, "result": result}
