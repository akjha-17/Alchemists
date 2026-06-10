"""
GraphQL schema definition and FastAPI router for Omnibus Oracle.

Exposes a single ``POST /graphql`` endpoint with the GraphiQL IDE enabled
for local development. Only the ``workItem`` and ``incident`` root queries
are implemented in this POC iteration; ``flow``, ``release`` and ``search``
from the spec remain TODO.
"""

from __future__ import annotations

from typing import Optional

import strawberry
from strawberry.fastapi import GraphQLRouter

from graphql_api.resolvers import resolve_incident, resolve_work_item
from graphql_api.types import Incident, WorkItem


@strawberry.type
class Query:
    """Root query exposing Omnibus Oracle business knowledge."""

    @strawberry.field(description="Retrieve a Work Item with its surrounding business knowledge.")
    def work_item(self, id: str) -> Optional[WorkItem]:
        return resolve_work_item(id)

    @strawberry.field(description="Retrieve an Incident with its operational context.")
    def incident(self, id: str) -> Optional[Incident]:
        return resolve_incident(id)


schema = strawberry.Schema(query=Query)

graphql_router = GraphQLRouter(
    schema,
    path="/graphql",
    graphiql=True,
)
