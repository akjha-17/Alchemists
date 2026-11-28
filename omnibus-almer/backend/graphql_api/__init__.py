"""
GraphQL consumer API for Omnibus Oracle.

This package exposes a thin, business-friendly GraphQL surface over the
Neo4j knowledge graph. It is intentionally consumer-centric: it returns
business concepts (Work Items, Incidents, Documentation, Flows) and never
exposes Cypher, raw graph nodes, or relationship types.

Module layout:
    types.py          - Strawberry GraphQL type definitions (DTOs)
    neo4j_queries.py  - Parameterized Cypher queries (repository layer)
    resolvers.py      - Resolver functions mapping graph rows to DTOs
    schema.py         - Strawberry schema and FastAPI router factory

Note: this package is named ``graphql_api`` (not ``graphql``) to avoid
shadowing the ``graphql-core`` PyPI package that Strawberry depends on.
"""

from graphql_api.schema import graphql_router

__all__ = ["graphql_router"]
