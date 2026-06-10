# Centralized Cypher queries for all agents
# Schema: LIMS 002 — property names and relationship types updated

WI_CONSTRUCTOR_QUERY = """
MATCH (ds:DocumentSection)
WHERE ds.content CONTAINS $search_text OR ds.title CONTAINS $search_text
OPTIONAL MATCH (doc:Document)-[:CONTAINS]->(ds)
RETURN DISTINCT ds.title AS heading, ds.content AS content, doc.title AS doc_name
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
RETURN DISTINCT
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
RETURN DISTINCT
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
RETURN DISTINCT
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
RETURN DISTINCT
    wi.acceptance_criteria AS acceptance_criteria,
    wi.title AS wi_title,
    cls.name AS class_name,
    m.name AS method_name,
    m.signature AS method_signature,
    ut.name AS test_name
LIMIT 30
"""

DOCUMENTOR_QUERY = """
MATCH (iter:Iteration {name: $iteration_name})-[:CONTAINS]->(wi:WorkItem)
OPTIONAL MATCH (wi)-[:REFERENCES]->(ds:DocumentSection)
OPTIONAL MATCH (doc:Document)-[:CONTAINS]->(ds)
RETURN DISTINCT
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
MATCH (iter:Iteration {name: $iteration_name})

// Work items in the iteration
CALL {
    WITH iter
    OPTIONAL MATCH (iter)-[:CONTAINS]->(wi:WorkItem)
    RETURN collect(DISTINCT {
        id: wi.work_item_id,
        title: wi.title,
        type: wi.work_item_type,
        state: wi.state,
        priority: wi.priority
    }) AS work_items
}

// Files modified by commits on PRs of those work items
CALL {
    WITH iter
    OPTIONAL MATCH (iter)-[:CONTAINS]->(wi:WorkItem)
        -[:ASSOCIATED_WITH]->(pr:PullRequest)
        -[:CONTAINS]->(c:Commit)
        -[:MODIFIES]->(f:File)
    RETURN collect(DISTINCT {
        path: f.path,
        name: f.name,
        pr_id: pr.pr_id,
        pr_title: pr.title,
        commit: c.commit_id,
        commit_message: c.message
    }) AS files
}

// Pipelines triggered by the changed files (Folder -> Pipeline)
CALL {
    WITH iter
    OPTIONAL MATCH (iter)-[:CONTAINS]->(:WorkItem)
        -[:ASSOCIATED_WITH]->(:PullRequest)
        -[:CONTAINS]->(:Commit)
        -[:MODIFIES]->(f:File)
        <-[:CONTAINS]-(folder:Folder)-[:BUILDS]->(p:Pipeline)
    RETURN collect(DISTINCT {
        pipeline_id: p.pipeline_id,
        name: p.name,
        yaml_path: p.yaml_path,
        url: p.url,
        source: 'triggered-by-changes'
    }) AS triggered_pipelines
}

// Release that will be created from this iteration (and adjacent releases)
CALL {
    WITH iter
    OPTIONAL MATCH (rel:Release)-[:CREATED_FROM]->(iter)
    OPTIONAL MATCH (prev:Release)-[:NEXT_RELEASE]->(rel)
    OPTIONAL MATCH (rel)-[:NEXT_RELEASE]->(next:Release)
    RETURN
        rel.release_id AS release_id,
        rel.name AS release_name,
        rel.release_number AS release_number,
        rel.created_date AS release_date,
        prev.name AS previous_release,
        next.name AS next_release
}

// Artifacts included in the release
CALL {
    WITH iter
    OPTIONAL MATCH (rel:Release)-[:CREATED_FROM]->(iter)
    OPTIONAL MATCH (rel)-[:INCLUDES]->(a:Artifact)
    OPTIONAL MATCH (producer:Pipeline)-[:PRODUCED]->(a)
    RETURN collect(DISTINCT {
        id: a.artifact_id,
        name: a.name,
        version: a.version,
        type: a.artifact_type,
        url: a.url,
        produced_by: producer.name
    }) AS artifacts
}

// Pipelines explicitly attached to the release
CALL {
    WITH iter
    OPTIONAL MATCH (rel:Release)-[:CREATED_FROM]->(iter)
    OPTIONAL MATCH (rel)-[:DEPLOYED_BY]->(rp:Pipeline)
    RETURN collect(DISTINCT {
        pipeline_id: rp.pipeline_id,
        name: rp.name,
        yaml_path: rp.yaml_path,
        url: rp.url,
        source: 'release-deploys'
    }) AS release_pipelines
}

RETURN
    iter.name AS iteration_name,
    iter.iteration_id AS iteration_id,
    work_items,
    files,
    triggered_pipelines,
    release_pipelines,
    release_id,
    release_name,
    release_number,
    release_date,
    previous_release,
    next_release,
    artifacts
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

// Environment is modelled as a relationship in the seed, not a property.
OPTIONAL MATCH (inc)-[:RAISED_IN]->(env_inc:Environment)

// Highest-similarity related WorkItem (edge produced by the incident embedder).
CALL {
    WITH inc
    OPTIONAL MATCH (inc)-[sim_wi:SIMILAR_TO]->(w:WorkItem)
    RETURN w AS related_wi
    ORDER BY sim_wi.similarity IS NULL, sim_wi.similarity DESC
    LIMIT 1
}

// Methods that implement the related WorkItem (seed creates IMPLEMENTED_BY shortcut).
OPTIONAL MATCH (related_wi)-[:IMPLEMENTED_BY]->(m:Method)

// Flow metrics for those methods. Seed uses (Method)-[:PART_OF]->(Flow); no MONTHLY rows.
OPTIONAL MATCH (m)-[:PART_OF]->(flow:Flow)
OPTIONAL MATCH (flow)-[:HAS_METRIC]->(fm:FlowMetric)-[:OBSERVED_IN]->(env:Environment)
WITH inc, env_inc, related_wi, m, flow, fm, env
ORDER BY fm.period_start DESC
WITH inc, env_inc, related_wi,
     collect(DISTINCT m.name) AS related_methods,
     collect(DISTINCT {flow: flow.name, fragility: fm.fragility_score, risk: fm.risk_score, env: env.name})[..5] AS flow_metrics

// Embedding-driven similar past incidents (sorted by similarity).
OPTIONAL MATCH (inc)-[sim_inc:SIMILAR_TO]->(other:Incident)
WHERE other.incident_id <> inc.incident_id
WITH inc, env_inc, related_wi, related_methods, flow_metrics, other, sim_inc
ORDER BY sim_inc.similarity IS NULL, sim_inc.similarity DESC
WITH inc, env_inc, related_wi, related_methods, flow_metrics,
     collect(DISTINCT {id: other.incident_id, title: other.title, root_cause: other.root_cause, resolution: other.resolution})[..3] AS similar_incidents

// Related documentation sections (via incident embedding).
CALL {
    WITH inc
    OPTIONAL MATCH (inc)-[sim_ds:SIMILAR_TO]->(ds:DocumentSection)
    OPTIONAL MATCH (doc:Document)-[:CONTAINS]->(ds)
    WITH ds, doc, sim_ds
    ORDER BY sim_ds.similarity IS NULL, sim_ds.similarity DESC
    RETURN collect(DISTINCT {document_id: doc.document_id, document_title: doc.title, section_id: ds.section_id, section_title: ds.title, similarity: sim_ds.similarity})[..5] AS related_documents
}

// Related historical bugs (via incident embedding).
CALL {
    WITH inc
    OPTIONAL MATCH (inc)-[sim_bug:SIMILAR_TO]->(bug:Bug)
    WITH bug, sim_bug
    ORDER BY sim_bug.similarity IS NULL, sim_bug.similarity DESC
    RETURN collect(DISTINCT {bug_id: bug.bug_id, title: bug.title, severity: bug.severity, status: bug.status, root_cause: bug.root_cause, similarity: sim_bug.similarity})[..3] AS related_bugs
}

// Additional related work items (beyond the top-1 selected above).
CALL {
    WITH inc
    OPTIONAL MATCH (inc)-[sim_wi2:SIMILAR_TO]->(wi2:WorkItem)
    WITH wi2, sim_wi2
    ORDER BY sim_wi2.similarity IS NULL, sim_wi2.similarity DESC
    RETURN collect(DISTINCT {work_item_id: wi2.work_item_id, title: wi2.title, type: wi2.type, status: wi2.status, similarity: sim_wi2.similarity})[..3] AS related_work_items
}

RETURN
    inc.title AS incident_title,
    inc.description AS incident_description,
    inc.severity AS incident_severity,
    inc.status AS incident_status,
    coalesce(env_inc.name, inc.environment_id) AS incident_environment,
    related_wi.title AS related_wi_title,
    related_wi.work_item_id AS related_wi_id,
    related_methods,
    flow_metrics,
    similar_incidents,
    related_documents,
    related_bugs,
    related_work_items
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
RETURN DISTINCT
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
