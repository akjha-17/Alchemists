from sklearn.metrics.pairwise import cosine_similarity
from neo4j import GraphDatabase

URI = "bolt://localhost:7687"
USER = "neo4j"
PASSWORD = "omnibus-oracle-2026"

TOP_N = 3
THRESHOLD = 0.4

driver = GraphDatabase.driver(
    URI,
    auth=(USER, PASSWORD)
)

# ============================================================
# Load Data
# ============================================================

with driver.session() as session:

    docs = [
        {
            "id": r["id"],
            "title": r["title"],
            "embedding": r["embedding"]
        }
        for r in session.run("""
            MATCH (s:DocumentSection)

            RETURN
                s.section_id AS id,
                s.title AS title,
                s.embedding_vector AS embedding

            ORDER BY s.section_id
        """)
    ]

    work_items = [
        {
            "id": r["id"],
            "title": r["title"],
            "embedding": r["embedding"]
        }
        for r in session.run("""
            MATCH (w:WorkItem)

            RETURN
                w.work_item_id AS id,
                w.title AS title,
                w.embedding_vector AS embedding

            ORDER BY w.work_item_id
        """)
    ]

    bugs = [
        {
            "id": r["id"],
            "title": r["title"],
            "embedding": r["embedding"]
        }
        for r in session.run("""
            MATCH (b:Bug)

            RETURN
                b.bug_id AS id,
                b.title AS title,
                b.embedding_vector AS embedding

            ORDER BY b.bug_id
        """)
    ]

    incidents = [
        {
            "id": r["id"],
            "title": r["title"],
            "embedding": r["embedding"]
        }
        for r in session.run("""
            MATCH (i:Incident)

            RETURN
                i.incident_id AS id,
                i.title AS title,
                i.embedding_vector AS embedding

            ORDER BY i.incident_id
        """)
    ]

print(f"Loaded {len(docs)} document sections")
print(f"Loaded {len(work_items)} work items")
print(f"Loaded {len(bugs)} bugs")
print(f"Loaded {len(incidents)} incidents")

# ============================================================
# Helper
# ============================================================

def get_top_matches(
    source_embedding,
    candidates,
    top_n=3,
    threshold=0.4
):

    scores = []

    for candidate in candidates:

        score = cosine_similarity(
            [source_embedding],
            [candidate["embedding"]]
        )[0][0]

        if score >= threshold:

            scores.append(
                (
                    candidate["id"],
                    candidate["title"],
                    float(score)
                )
            )

    scores.sort(
        key=lambda x: x[2],
        reverse=True
    )

    return scores[:top_n]


# ============================================================
# Relationship Creation
# ============================================================

def create_doc_links(
    session,
    incident_id,
    matches
):

    for target_id, _, score in matches:

        session.run(
            """
            MATCH (i:Incident {
                incident_id:$incident_id
            })

            MATCH (d:DocumentSection {
                section_id:$target_id
            })

            MERGE (i)-[r:SIMILAR_TO]->(d)

            SET
                r.similarity_score = $score,
                r.relationship_origin = 'embedding'
            """,
            incident_id=incident_id,
            target_id=target_id,
            score=score
        )


def create_bug_links(
    session,
    incident_id,
    matches
):

    for target_id, _, score in matches:

        session.run(
            """
            MATCH (i:Incident {
                incident_id:$incident_id
            })

            MATCH (b:Bug {
                bug_id:$target_id
            })

            MERGE (i)-[r:SIMILAR_TO]->(b)

            SET
                r.similarity_score = $score,
                r.relationship_origin = 'embedding'
            """,
            incident_id=incident_id,
            target_id=target_id,
            score=score
        )


def create_workitem_links(
    session,
    incident_id,
    matches
):

    for target_id, _, score in matches:

        session.run(
            """
            MATCH (i:Incident {
                incident_id:$incident_id
            })

            MATCH (w:WorkItem {
                work_item_id:$target_id
            })

            MERGE (i)-[r:SIMILAR_TO]->(w)

            SET
                r.similarity_score = $score,
                r.relationship_origin = 'embedding'
            """,
            incident_id=incident_id,
            target_id=target_id,
            score=score
        )


def create_incident_links(
    session,
    incident_id,
    matches
):

    for target_id, _, score in matches:

        session.run(
            """
            MATCH (i1:Incident {
                incident_id:$incident_id
            })

            MATCH (i2:Incident {
                incident_id:$target_id
            })

            MERGE (i1)-[r:SIMILAR_TO]->(i2)

            SET
                r.similarity_score = $score,
                r.relationship_origin = 'embedding'
            """,
            incident_id=incident_id,
            target_id=target_id,
            score=score
        )


# ============================================================
# Build Links
# ============================================================

for incident in incidents:

    print()
    print("=" * 100)
    print(
        f"Processing {incident['id']} : {incident['title']}"
    )

    doc_matches = get_top_matches(
        incident["embedding"],
        docs,
        TOP_N,
        THRESHOLD
    )

    bug_matches = get_top_matches(
        incident["embedding"],
        bugs,
        TOP_N,
        THRESHOLD
    )

    workitem_matches = get_top_matches(
        incident["embedding"],
        work_items,
        TOP_N,
        THRESHOLD
    )

    incident_matches = get_top_matches(
        incident["embedding"],
        [
            i
            for i in incidents
            if i["id"] != incident["id"]
        ],
        TOP_N,
        THRESHOLD
    )

    print("Documents")
    for _, title, score in doc_matches:
        print(f"  {score:.4f}  {title}")

    print("Bugs")
    for _, title, score in bug_matches:
        print(f"  {score:.4f}  {title}")

    print("WorkItems")
    for _, title, score in workitem_matches:
        print(f"  {score:.4f}  {title}")

    print("Incidents")
    for _, title, score in incident_matches:
        print(f"  {score:.4f}  {title}")

    with driver.session() as session:

        create_doc_links(
            session,
            incident["id"],
            doc_matches
        )

        create_bug_links(
            session,
            incident["id"],
            bug_matches
        )

        create_workitem_links(
            session,
            incident["id"],
            workitem_matches
        )

        create_incident_links(
            session,
            incident["id"],
            incident_matches
        )

print()
print("Done.")