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

    doc_scores = []
    bug_scores = []
    wit_scores = []
    inc_scores = []

    for doc in docs:

        score = cosine_similarity(
            [item["embedding"]],
            [doc["embedding"]]
        )[0][0]

        doc_scores.append(
            (
                doc["id"],
                doc["title"],
                score
            )
        )

    doc_scores.sort(
        key=lambda x: x[2],
        reverse=True
    )

    for bug in bugs:

        score = cosine_similarity(
            [item["embedding"]],
            [bug["embedding"]]
        )[0][0]

        bug_scores.append(
            (
                bug["id"],
                bug["title"],
                score
            )
        )

    bug_scores.sort(
        key=lambda x: x[2],
        reverse=True
    )

    for wit in work_items:

        score = cosine_similarity(
            [item["embedding"]],
            [wit["embedding"]]
        )[0][0]

        wit_scores.append(
            (
                wit["id"],
                wit["title"],
                score
            )
        )

    wit_scores.sort(
        key=lambda x: x[2],
        reverse=True
    )

    for inc in incidents:

        score = cosine_similarity(
            [item["embedding"]],
            [inc["embedding"]]
        )[0][0]

        inc_scores.append(
            (
                inc["id"],
                inc["title"],
                score
            )
        )

    inc_scores.sort(
        key=lambda x: x[2],
        reverse=True
    )

    print()
    print("Top Document-Section Matches")
    print()

    for doc_id, title, score in doc_scores[:5]:

        print(
            f"{score:.4f}  {doc_id:<15} {title}"
        )

    print()

    print("Top Bug Matches")
    print()

    for bug_id, title, score in bug_scores[:5]:

        print(
            f"{score:.4f}  {bug_id:<15} {title}"
        )

    print()
    print("Top WorkItem Matches")
    print()

    for wit_id, title, score in wit_scores[:5]:

        print(
            f"{score:.4f}  {wit_id:<15} {title}"
        )

    print()

    input(
        "\nPress ENTER for next item..."
    )

