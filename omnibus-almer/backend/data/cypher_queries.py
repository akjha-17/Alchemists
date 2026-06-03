# Centralized Cypher queries for all agents

WI_CONSTRUCTOR_QUERY = """
MATCH (ds:DocumentSection)
WHERE ds.content CONTAINS $search_text OR ds.heading CONTAINS $search_text
RETURN ds.heading AS heading, ds.content AS content, ds.doc_name AS doc_name
LIMIT 10
"""

PROMPT_ENGINEER_QUERY = """
MATCH (wi:WorkItem {id: $work_item_id})
OPTIONAL MATCH (wi)-[:IMPLEMENTS]->(ds:DocumentSection)
OPTIONAL MATCH (wi)-[:LINKED_TO]->(pr:PullRequest)-[:CONTAINS_COMMIT]->(c:Commit)-[:CHANGED_FILE]->(f:File)-[:CONTAINS]->(cls:Class)-[:CONTAINS]->(m:Method)
OPTIONAL MATCH (m)-[:TESTED_BY]->(ut:UnitTest)
OPTIONAL MATCH (m)<-[:CHANGED_FILE]-(c2:Commit)<-[:CONTAINS_COMMIT]-(pr2:PullRequest)<-[:LINKED_TO]-(bug:Bug)
RETURN
    wi.title AS wi_title,
    wi.description AS wi_description,
    wi.acceptanceCriteria AS wi_ac,
    ds.heading AS doc_heading,
    ds.content AS doc_content,
    f.path AS file_path,
    cls.name AS class_name,
    m.name AS method_name,
    m.signature AS method_signature,
    ut.name AS test_name,
    m.name AS tested_method,
    bug.title AS bug_title,
    bug.id AS bug_id,
    bug.rootCause AS bug_root_cause
LIMIT 50
"""

FUNCTIONAL_REVIEWER_QUERY = """
MATCH (wi:WorkItem {id: $work_item_id})
OPTIONAL MATCH (wi)-[:LINKED_TO]->(pr:PullRequest {id: $pr_id})-[:CONTAINS_COMMIT]->(c:Commit)-[:CHANGED_FILE]->(f:File)-[:CONTAINS]->(cls:Class)-[:CONTAINS]->(m:Method)
OPTIONAL MATCH (m)-[:TESTED_BY]->(ut:UnitTest)
RETURN
    wi.acceptanceCriteria AS acceptance_criteria,
    wi.title AS wi_title,
    cls.name AS class_name,
    m.name AS method_name,
    f.path AS file_path,
    ut.name AS test_name,
    m.name AS tested_method
LIMIT 30
"""

SECURITY_REVIEWER_QUERY = """
MATCH (pr:PullRequest {id: $pr_id})-[:CONTAINS_COMMIT]->(c:Commit)-[:CHANGED_FILE]->(f:File)-[:CONTAINS]->(cls:Class)-[:CONTAINS]->(m:Method)
OPTIONAL MATCH (m)-[:HAS_FINDING]->(sf:SecurityFinding)
RETURN
    m.name AS method_name,
    cls.name AS class_name,
    f.path AS file_path,
    sf.rule_id AS finding_rule,
    sf.severity AS finding_severity,
    sf.line_number AS line_number,
    sf.status AS finding_status,
    sf.source AS finding_source
LIMIT 30
"""

TEST_CASE_CONSTRUCTOR_QUERY = """
MATCH (wi:WorkItem {id: $work_item_id})
OPTIONAL MATCH (wi)-[:LINKED_TO]->(pr:PullRequest)-[:CONTAINS_COMMIT]->(c:Commit)-[:CHANGED_FILE]->(f:File)-[:CONTAINS]->(cls:Class)-[:CONTAINS]->(m:Method)
OPTIONAL MATCH (m)-[:TESTED_BY]->(ut:UnitTest)
RETURN
    wi.acceptanceCriteria AS acceptance_criteria,
    wi.title AS wi_title,
    cls.name AS class_name,
    m.name AS method_name,
    m.signature AS method_signature,
    ut.name AS test_name,
    ut.file AS test_file
LIMIT 30
"""

DOCUMENTOR_QUERY = """
MATCH (wi:WorkItem)-[:BELONGS_TO]->(iter:Iteration {name: $iteration_name})
OPTIONAL MATCH (wi)-[:IMPLEMENTS]->(ds:DocumentSection)
RETURN
    wi.title AS wi_title,
    wi.workItemType AS wi_type,
    wi.state AS wi_state,
    wi.description AS wi_description,
    ds.heading AS doc_heading,
    ds.doc_name AS doc_name
ORDER BY wi.workItemType
LIMIT 50
"""

RELEASE_PLANNER_QUERY = """
MATCH (wi:WorkItem)-[:BELONGS_TO]->(iter:Iteration {name: $iteration_name})
MATCH (wi)-[:LINKED_TO]->(pr:PullRequest)-[:CONTAINS_COMMIT]->(c:Commit)-[:CHANGED_FILE]->(f:File)
OPTIONAL MATCH (p:Pipeline)
RETURN DISTINCT
    f.path AS file_path,
    f.name AS file_name,
    c.hash AS commit_hash,
    c.message AS commit_message,
    p.name AS pipeline_name,
    p.environment AS environment
LIMIT 30
"""

LOG_ANALYZER_QUERY = """
MATCH (f:Flow)
OPTIONAL MATCH (f)-[:HAS_METRIC]->(fm:FlowMetric)
OPTIONAL MATCH (inc:Incident)-[:TRACED_TO]->(f)
RETURN
    f.flow_id AS flow_id,
    f.path_sequence AS path_sequence,
    f.total_calls AS total_calls,
    f.exception_count AS exception_count,
    f.fragility_score AS fragility_score,
    inc.title AS incident_title,
    inc.severity AS incident_severity
ORDER BY f.fragility_score DESC
LIMIT $limit
"""

# Graph exploration queries
GRAPH_STATS_QUERY = """
MATCH (n)
RETURN labels(n)[0] AS label, count(*) AS count
ORDER BY count DESC
"""

TRACEABILITY_QUERY = """
MATCH path = (wi:WorkItem {id: $work_item_id})-[:LINKED_TO]->(pr:PullRequest)-[:CONTAINS_COMMIT]->(c:Commit)-[:CHANGED_FILE]->(f:File)-[:CONTAINS]->(cls:Class)-[:CONTAINS]->(m:Method)
OPTIONAL MATCH (m)-[:TESTED_BY]->(ut:UnitTest)
OPTIONAL MATCH (m)-[:HAS_FINDING]->(sf:SecurityFinding)
OPTIONAL MATCH (wi)-[:IMPLEMENTS]->(ds:DocumentSection)
RETURN
    wi.title AS wi_title, wi.id AS wi_id,
    pr.title AS pr_title, pr.id AS pr_id,
    c.hash AS commit_hash, c.message AS commit_message,
    f.path AS file_path,
    cls.name AS class_name,
    m.name AS method_name,
    ut.name AS test_name,
    sf.rule_id AS security_finding,
    ds.heading AS doc_section
LIMIT 20
"""
