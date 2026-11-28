from sklearn.metrics.pairwise import cosine_similarity
from neo4j import GraphDatabase

URI = "bolt://localhost:7687"
USER = "neo4j"
PASSWORD = "omnibus-oracle-2026"

driver = GraphDatabase.driver(
    URI,
    auth=(USER, PASSWORD)
)

# --------------------------------------------------
# Load Document Sections
# --------------------------------------------------

with driver.session() as session:

    docs = list(session.run("""
        MATCH (s:DocumentSection)

        RETURN
            s.section_id AS id,
            s.title AS title,
            s.embedding_vector AS embedding

        ORDER BY s.section_id
    """))

# --------------------------------------------------
# Load WorkItems
# --------------------------------------------------

with driver.session() as session:

    work_items = list(session.run("""
        MATCH (w:WorkItem)

        RETURN
            w.work_item_id AS id,
            w.title AS title,
            w.embedding_vector AS embedding

        ORDER BY w.work_item_id
    """))

# --------------------------------------------------
# Load Bugs
# --------------------------------------------------

with driver.session() as session:

    bugs = list(session.run("""
        MATCH (b:Bug)

        RETURN
            b.bug_id AS id,
            b.title AS title,
            b.embedding_vector AS embedding

        ORDER BY b.bug_id
    """))

# --------------------------------------------------
# Load Incidents
# --------------------------------------------------

with driver.session() as session:

    incidents = list(session.run("""
        MATCH (i:Incident)

        RETURN
            i.incident_id AS id,
            i.title AS title,
            i.embedding_vector AS embedding

        ORDER BY i.incident_id
    """))

# --------------------------------------------------
# Combine
# --------------------------------------------------

items = []

# for w in work_items:
#     items.append({
#         "id": w["id"],
#         "title": w["title"],
#         "embedding": w["embedding"],
#         "type": "WorkItem"
#     })

# for b in bugs:
#     items.append({
#         "id": b["id"],
#         "title": b["title"],
#         "embedding": b["embedding"],
#         "type": "Bug"
#     })

for i in incidents:
    items.append({
        "id": i["id"],
        "title": i["title"],
        "embedding": i["embedding"],
        "type": "Incident"
    })

# --------------------------------------------------
# Compare
# --------------------------------------------------

for item in items:

    print()
    print("=" * 100)

    print(
        f"{item['type']} {item['id']} : {item['title']}"
    )

    scores = []

    for doc in docs:

        score = cosine_similarity(
            [item["embedding"]],
            [doc["embedding"]]
        )[0][0]

        scores.append(
            (
                doc["id"],
                doc["title"],
                score
            )
        )

    scores.sort(
        key=lambda x: x[2],
        reverse=True
    )

    print()
    print("Top Matches")
    print()

    for doc_id, title, score in scores[:10]:

        print(
            f"{score:.4f}  {doc_id:<15} {title}"
        )

    print()
    print("Current Seed Relationships")

    with driver.session() as session:

        refs = list(session.run(
            """
            MATCH (item)-[r:REFERENCES]->(sec)

            WHERE
                (
                    item:WorkItem
                    AND item.work_item_id = $id
                )
                OR
                (
                    item:Bug
                    AND item.bug_id = $id
                )

            RETURN
                sec.section_id AS section_id,
                r.similarity_score AS score

            ORDER BY score DESC
            """,
            id=item["id"]
        ))

    for ref in refs:

        print(
            f"Seed -> {ref['section_id']} ({ref['score']})"
        )

    input(
        "\nPress ENTER for next item..."
    )