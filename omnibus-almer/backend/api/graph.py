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
    OPTIONAL MATCH (iter:Iteration)-[:CONTAINS]->(wi)
    RETURN wi.work_item_id AS id, wi.title AS title, wi.work_item_type AS type,
           wi.state AS state, wi.description AS description,
           wi.acceptance_criteria AS acceptanceCriteria,
           iter.name AS iteration
    ORDER BY wi.work_item_id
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
    OPTIONAL MATCH (wi:WorkItem)-[:ASSOCIATED_WITH]->(pr)
    RETURN pr.pr_id AS id, pr.title AS title, pr.status AS status,
           wi.work_item_id AS work_item_id, wi.title AS work_item_title
    ORDER BY pr.pr_id
    """
    return graph_service.execute_query(query)


@router.get("/bugs")
async def get_bugs():
    """Get all bugs with iteration and PR linkage."""
    query = """
    MATCH (b:Bug)
    OPTIONAL MATCH (iter:Iteration)-[:CONTAINS]->(b)
    OPTIONAL MATCH (b)-[:ASSOCIATED_WITH]->(pr:PullRequest)
    RETURN b.bug_id AS id, b.title AS title, b.state AS state,
           b.priority AS priority, iter.name AS iteration,
           pr.pr_id AS fix_pr
    ORDER BY b.bug_id
    """
    return graph_service.execute_query(query)


@router.get("/flows")
async def get_flows(environment: str | None = None):
    """Get all flows with latest monthly metrics, optionally filtered by environment."""
    if environment:
        query = """
        MATCH (f:Flow)-[:HAS_METRIC]->(fm:FlowMetric)-[:OBSERVED_IN]->(env:Environment {name: $environment})
        WHERE fm.period_type = 'MONTHLY'
        WITH f, env, fm ORDER BY fm.period_start DESC
        WITH f, env, collect(fm)[0] AS latest
        RETURN
            f.name AS flow_id,
            f.flow_signature AS path_sequence,
            latest.total_calls AS total_calls,
            latest.exception_count AS exception_count,
            latest.fragility_score AS fragility_score,
            latest.criticality_score AS criticality_score,
            latest.risk_score AS risk_score,
            env.name AS environment
        ORDER BY fragility_score DESC
        """
        return graph_service.execute_query(query, {"environment": environment})
    else:
        query = """
        MATCH (f:Flow)-[:HAS_METRIC]->(fm:FlowMetric)-[:OBSERVED_IN]->(env:Environment)
        WHERE fm.period_type = 'MONTHLY'
        WITH f, env, fm ORDER BY fm.period_start DESC
        WITH f, env, collect(fm)[0] AS latest
        WITH f,
             sum(latest.total_calls) AS total_calls,
             sum(latest.exception_count) AS exception_count,
             avg(latest.fragility_score) AS fragility_score,
             avg(latest.criticality_score) AS criticality_score,
             avg(latest.risk_score) AS risk_score,
             collect(env.name) AS environments
        RETURN
            f.name AS flow_id,
            f.flow_signature AS path_sequence,
            total_calls,
            exception_count,
            fragility_score,
            criticality_score,
            risk_score,
            environments
        ORDER BY fragility_score DESC
        """
        return graph_service.execute_query(query)


@router.get("/flows/{flow_name}/metrics")
async def get_flow_metrics(flow_name: str, period_type: str = "DAILY", environment: str | None = None):
    """Get time-series metrics for a specific flow, optionally filtered by environment."""
    if environment:
        query = """
        MATCH (f:Flow {name: $flow_name})-[:HAS_METRIC]->(fm:FlowMetric)-[:OBSERVED_IN]->(env:Environment {name: $environment})
        WHERE fm.period_type = $period_type
        RETURN fm.period_start AS period_start, fm.total_calls AS total_calls,
               fm.exception_count AS exception_count, fm.fragility_score AS fragility_score,
               fm.risk_score AS risk_score, env.name AS environment
        ORDER BY period_start ASC
        """
        return graph_service.execute_query(query, {"flow_name": flow_name, "period_type": period_type, "environment": environment})
    else:
        query = """
        MATCH (f:Flow {name: $flow_name})-[:HAS_METRIC]->(fm:FlowMetric)-[:OBSERVED_IN]->(env:Environment)
        WHERE fm.period_type = $period_type
        WITH fm.period_start AS period_start,
             sum(fm.total_calls) AS total_calls,
             sum(fm.exception_count) AS exception_count,
             CASE WHEN sum(fm.total_calls) > 0
                  THEN toFloat(sum(fm.exception_count)) / sum(fm.total_calls)
                  ELSE 0 END AS fragility_score,
             avg(fm.risk_score) AS risk_score
        RETURN period_start, total_calls, exception_count, fragility_score, risk_score
        ORDER BY period_start ASC
        """
        return graph_service.execute_query(query, {"flow_name": flow_name, "period_type": period_type})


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


@router.get("/environments")
async def get_environments():
    """Get all environments."""
    query = """
    MATCH (e:Environment)
    RETURN e.name AS name
    ORDER BY e.name
    """
    return graph_service.execute_query(query)


@router.get("/nodes/{label}")
async def get_nodes_by_label(label: str, limit: int = 25):
    """Get sample nodes for a given label with all their properties."""
    # Whitelist of allowed labels to prevent injection
    allowed = {
        "AgentExecution", "Document", "DocumentSection", "WorkItem", "Bug",
        "Iteration", "Repository", "Folder", "File", "Class", "Method",
        "Flow", "DbTable", "UnitTest", "PullRequest", "Commit", "TestSuite",
        "TestCase", "Environment", "Release", "Pipeline", "Artifact",
        "FlowMetric", "Incident", "SecurityFinding",
    }
    if label not in allowed:
        return []
    query = f"MATCH (n:{label}) RETURN properties(n) AS props LIMIT $limit"
    return graph_service.execute_query(query, {"limit": limit})


@router.get("/iterations")
async def get_iterations():
    """Get iterations with work item and bug counts."""
    query = """
    MATCH (iter:Iteration)
    OPTIONAL MATCH (iter)-[:CONTAINS]->(wi:WorkItem)
    OPTIONAL MATCH (iter)-[:CONTAINS]->(b:Bug)
    RETURN iter.iteration_id AS id, iter.name AS name,
           iter.start_date AS start_date, iter.end_date AS end_date,
           iter.state AS state,
           count(DISTINCT wi) AS work_item_count,
           count(DISTINCT b) AS bug_count
    ORDER BY iter.start_date ASC
    """
    return graph_service.execute_query(query)


@router.get("/test-coverage")
async def get_test_coverage():
    """Get comprehensive test coverage statistics from the graph."""
    # Method coverage
    method_coverage = graph_service.execute_query("""
    MATCH (m:Method)
    OPTIONAL MATCH (m)<-[:TESTS]-(ut:UnitTest)
    RETURN count(m) AS total_methods,
           count(ut) AS tested_methods
    """)

    # Unit tests with their target methods
    unit_tests = graph_service.execute_query("""
    MATCH (ut:UnitTest)-[:TESTS]->(m:Method)<-[:CONTAINS]-(cls:Class)
    RETURN ut.name AS test_name, ut.test_id AS test_id, ut.framework AS framework,
           m.name AS method_name, cls.name AS class_name
    ORDER BY cls.name, m.name
    """)

    # Test suites with case counts
    suites = graph_service.execute_query("""
    MATCH (ts:TestSuite)-[:CONTAINS]->(tc:TestCase)
    RETURN ts.name AS suite_name, ts.suite_id AS suite_id, ts.test_type AS test_type,
           count(tc) AS case_count
    ORDER BY ts.name
    """)

    # Work Item validation coverage
    wi_coverage = graph_service.execute_query("""
    MATCH (wi:WorkItem)
    OPTIONAL MATCH (tc:TestCase)-[:VALIDATES]->(wi)
    RETURN wi.work_item_id AS work_item_id, wi.title AS title,
           count(tc) AS test_case_count
    ORDER BY wi.work_item_id
    """)

    # Test cases per suite
    test_cases = graph_service.execute_query("""
    MATCH (ts:TestSuite)-[:CONTAINS]->(tc:TestCase)
    OPTIONAL MATCH (tc)-[:VALIDATES]->(wi:WorkItem)
    RETURN tc.test_case_id AS test_case_id, tc.title AS title, tc.priority AS priority,
           ts.name AS suite_name, wi.work_item_id AS validates_wi
    ORDER BY ts.name, tc.test_case_id
    """)

    mc = method_coverage[0] if method_coverage else {"total_methods": 0, "tested_methods": 0}
    return {
        "method_coverage": {
            "total": mc["total_methods"],
            "tested": mc["tested_methods"],
            "percentage": round(mc["tested_methods"] / mc["total_methods"] * 100, 1) if mc["total_methods"] > 0 else 0,
        },
        "unit_tests": unit_tests,
        "suites": suites,
        "wi_coverage": wi_coverage,
        "test_cases": test_cases,
    }


@router.get("/incidents")
async def get_incidents():
    """Get all incidents with environment linkage."""
    query = """
    MATCH (inc:Incident)
    RETURN inc.incident_id AS incident_id, inc.title AS title,
           inc.severity AS severity, inc.status AS status,
           inc.environment AS environment,
           inc.root_cause AS root_cause, inc.resolution AS resolution
    ORDER BY CASE inc.severity WHEN 'Critical' THEN 0 WHEN 'High' THEN 1 WHEN 'Medium' THEN 2 ELSE 3 END
    """
    return graph_service.execute_query(query)


# --- LIVE GOVERNANCE DEMO ENDPOINTS ---

@router.post("/inject-critical-finding")
async def inject_critical_finding(pr_id: str = "PR-108"):
    """
    Inject a Critical SecurityFinding into the graph attached to a method
    changed by the given PR. Used to demonstrate live OPA gating —
    after injection, SecurityReviewer will detect it and OPA will DENY
    the resulting action.
    """
    query = """
    MATCH (pr:PullRequest {pr_id: $pr_id})-[:CONTAINS]->(c:Commit)-[:MODIFIES]->(f:File)
          -[:CONTAINS]->(cls:Class)-[:CONTAINS]->(m:Method)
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
