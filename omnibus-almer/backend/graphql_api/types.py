"""
Strawberry GraphQL type definitions for the Omnibus Oracle consumer API.

The types in this module are intentionally **business concepts**, not graph
nodes. Consumers see Work Items, Incidents, Documentation, Flows, and
metrics — never relationship types or Cypher fragments.
"""

from __future__ import annotations

from typing import Optional

import strawberry


# ---------------------------------------------------------------------------
# Shared / supporting types
# ---------------------------------------------------------------------------

@strawberry.type
class RelatedDocument:
    """A documentation section associated with a Work Item or Incident.

    Both the parent ``Document`` and the matched ``DocumentSection`` are
    exposed so consumers (e.g. the Support Agent) can render section-level
    text alongside the document it belongs to.
    """

    document_id: Optional[str] = None
    document_title: Optional[str] = None
    section_id: str
    section_title: Optional[str] = None
    section_content: Optional[str] = None
    similarity_score: Optional[float] = None


@strawberry.type
class ImplementationMethod:
    """An application method linked to a Work Item via its pull requests."""

    method_id: Optional[str] = None
    method_name: str
    signature: Optional[str] = None
    class_name: Optional[str] = None
    file_path: Optional[str] = None


@strawberry.type
class ImpactedFlow:
    """A business execution flow impacted by a Work Item or Incident."""

    flow_id: Optional[str] = None
    flow_name: str
    flow_signature: Optional[str] = None
    description: Optional[str] = None


@strawberry.type
class FlowMetric:
    """Latest operational metric for a flow within an environment."""

    flow_id: Optional[str] = None
    flow_name: str
    period_start: Optional[str] = None
    period_end: Optional[str] = None
    total_calls: Optional[int] = None
    exception_count: Optional[int] = None
    fragility_score: Optional[float] = None
    criticality_score: Optional[float] = None
    risk_score: Optional[float] = None


@strawberry.type
class Environment:
    """Deployment environment in which an incident was observed."""

    environment_id: Optional[str] = None
    name: Optional[str] = None


@strawberry.type
class RelatedIncident:
    """An incident semantically related to a Work Item."""

    incident_id: str
    title: Optional[str] = None
    severity: Optional[str] = None
    status: Optional[str] = None
    similarity_score: Optional[float] = None


@strawberry.type
class RelatedWorkItem:
    """A Work Item semantically related to an Incident."""

    work_item_id: str
    title: Optional[str] = None
    work_item_type: Optional[str] = None
    state: Optional[str] = None
    similarity_score: Optional[float] = None


# ---------------------------------------------------------------------------
# Root types
# ---------------------------------------------------------------------------

@strawberry.type
class WorkItem:
    """A delivery work item with its surrounding business knowledge graph."""

    work_item_id: str
    title: Optional[str] = None
    description: Optional[str] = None
    acceptance_criteria: Optional[str] = None
    work_item_type: Optional[str] = None
    state: Optional[str] = None
    priority: Optional[int] = None
    url: Optional[str] = None

    related_documents: list[RelatedDocument] = strawberry.field(default_factory=list)
    implementation_methods: list[ImplementationMethod] = strawberry.field(default_factory=list)
    impacted_flows: list[ImpactedFlow] = strawberry.field(default_factory=list)
    related_incidents: list[RelatedIncident] = strawberry.field(default_factory=list)


@strawberry.type
class Incident:
    """A production incident with its operational context."""

    incident_id: str
    title: Optional[str] = None
    description: Optional[str] = None
    severity: Optional[str] = None
    status: Optional[str] = None
    root_cause: Optional[str] = None
    resolution: Optional[str] = None
    workaround: Optional[str] = None
    url: Optional[str] = None

    environment: Optional[Environment] = None
    related_documents: list[RelatedDocument] = strawberry.field(default_factory=list)
    related_work_items: list[RelatedWorkItem] = strawberry.field(default_factory=list)
    impacted_flows: list[ImpactedFlow] = strawberry.field(default_factory=list)
    latest_flow_metrics: list[FlowMetric] = strawberry.field(default_factory=list)
