"""
Parameterized Cypher queries used by the GraphQL repository layer.

All graph traversal logic lives here. Resolvers must not author Cypher.
Each function returns plain ``list[dict]`` records produced by
``GraphService.execute_query``.

Schema assumptions (verified against ``neo4j/seed/002_seed_data.cypher``):
    * (WorkItem)-[:REFERENCES]->(DocumentSection) — with similarity_score
    * (WorkItem)-[:ASSOCIATED_WITH]->(PullRequest)-[:CONTAINS]->(Commit)
        -[:MODIFIES]->(File)-[:CONTAINS]->(Class)-[:CONTAINS]->(Method)
    * (Method)-[:PART_OF]->(Flow)
    * (Flow)-[:HAS_METRIC]->(FlowMetric)-[:OBSERVED_IN]->(Environment)
    * (Incident)-[:RAISED_IN]->(Environment)
    * (Incident)-[:SIMILAR_TO]->(DocumentSection|WorkItem|Bug|Incident)
        with similarity_score
"""

from typing import Any

from core.graph_service import graph_service


# ---------------------------------------------------------------------------
# Work Item
# ---------------------------------------------------------------------------

WORK_ITEM_DETAIL = """
MATCH (wi:WorkItem {work_item_id: $work_item_id})
RETURN
    wi.work_item_id        AS work_item_id,
    wi.title               AS title,
    wi.description         AS description,
    wi.acceptance_criteria AS acceptance_criteria,
    wi.work_item_type      AS work_item_type,
    wi.state               AS state,
    wi.priority            AS priority,
    wi.url                 AS url
LIMIT 1
"""

WORK_ITEM_RELATED_DOCUMENTS = """
MATCH (wi:WorkItem {work_item_id: $work_item_id})-[r:REFERENCES]->(ds:DocumentSection)
OPTIONAL MATCH (doc:Document)-[:CONTAINS]->(ds)
WITH DISTINCT ds, doc, r
RETURN
    doc.document_id      AS document_id,
    doc.title            AS document_title,
    ds.section_id        AS section_id,
    ds.title             AS section_title,
    ds.content           AS section_content,
    r.similarity_score   AS similarity_score
ORDER BY similarity_score DESC
LIMIT 20
"""

WORK_ITEM_IMPLEMENTATION_METHODS = """
MATCH (wi:WorkItem {work_item_id: $work_item_id})-[:ASSOCIATED_WITH]->(pr:PullRequest)
    -[:CONTAINS]->(:Commit)
    -[:MODIFIES]->(f:File)
    -[:CONTAINS]->(cls:Class)
    -[:CONTAINS]->(m:Method)
RETURN DISTINCT
    m.method_id  AS method_id,
    m.name       AS method_name,
    m.signature  AS signature,
    cls.name     AS class_name,
    f.path       AS file_path
ORDER BY cls.name, m.name
LIMIT 50
"""

WORK_ITEM_IMPACTED_FLOWS = """
MATCH (wi:WorkItem {work_item_id: $work_item_id})-[:ASSOCIATED_WITH]->(:PullRequest)
    -[:CONTAINS]->(:Commit)
    -[:MODIFIES]->(:File)
    -[:CONTAINS]->(:Class)
    -[:CONTAINS]->(m:Method)-[:PART_OF]->(flow:Flow)
RETURN DISTINCT
    flow.flow_id        AS flow_id,
    flow.name           AS flow_name,
    flow.flow_signature AS flow_signature,
    flow.description    AS description
ORDER BY flow.name
LIMIT 25
"""

WORK_ITEM_RELATED_INCIDENTS = """
MATCH (inc:Incident)-[r:SIMILAR_TO]->(wi:WorkItem {work_item_id: $work_item_id})
RETURN DISTINCT
    inc.incident_id      AS incident_id,
    inc.title            AS title,
    inc.severity         AS severity,
    inc.status           AS status,
    r.similarity_score   AS similarity_score
ORDER BY r.similarity_score DESC
LIMIT 10
"""


# ---------------------------------------------------------------------------
# Incident
# ---------------------------------------------------------------------------

INCIDENT_DETAIL = """
MATCH (inc:Incident {incident_id: $incident_id})
OPTIONAL MATCH (inc)-[:RAISED_IN]->(env:Environment)
RETURN
    inc.incident_id    AS incident_id,
    inc.title          AS title,
    inc.description    AS description,
    inc.severity       AS severity,
    inc.status         AS status,
    inc.root_cause     AS root_cause,
    inc.resolution     AS resolution,
    inc.workaround     AS workaround,
    inc.url            AS url,
    env.environment_id AS environment_id,
    env.name           AS environment_name
LIMIT 1
"""

INCIDENT_RELATED_DOCUMENTS = """
MATCH (inc:Incident {incident_id: $incident_id})-[r:SIMILAR_TO]->(ds:DocumentSection)
OPTIONAL MATCH (doc:Document)-[:CONTAINS]->(ds)
WITH DISTINCT ds, doc, r
RETURN
    doc.document_id    AS document_id,
    doc.title          AS document_title,
    ds.section_id      AS section_id,
    ds.title           AS section_title,
    ds.content         AS section_content,
    r.similarity_score AS similarity_score
ORDER BY similarity_score DESC
LIMIT 10
"""

INCIDENT_RELATED_WORK_ITEMS = """
MATCH (inc:Incident {incident_id: $incident_id})-[r:SIMILAR_TO]->(wi:WorkItem)
RETURN DISTINCT
    wi.work_item_id    AS work_item_id,
    wi.title           AS title,
    wi.work_item_type  AS work_item_type,
    wi.state           AS state,
    r.similarity_score AS similarity_score
ORDER BY r.similarity_score DESC
LIMIT 10
"""

# Incidents have no direct edge to Flow. Bridge via similar Work Items
# and the Work Item -> PR -> ... -> Method -> Flow traversal.
INCIDENT_IMPACTED_FLOWS = """
MATCH (inc:Incident {incident_id: $incident_id})-[:SIMILAR_TO]->(wi:WorkItem)
MATCH (wi)-[:ASSOCIATED_WITH]->(:PullRequest)
    -[:CONTAINS]->(:Commit)
    -[:MODIFIES]->(:File)
    -[:CONTAINS]->(:Class)
    -[:CONTAINS]->(m:Method)-[:PART_OF]->(flow:Flow)
RETURN DISTINCT
    flow.flow_id        AS flow_id,
    flow.name           AS flow_name,
    flow.flow_signature AS flow_signature,
    flow.description    AS description
ORDER BY flow.name
LIMIT 25
"""

# Latest FlowMetric (per flow) observed in the incident's environment.
# Notes:
#   * The Incident -> WorkItem -> ... -> Method -> Flow chain fans out, so we
#     dedupe (flow, fm) pairs with WITH DISTINCT before sorting and folding
#     to avoid duplicate metrics in the per-flow collect.
#   * Neo4j 5 Community does NOT support `NULLS FIRST/LAST`. We sort by
#     `latest.risk_score IS NULL` first to push null scores to the end while
#     remaining compatible with Cypher.
INCIDENT_LATEST_FLOW_METRICS = """
MATCH (inc:Incident {incident_id: $incident_id})-[:RAISED_IN]->(env:Environment)
MATCH (inc)-[:SIMILAR_TO]->(wi:WorkItem)
    -[:ASSOCIATED_WITH]->(:PullRequest)
    -[:CONTAINS]->(:Commit)
    -[:MODIFIES]->(:File)
    -[:CONTAINS]->(:Class)
    -[:CONTAINS]->(m:Method)-[:PART_OF]->(flow:Flow)
MATCH (flow)-[:HAS_METRIC]->(fm:FlowMetric)-[:OBSERVED_IN]->(env)
WITH DISTINCT flow, fm
ORDER BY fm.period_start DESC
WITH flow, collect(fm)[0] AS latest
RETURN
    flow.flow_id             AS flow_id,
    flow.name                AS flow_name,
    latest.period_start      AS period_start,
    latest.period_end        AS period_end,
    latest.total_calls       AS total_calls,
    latest.exception_count   AS exception_count,
    latest.fragility_score   AS fragility_score,
    latest.criticality_score AS criticality_score,
    latest.risk_score        AS risk_score
ORDER BY latest.risk_score IS NULL, latest.risk_score DESC
LIMIT 25
"""


# ---------------------------------------------------------------------------
# Repository functions
# ---------------------------------------------------------------------------

def _run(query: str, params: dict[str, Any]) -> list[dict[str, Any]]:
    """Execute a parameterized Cypher query through the shared GraphService."""
    return graph_service.execute_query(query, params)


def fetch_work_item(work_item_id: str) -> dict[str, Any] | None:
    """Return Work Item header properties or ``None`` if not found."""
    rows = _run(WORK_ITEM_DETAIL, {"work_item_id": work_item_id})
    return rows[0] if rows and rows[0].get("work_item_id") else None


def fetch_work_item_documents(work_item_id: str) -> list[dict[str, Any]]:
    """Return DocumentSection neighbors referenced by the Work Item."""
    return _run(WORK_ITEM_RELATED_DOCUMENTS, {"work_item_id": work_item_id})


def fetch_work_item_methods(work_item_id: str) -> list[dict[str, Any]]:
    """Return Methods modified through the Work Item's pull requests."""
    return _run(WORK_ITEM_IMPLEMENTATION_METHODS, {"work_item_id": work_item_id})


def fetch_work_item_flows(work_item_id: str) -> list[dict[str, Any]]:
    """Return Flows containing methods modified by the Work Item."""
    return _run(WORK_ITEM_IMPACTED_FLOWS, {"work_item_id": work_item_id})


def fetch_work_item_incidents(work_item_id: str) -> list[dict[str, Any]]:
    """Return Incidents semantically similar to the Work Item."""
    return _run(WORK_ITEM_RELATED_INCIDENTS, {"work_item_id": work_item_id})


def fetch_incident(incident_id: str) -> dict[str, Any] | None:
    """Return Incident header plus its environment, or ``None`` if not found."""
    rows = _run(INCIDENT_DETAIL, {"incident_id": incident_id})
    return rows[0] if rows and rows[0].get("incident_id") else None


def fetch_incident_documents(incident_id: str) -> list[dict[str, Any]]:
    """Return DocumentSection neighbors semantically similar to the Incident."""
    return _run(INCIDENT_RELATED_DOCUMENTS, {"incident_id": incident_id})


def fetch_incident_work_items(incident_id: str) -> list[dict[str, Any]]:
    """Return Work Items semantically similar to the Incident."""
    return _run(INCIDENT_RELATED_WORK_ITEMS, {"incident_id": incident_id})


def fetch_incident_flows(incident_id: str) -> list[dict[str, Any]]:
    """Return Flows reachable from the Incident's similar Work Items."""
    return _run(INCIDENT_IMPACTED_FLOWS, {"incident_id": incident_id})


def fetch_incident_flow_metrics(incident_id: str) -> list[dict[str, Any]]:
    """Return latest FlowMetric per impacted Flow in the incident's environment."""
    return _run(INCIDENT_LATEST_FLOW_METRICS, {"incident_id": incident_id})
