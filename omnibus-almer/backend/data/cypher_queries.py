# Centralized Cypher queries for all agents
# Schema: LIMS 002 — property names and relationship types updated

WI_CONSTRUCTOR_QUERY = """
MATCH (ds:DocumentSection)
WHERE ds.content CONTAINS $search_text OR ds.title CONTAINS $search_text
OPTIONAL MATCH (doc:Document)-[:CONTAINS]->(ds)
RETURN ds.title AS heading, ds.content AS content, doc.title AS doc_name
LIMIT 10
"""

PROMPT_ENGINEER_QUERY = """
MATCH (wi:WorkItem {work_item_id: $work_item_id})
OPTIONAL MATCH (wi)-[:REFERENCES]->(ds:DocumentSection)
OPTIONAL MATCH (doc:Document)-[:CONTAINS]->(ds)
OPTIONAL MATCH (wi)-[:ASSOCIATED_WITH]->(pr:PullRequest)
    -[:CONTAINS]->(c:Commit)
    -[:MODIFIES]->(f:File)
    -[:CONTAINS]->(cls:Class)
    -[:CONTAINS]->(m:Method)
OPTIONAL MATCH (ut:UnitTest)-[:TESTS]->(m)
OPTIONAL MATCH (bug:Bug)-[:ASSOCIATED_WITH]->(bpr:PullRequest)
    -[:CONTAINS]->(bc:Commit)
    -[:MODIFIES]->(m)
RETURN
    wi.title AS wi_title,
    wi.description AS wi_description,
    wi.acceptance_criteria AS wi_ac,
    ds.title AS doc_heading,
    ds.content AS doc_content,
    doc.title AS doc_name,
    f.path AS file_path,
    cls.name AS class_name,
    m.name AS method_name,
    m.signature AS method_signature,
    ut.name AS test_name,
    m.name AS tested_method,
    bug.title AS bug_title,
    bug.bug_id AS bug_id,
    bug.root_cause AS bug_root_cause
LIMIT 50
"""

FUNCTIONAL_REVIEWER_QUERY = """
MATCH (wi:WorkItem {work_item_id: $work_item_id})
OPTIONAL MATCH (wi)-[:ASSOCIATED_WITH]->(pr:PullRequest {pr_id: $pr_id})
    -[:CONTAINS]->(c:Commit)
    -[:MODIFIES]->(f:File)
    -[:CONTAINS]->(cls:Class)
    -[:CONTAINS]->(m:Method)
OPTIONAL MATCH (ut:UnitTest)-[:TESTS]->(m)
RETURN
    wi.acceptance_criteria AS acceptance_criteria,
    wi.title AS wi_title,
    cls.name AS class_name,
    m.name AS method_name,
    f.path AS file_path,
    ut.name AS test_name,
    m.name AS tested_method
LIMIT 30
"""

SECURITY_REVIEWER_QUERY = """
MATCH (pr:PullRequest {pr_id: $pr_id})
    -[:CONTAINS]->(c:Commit)
    -[:MODIFIES]->(f:File)
    -[:CONTAINS]->(cls:Class)
    -[:CONTAINS]->(m:Method)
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
MATCH (wi:WorkItem {work_item_id: $work_item_id})
OPTIONAL MATCH (wi)-[:ASSOCIATED_WITH]->(pr:PullRequest)
    -[:CONTAINS]->(c:Commit)
    -[:MODIFIES]->(f:File)
    -[:CONTAINS]->(cls:Class)
    -[:CONTAINS]->(m:Method)
OPTIONAL MATCH (ut:UnitTest)-[:TESTS]->(m)
RETURN
    wi.acceptance_criteria AS acceptance_criteria,
    wi.title AS wi_title,
    cls.name AS class_name,
    m.name AS method_name,
    m.signature AS method_signature,
    ut.name AS test_name,
    ut.name AS test_file
LIMIT 30
"""

DOCUMENTOR_QUERY = """
MATCH (iter:Iteration {name: $iteration_name})-[:CONTAINS]->(wi:WorkItem)
OPTIONAL MATCH (wi)-[:REFERENCES]->(ds:DocumentSection)
OPTIONAL MATCH (doc:Document)-[:CONTAINS]->(ds)
RETURN
    wi.title AS wi_title,
    wi.work_item_type AS wi_type,
    wi.state AS wi_state,
    wi.description AS wi_description,
    ds.title AS doc_heading,
    doc.title AS doc_name
ORDER BY wi.work_item_type
LIMIT 50
"""

RELEASE_PLANNER_QUERY = """
MATCH (iter:Iteration {name: $iteration_name})-[:CONTAINS]->(wi:WorkItem)
MATCH (wi)-[:ASSOCIATED_WITH]->(pr:PullRequest)
    -[:CONTAINS]->(c:Commit)
    -[:MODIFIES]->(f:File)
OPTIONAL MATCH (rel:Release)-[:CREATED_FROM]->(iter)
OPTIONAL MATCH (rel)-[:DEPLOYED_BY]->(p:Pipeline)
RETURN DISTINCT
    f.path AS file_path,
    f.name AS file_name,
    c.commit_id AS commit_hash,
    c.message AS commit_message,
    p.name AS pipeline_name,
    rel.name AS release_name
LIMIT 30
"""

LOG_ANALYZER_QUERY = """
MATCH (f:Flow)-[:HAS_METRIC]->(fm:FlowMetric)-[:OBSERVED_IN]->(env:Environment)
WHERE fm.period_type = 'MONTHLY'
WITH f, env, fm ORDER BY fm.period_start DESC
WITH f, env, collect(fm)[0] AS latest
OPTIONAL MATCH (f)-[:HAS_METRIC]->(fm2:FlowMetric)-[:HAS_EXCEPTION]->(exc:ExceptionType)
WHERE fm2.period_type = 'MONTHLY'
RETURN
    f.name AS flow_id,
    f.flow_signature AS path_sequence,
    latest.total_calls AS total_calls,
    latest.exception_count AS exception_count,
    latest.fragility_score AS fragility_score,
    latest.criticality_score AS criticality_score,
    latest.risk_score AS risk_score,
    env.name AS environment,
    collect(DISTINCT exc.exception_name) AS exception_types
ORDER BY latest.fragility_score DESC
LIMIT $limit
"""

REGRESSION_PLANNER_QUERY = """
MATCH (wi:WorkItem {work_item_id: $work_item_id})
OPTIONAL MATCH (wi)-[:ASSOCIATED_WITH]->(pr:PullRequest)
    -[:CONTAINS]->(c:Commit)
    -[:MODIFIES]->(f:File)
    -[:CONTAINS]->(cls:Class)
    -[:CONTAINS]->(m:Method)
WITH wi, collect(DISTINCT m) AS changed_methods, collect(DISTINCT {pr: pr.pr_id, commit: c.commit_id, file: f.path, class: cls.name, method: m.name}) AS change_details

// Direct impact: methods that call or are called by changed methods
UNWIND changed_methods AS cm
OPTIONAL MATCH (caller:Method)-[:CALLS]->(cm)
OPTIONAL MATCH (cm)-[:CALLS]->(callee:Method)
WITH wi, changed_methods, change_details,
     collect(DISTINCT caller) + collect(DISTINCT callee) AS impacted_raw

// Flatten and deduplicate
UNWIND impacted_raw AS imp
WITH wi, changed_methods, change_details, collect(DISTINCT imp) AS direct_impact

// Database impact: tables accessed by changed methods, then other methods accessing same tables
UNWIND changed_methods AS cm2
OPTIONAL MATCH (cm2)-[:ACCESSES]->(dt:DbTable)
OPTIONAL MATCH (other:Method)-[:ACCESSES]->(dt)
WHERE NOT other IN changed_methods
WITH wi, changed_methods, change_details, direct_impact, collect(DISTINCT other) AS db_impact, collect(DISTINCT dt.name) AS shared_tables

// Combine all impacted methods
WITH wi, change_details, shared_tables,
     [m IN changed_methods | m.name] AS changed_names,
     [m IN direct_impact | m.name] AS direct_names,
     [m IN db_impact | m.name] AS db_names,
     changed_methods + direct_impact + db_impact AS all_impacted

// Find test cases linked to impacted work items
UNWIND all_impacted AS aim
OPTIONAL MATCH (aim)<-[:MODIFIES]-(ic:Commit)<-[:CONTAINS]-(ipr:PullRequest)<-[:ASSOCIATED_WITH]-(hwi:WorkItem)
OPTIONAL MATCH (hwi)-[:ASSOCIATED_WITH]->(ts:TestSuite)-[:CONTAINS]->(tc:TestCase)
OPTIONAL MATCH (ut:UnitTest)-[:TESTS]->(aim)
RETURN DISTINCT
    change_details,
    changed_names,
    direct_names,
    db_names,
    shared_tables,
    hwi.title AS impacted_wi_title,
    hwi.work_item_id AS impacted_wi_id,
    tc.name AS test_case_name,
    tc.test_case_id AS test_case_id,
    ts.name AS test_suite_name,
    ut.name AS unit_test_name
LIMIT 50
"""

SUPPORT_AGENT_QUERY = """
MATCH (inc:Incident {incident_id: $incident_id})
OPTIONAL MATCH (inc)-[:ASSOCIATED_WITH]->(wi:WorkItem)
OPTIONAL MATCH (wi)-[:ASSOCIATED_WITH]->(pr:PullRequest)
    -[:CONTAINS]->(c:Commit)
    -[:MODIFIES]->(f:File)
    -[:CONTAINS]->(cls:Class)
    -[:CONTAINS]->(m:Method)
OPTIONAL MATCH (m)<-[:CONTAINS]-(flow_cls:Class)<-[:CONTAINS]-(flow_f:File)
OPTIONAL MATCH (flow:Flow)-[:STARTS_WITH|CONTAINS*1..3]->(m)
OPTIONAL MATCH (flow)-[:HAS_METRIC]->(fm:FlowMetric)-[:OBSERVED_IN]->(env:Environment)
WHERE fm.period_type = 'MONTHLY'
WITH inc, wi, m, flow, fm, env
ORDER BY fm.period_start DESC
WITH inc, wi, collect(DISTINCT m.name) AS related_methods,
     collect(DISTINCT {flow: flow.name, fragility: fm.fragility_score, risk: fm.risk_score, env: env.name})[..5] AS flow_metrics
OPTIONAL MATCH (similar:Incident)
WHERE similar.incident_id <> inc.incident_id
  AND (similar.title CONTAINS inc.title OR inc.title CONTAINS similar.title)
RETURN
    inc.title AS incident_title,
    inc.description AS incident_description,
    inc.severity AS incident_severity,
    inc.status AS incident_status,
    inc.environment AS incident_environment,
    wi.title AS related_wi_title,
    wi.work_item_id AS related_wi_id,
    related_methods,
    flow_metrics,
    collect(DISTINCT {id: similar.incident_id, title: similar.title, root_cause: similar.root_cause, resolution: similar.resolution})[..3] AS similar_incidents
LIMIT 1
"""

DEPLOYMENT_PLANNER_QUERY = """
MATCH (env:Environment {name: $environment_name})
OPTIONAL MATCH (env)<-[:DEPLOYED_TO]-(current_rel:Release)
OPTIONAL MATCH (latest_rel:Release)
WHERE NOT (latest_rel)-[:NEXT_RELEASE]->(:Release)
WITH env, current_rel, latest_rel

// Find releases between current and latest
OPTIONAL MATCH path = (current_rel)-[:NEXT_RELEASE*1..10]->(latest_rel)
WITH env, current_rel, latest_rel, 
     CASE WHEN path IS NOT NULL THEN [n IN nodes(path) | n] ELSE [latest_rel] END AS release_chain

UNWIND release_chain AS rel
OPTIONAL MATCH (rel)-[:INCLUDES]->(wi:WorkItem)
OPTIONAL MATCH (rel)-[:DEPLOYED_BY]->(p:Pipeline)-[:PRODUCED]->(a:Artifact)
OPTIONAL MATCH (rel)-[:AFFECTS]->(flow:Flow)
RETURN DISTINCT
    env.name AS environment,
    current_rel.name AS current_release,
    latest_rel.name AS target_release,
    rel.name AS release_name,
    rel.release_date AS release_date,
    wi.title AS work_item_title,
    wi.work_item_id AS work_item_id,
    p.name AS pipeline_name,
    a.name AS artifact_name,
    a.version AS artifact_version,
    flow.name AS affected_flow
ORDER BY rel.release_date
LIMIT 50
"""

# Graph exploration queries
GRAPH_STATS_QUERY = """
MATCH (n)
RETURN labels(n)[0] AS label, count(*) AS count
ORDER BY count DESC
"""

TRACEABILITY_QUERY = """
MATCH (wi:WorkItem {work_item_id: $work_item_id})
OPTIONAL MATCH (wi)-[:ASSOCIATED_WITH]->(pr:PullRequest)
    -[:CONTAINS]->(c:Commit)
    -[:MODIFIES]->(f:File)
    -[:CONTAINS]->(cls:Class)
    -[:CONTAINS]->(m:Method)
OPTIONAL MATCH (ut:UnitTest)-[:TESTS]->(m)
OPTIONAL MATCH (m)-[:HAS_FINDING]->(sf:SecurityFinding)
OPTIONAL MATCH (wi)-[:REFERENCES]->(ds:DocumentSection)
RETURN
    wi.title AS wi_title, wi.work_item_id AS wi_id,
    pr.title AS pr_title, pr.pr_id AS pr_id,
    c.commit_id AS commit_hash, c.message AS commit_message,
    f.path AS file_path,
    cls.name AS class_name,
    m.name AS method_name,
    ut.name AS test_name,
    sf.rule_id AS security_finding,
    ds.title AS doc_section
LIMIT 20
"""
