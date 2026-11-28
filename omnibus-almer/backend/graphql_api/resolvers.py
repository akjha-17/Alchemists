"""
Resolver functions that map repository rows to Strawberry GraphQL DTOs.

Resolvers contain no Cypher and no graph traversal logic. They call
repository functions in :mod:`graphql_api.neo4j_queries` and assemble
business-friendly DTOs declared in :mod:`graphql_api.types`.
"""

from __future__ import annotations

from typing import Any, Optional

from graphql_api import neo4j_queries as repo
from graphql_api.types import (
    Environment,
    FlowMetric,
    ImpactedFlow,
    ImplementationMethod,
    Incident,
    RelatedDocument,
    RelatedIncident,
    RelatedWorkItem,
    WorkItem,
)


# ---------------------------------------------------------------------------
# Mapping helpers (graph row -> DTO)
# ---------------------------------------------------------------------------

def _to_related_document(row: dict[str, Any]) -> RelatedDocument:
    return RelatedDocument(
        document_id=row.get("document_id"),
        document_title=row.get("document_title"),
        section_id=row.get("section_id") or "",
        section_title=row.get("section_title"),
        section_content=row.get("section_content"),
        similarity_score=row.get("similarity_score"),
    )


def _to_method(row: dict[str, Any]) -> ImplementationMethod:
    return ImplementationMethod(
        method_id=row.get("method_id"),
        method_name=row.get("method_name") or "",
        signature=row.get("signature"),
        class_name=row.get("class_name"),
        file_path=row.get("file_path"),
    )


def _to_flow(row: dict[str, Any]) -> ImpactedFlow:
    return ImpactedFlow(
        flow_id=row.get("flow_id"),
        flow_name=row.get("flow_name") or "",
        flow_signature=row.get("flow_signature"),
        description=row.get("description"),
    )


def _to_flow_metric(row: dict[str, Any]) -> FlowMetric:
    return FlowMetric(
        flow_id=row.get("flow_id"),
        flow_name=row.get("flow_name") or "",
        period_start=row.get("period_start"),
        period_end=row.get("period_end"),
        total_calls=row.get("total_calls"),
        exception_count=row.get("exception_count"),
        fragility_score=row.get("fragility_score"),
        criticality_score=row.get("criticality_score"),
        risk_score=row.get("risk_score"),
    )


def _to_related_incident(row: dict[str, Any]) -> RelatedIncident:
    return RelatedIncident(
        incident_id=row.get("incident_id") or "",
        title=row.get("title"),
        severity=row.get("severity"),
        status=row.get("status"),
        similarity_score=row.get("similarity_score"),
    )


def _to_related_work_item(row: dict[str, Any]) -> RelatedWorkItem:
    return RelatedWorkItem(
        work_item_id=row.get("work_item_id") or "",
        title=row.get("title"),
        work_item_type=row.get("work_item_type"),
        state=row.get("state"),
        similarity_score=row.get("similarity_score"),
    )


# ---------------------------------------------------------------------------
# Root resolvers
# ---------------------------------------------------------------------------

def resolve_work_item(work_item_id: str) -> Optional[WorkItem]:
    """Resolve the ``workItem(id:)`` root query.

    Returns ``None`` when no Work Item with the given id exists.
    """
    header = repo.fetch_work_item(work_item_id)
    if not header:
        return None

    documents = [_to_related_document(r) for r in repo.fetch_work_item_documents(work_item_id)]
    methods = [_to_method(r) for r in repo.fetch_work_item_methods(work_item_id)]
    flows = [_to_flow(r) for r in repo.fetch_work_item_flows(work_item_id)]
    incidents = [_to_related_incident(r) for r in repo.fetch_work_item_incidents(work_item_id)]

    return WorkItem(
        work_item_id=header.get("work_item_id") or work_item_id,
        title=header.get("title"),
        description=header.get("description"),
        acceptance_criteria=header.get("acceptance_criteria"),
        work_item_type=header.get("work_item_type"),
        state=header.get("state"),
        priority=header.get("priority"),
        url=header.get("url"),
        related_documents=documents,
        implementation_methods=methods,
        impacted_flows=flows,
        related_incidents=incidents,
    )


def resolve_incident(incident_id: str) -> Optional[Incident]:
    """Resolve the ``incident(id:)`` root query.

    Returns ``None`` when no Incident with the given id exists.
    """
    header = repo.fetch_incident(incident_id)
    if not header:
        return None

    environment: Optional[Environment] = None
    if header.get("environment_id") or header.get("environment_name"):
        environment = Environment(
            environment_id=header.get("environment_id"),
            name=header.get("environment_name"),
        )

    documents = [_to_related_document(r) for r in repo.fetch_incident_documents(incident_id)]
    work_items = [_to_related_work_item(r) for r in repo.fetch_incident_work_items(incident_id)]
    flows = [_to_flow(r) for r in repo.fetch_incident_flows(incident_id)]
    metrics = [_to_flow_metric(r) for r in repo.fetch_incident_flow_metrics(incident_id)]

    return Incident(
        incident_id=header.get("incident_id") or incident_id,
        title=header.get("title"),
        description=header.get("description"),
        severity=header.get("severity"),
        status=header.get("status"),
        root_cause=header.get("root_cause"),
        resolution=header.get("resolution"),
        workaround=header.get("workaround"),
        url=header.get("url"),
        environment=environment,
        related_documents=documents,
        related_work_items=work_items,
        impacted_flows=flows,
        latest_flow_metrics=metrics,
    )
