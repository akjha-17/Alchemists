import os

os.environ["REQUESTS_CA_BUNDLE"] = r"C:\repos\elimschat.ai-poc\llm_backend\.dev_assets\zscaler-root.pem"
os.environ["SSL_CERT_FILE"] = r"C:\repos\elimschat.ai-poc\llm_backend\.dev_assets\zscaler-root.pem"

from sentence_transformers import SentenceTransformer
from neo4j import GraphDatabase

URI = "bolt://localhost:7687"
USER = "neo4j"
PASSWORD = "omnibus-oracle-2026"

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

driver = GraphDatabase.driver(
    URI,
    auth=(USER, PASSWORD)
)

with driver.session() as session:

    results = session.run(
        """
        MATCH (s:DocumentSection)
        RETURN
            s.section_id AS section_id,
            s.title AS title,
            s.content AS content
        ORDER BY s.section_id
        """
    )

    for row in results:

        text = f"""
        {row['title']}

        {row['content']}
        """

        embedding = model.encode(text).tolist()

        session.run(
            """
            MATCH (s:DocumentSection {
                section_id:$section_id
            })

            SET s.embedding_vector = $embedding
            """,
            section_id=row["section_id"],
            embedding=embedding
        )

print("Done Docs")

with driver.session() as session:

    results = session.run(
        """
        MATCH (w:WorkItem)
        RETURN
            w.work_item_id AS work_item_id,
            w.title AS title,
            w.description AS description,
            w.acceptance_criteria AS acceptance_criteria
        ORDER BY w.work_item_id
        """
    )

    for row in results:

        text = f"""
        {row['title']}

        {row['description']}

        {row['acceptance_criteria']}
        """

        embedding = model.encode(text).tolist()

        session.run(
            """
            MATCH (w:WorkItem {
                work_item_id:$work_item_id
            })

            SET w.embedding_vector = $embedding
            """,
            work_item_id=row["work_item_id"],
            embedding=embedding
        )

print("Done WorkItems")

with driver.session() as session:

    results = session.run(
        """
        MATCH (b:Bug)
        RETURN
            b.bug_id AS bug_id,
            b.title AS title,
            b.description AS description,
            b.root_cause AS root_cause,
            b.resolution AS resolution
        ORDER BY b.bug_id
        """
    )

    for row in results:

        text = f"""
        {row['title']}

        {row['description']}

        {row['root_cause']}

        {row['resolution']}
        """

        embedding = model.encode(text).tolist()

        session.run(
            """
            MATCH (b:Bug {
                bug_id:$bug_id
            })

            SET b.embedding_vector = $embedding
            """,
            bug_id=row["bug_id"],
            embedding=embedding
        )

print("Done Bugs")

with driver.session() as session:

    results = session.run(
        """
        MATCH (i:Incident)
        RETURN
            i.incident_id AS incident_id,
            i.title AS title,
            i.description AS description,
            i.workaround AS workaround,
            i.root_cause AS root_cause,
            i.resolution AS resolution
        ORDER BY i.incident_id
        """
    )

    for row in results:

        text = f"""
        {row['title']}

        {row['description']}

        {row['workaround']}

        {row['root_cause']}

        {row['resolution']}
        """

        embedding = model.encode(text).tolist()

        session.run(
            """
            MATCH (i:Incident {
                incident_id:$incident_id
            })

            SET i.embedding_vector = $embedding
            """,
            incident_id=row["incident_id"],
            embedding=embedding
        )

print("Done Incidents")