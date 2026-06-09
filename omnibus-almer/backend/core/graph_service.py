from neo4j import GraphDatabase
from neo4j.time import DateTime as Neo4jDateTime, Date as Neo4jDate, Duration as Neo4jDuration
from config import settings
from typing import Any
import logging

logger = logging.getLogger(__name__)

# Demo data returned when Neo4j is not available
DEMO_GRAPH_STATS = {
    "nodes": [
        {"label": "WorkItem", "count": 13},
        {"label": "Bug", "count": 8},
        {"label": "Document", "count": 6},
        {"label": "DocumentSection", "count": 37},
        {"label": "Repository", "count": 1},
        {"label": "Folder", "count": 10},
        {"label": "File", "count": 21},
        {"label": "Class", "count": 20},
        {"label": "Method", "count": 41},
        {"label": "UnitTest", "count": 13},
        {"label": "TestCase", "count": 18},
        {"label": "TestSuite", "count": 3},
        {"label": "PullRequest", "count": 21},
        {"label": "Commit", "count": 21},
        {"label": "DbTable", "count": 8},
        {"label": "Pipeline", "count": 4},
        {"label": "Artifact", "count": 6},
        {"label": "Release", "count": 3},
        {"label": "Environment", "count": 2},
        {"label": "Iteration", "count": 3},
        {"label": "Flow", "count": 12},
        {"label": "FlowMetric", "count": 250},
        {"label": "ExceptionType", "count": 5},
        {"label": "Incident", "count": 4},
    ],
    "relationships": [
        {"type": "CONTAINS", "count": 120},
        {"type": "ASSOCIATED_WITH", "count": 21},
        {"type": "REFERENCES", "count": 35},
        {"type": "MODIFIES", "count": 80},
        {"type": "CALLS", "count": 25},
        {"type": "TESTS", "count": 13},
        {"type": "PART_OF", "count": 41},
        {"type": "HAS_METRIC", "count": 250},
        {"type": "OBSERVED_IN", "count": 250},
        {"type": "RAISED_IN", "count": 4},
        {"type": "IMPLEMENTED_BY", "count": 60},
        {"type": "ACCESSES", "count": 20},
        {"type": "HAS_EXCEPTION", "count": 30},
        {"type": "AFFECTS", "count": 15},
    ],
}

DEMO_QUERY_RESULTS = {
    "work_items": [
        {"id": "WI-101", "title": "Register Sample", "type": "User Story", "state": "Done", "description": "Laboratory personnel must register biological samples with patient and collection details.", "acceptanceCriteria": "1. Unique accession number assigned\n2. Patient demographics captured\n3. Sample type validated\n4. Registration audit event created", "iteration": "Sprint 1 - Sample Management"},
        {"id": "WI-102", "title": "Validate Sample Metadata", "type": "User Story", "state": "Done", "description": "Sample metadata must be validated for completeness before proceeding.", "acceptanceCriteria": "1. Patient ID format validated\n2. Collection date required\n3. Duplicate detection\n4. Validation errors reported", "iteration": "Sprint 1 - Sample Management"},
        {"id": "WI-103", "title": "Assign Sample To Laboratory", "type": "User Story", "state": "Done", "description": "Assign samples to the appropriate laboratory department.", "acceptanceCriteria": "1. Department assigned based on test type\n2. Workload considered\n3. Assignment recorded", "iteration": "Sprint 1 - Sample Management"},
        {"id": "WI-104", "title": "Handle Registration Exceptions", "type": "User Story", "state": "Done", "description": "Handle samples that fail registration acceptance criteria.", "acceptanceCriteria": "1. Exception reason documented\n2. Stakeholders notified\n3. Disposition recorded", "iteration": "Sprint 1 - Sample Management"},
        {"id": "WI-105", "title": "Manage Test Orders", "type": "User Story", "state": "Done", "description": "Create and manage diagnostic test orders linked to samples.", "acceptanceCriteria": "1. Test order linked to sample\n2. Status tracked\n3. Order history maintained", "iteration": "Sprint 1 - Sample Management"},
        {"id": "WI-106", "title": "Enter Test Results", "type": "User Story", "state": "Done", "description": "Laboratory personnel enter results from instruments or manual procedures.", "acceptanceCriteria": "1. Result linked to test order\n2. Quantitative and qualitative results supported\n3. Entry audit trail created", "iteration": "Sprint 2 - Result Processing"},
        {"id": "WI-107", "title": "Validate Test Results", "type": "User Story", "state": "Done", "description": "Validate entered results for completeness and consistency.", "acceptanceCriteria": "1. Reference range check\n2. QC data reviewed\n3. Validation audit event created", "iteration": "Sprint 2 - Result Processing"},
        {"id": "WI-108", "title": "Approve Test Results", "type": "User Story", "state": "Done", "description": "Authorized personnel approve validated results for release.", "acceptanceCriteria": "1. RBAC enforced\n2. Approval timestamp recorded\n3. Approver identity captured", "iteration": "Sprint 2 - Result Processing"},
        {"id": "WI-109", "title": "Release Approved Results", "type": "User Story", "state": "Done", "description": "Release approved results to clinicians via EHR and notifications.", "acceptanceCriteria": "1. EHR publication confirmed\n2. Email notification sent\n3. Release audit event created", "iteration": "Sprint 2 - Result Processing"},
        {"id": "WI-110", "title": "Implement User Authentication", "type": "User Story", "state": "Done", "description": "Implement secure authentication with token issuance.", "acceptanceCriteria": "1. Credentials validated\n2. JWT token issued\n3. MFA enforced\n4. Authentication audited", "iteration": "Sprint 3 - Security & Governance"},
        {"id": "WI-111", "title": "Implement Role-Based Access Control", "type": "User Story", "state": "Done", "description": "Restrict access based on assigned roles.", "acceptanceCriteria": "1. Roles defined\n2. Authorization enforced on all endpoints\n3. Permission checks logged", "iteration": "Sprint 3 - Security & Governance"},
        {"id": "WI-112", "title": "Implement Multi-Factor Authentication", "type": "User Story", "state": "Done", "description": "MFA challenge required for sensitive operations.", "acceptanceCriteria": "1. Challenge generated\n2. Verification enforced\n3. Backup codes supported", "iteration": "Sprint 3 - Security & Governance"},
        {"id": "WI-113", "title": "Implement Audit Logging", "type": "User Story", "state": "Done", "description": "All significant business events must be recorded with full traceability.", "acceptanceCriteria": "1. Audit event created per action\n2. Actor and timestamp captured\n3. Audit records immutable", "iteration": "Sprint 3 - Security & Governance"},
    ],
    "pull_requests": [
        {"id": "PR-101", "title": "Register Sample", "status": "Completed", "work_item_id": "WI-101"},
        {"id": "PR-102", "title": "Validate Sample Metadata", "status": "Completed", "work_item_id": "WI-102"},
        {"id": "PR-108", "title": "Approve Test Results", "status": "Completed", "work_item_id": "WI-108"},
        {"id": "PR-110", "title": "Implement User Authentication", "status": "Completed", "work_item_id": "WI-110"},
        {"id": "PR-301", "title": "Fix Missing Result Validation Checks", "status": "Completed", "bug_id": "BUG-301"},
        {"id": "PR-302", "title": "Fix Unauthorized Result Approval", "status": "Completed", "bug_id": "BUG-302"},
    ],
    "flows": [
        {"flow_id": "AuthenticateUser-GenerateChallenge", "path_sequence": "AuthService.AuthenticateUser() | MFAService.GenerateChallenge()", "total_calls": 3014, "exception_count": 31, "fragility_score": 0.0103, "environment": "Production US"},
        {"flow_id": "ApproveResults-ApproveResultsService-AuthorizeUser", "path_sequence": "ResultController.ApproveResults() | ResultService.ApproveResultsService() | AuthorizationService.AuthorizeUser()", "total_calls": 2763, "exception_count": 23, "fragility_score": 0.0083, "environment": "Production US"},
        {"flow_id": "ValidateResults-ValidateResultsService-WriteAuditEvent-SaveAuditRecord", "path_sequence": "ResultController.ValidateResults() | ResultService.ValidateResultsService() | AuditService.WriteAuditEvent() | AuditRepository.SaveAuditRecord()", "total_calls": 2966, "exception_count": 21, "fragility_score": 0.0071, "environment": "Production US"},
        {"flow_id": "ReleaseResults-ReleaseResultsService-PublishReportToEhr-SendEmailNotification", "path_sequence": "ResultController.ReleaseResults() | ResultService.ReleaseResultsService() | EhrIntegrationService.PublishReportToEhr() | NotificationService.SendEmailNotification()", "total_calls": 5493, "exception_count": 3, "fragility_score": 0.0005, "environment": "Production US"},
        {"flow_id": "RegisterSample-RegisterSampleService-SaveSample", "path_sequence": "SampleController.RegisterSample() | SampleService.RegisterSampleService() | SampleRepository.SaveSample()", "total_calls": 4944, "exception_count": 1, "fragility_score": 0.0002, "environment": "Production US"},
    ],
    "iterations": [
        {"id": "ITER-001", "name": "Sprint 1 - Sample Management", "start_date": "2026-01-06", "end_date": "2026-01-19", "state": "Closed", "work_item_count": 5, "bug_count": 3},
        {"id": "ITER-002", "name": "Sprint 2 - Result Processing", "start_date": "2026-01-20", "end_date": "2026-02-02", "state": "Closed", "work_item_count": 4, "bug_count": 3},
        {"id": "ITER-003", "name": "Sprint 3 - Security & Governance", "start_date": "2026-02-03", "end_date": "2026-02-16", "state": "Closed", "work_item_count": 4, "bug_count": 2},
    ],
}

DEMO_QUERY_RESULTS = {
    "work_items": [
        {"id": "WI-101", "title": "Implement user authentication flow", "type": "UserStory", "state": "Active", "description": "As a user, I want to authenticate using email/password or OAuth2", "acceptanceCriteria": "1. Login with email/password\n2. OAuth2 supported\n3. Session persists 24h\n4. Lockout after 5 fails", "iteration": "Sprint 23.1"},
        {"id": "WI-102", "title": "Add OAuth2 provider integration", "type": "Task", "state": "Active", "description": "Integrate Google and GitHub OAuth2 providers", "acceptanceCriteria": None, "iteration": "Sprint 23.1"},
        {"id": "WI-103", "title": "Create session management service", "type": "Task", "state": "New", "description": "Build Redis-backed session management with TTL", "acceptanceCriteria": None, "iteration": "Sprint 23.1"},
        {"id": "WI-104", "title": "Implement password reset flow", "type": "UserStory", "state": "Active", "description": "As a user, I want to reset my password via email link", "acceptanceCriteria": "1. Request reset via email\n2. Token expires in 1h\n3. New password validation", "iteration": "Sprint 23.1"},
        {"id": "WI-105", "title": "Add MFA enrollment UI", "type": "UserStory", "state": "New", "description": "Users can enroll in multi-factor authentication", "acceptanceCriteria": "1. QR code for TOTP setup\n2. Backup codes generated\n3. SMS fallback option", "iteration": "Sprint 23.2"},
        {"id": "WI-106", "title": "Database schema migration for auth tables", "type": "Task", "state": "Closed", "description": "Create users, sessions, tokens tables", "acceptanceCriteria": None, "iteration": "Sprint 23.1"},
        {"id": "WI-107", "title": "API rate limiting implementation", "type": "UserStory", "state": "Active", "description": "Implement rate limiting to prevent brute force attacks", "acceptanceCriteria": "1. 5 req/min on login\n2. 100 req/min general\n3. IP-based tracking", "iteration": "Sprint 23.2"},
        {"id": "WI-108", "title": "Implement audit logging", "type": "Task", "state": "New", "description": "Log all authentication events for compliance", "acceptanceCriteria": None, "iteration": "Sprint 23.2"},
        {"id": "WI-109", "title": "Performance optimization for login endpoint", "type": "Bug", "state": "Active", "description": "Login P95 latency exceeds 500ms under load", "acceptanceCriteria": "1. P95 < 200ms\n2. No regression in security", "iteration": "Sprint 23.2"},
        {"id": "WI-110", "title": "Add RBAC permission checks", "type": "UserStory", "state": "New", "description": "Role-based access control for admin endpoints", "acceptanceCriteria": "1. Admin, Editor, Viewer roles\n2. Permission middleware\n3. Role assignment API", "iteration": "Sprint 23.3"},
        {"id": "WI-111", "title": "Implement token refresh mechanism", "type": "Task", "state": "Active", "description": "Silent token refresh using HttpOnly cookie", "acceptanceCriteria": None, "iteration": "Sprint 23.2"},
        {"id": "WI-112", "title": "Security headers middleware", "type": "Task", "state": "Closed", "description": "Add CSP, HSTS, X-Frame-Options headers", "acceptanceCriteria": None, "iteration": "Sprint 23.1"},
    ],
    "pull_requests": [
        {"id": "PR-201", "title": "feat: Add OAuth2 provider", "state": "Active", "author": "alice", "created": "2024-01-15"},
        {"id": "PR-202", "title": "fix: Session timeout handling", "state": "Completed", "author": "bob", "created": "2024-01-14"},
        {"id": "PR-203", "title": "feat: Password reset flow", "state": "Active", "author": "carol", "created": "2024-01-16"},
        {"id": "PR-204", "title": "refactor: Auth middleware", "state": "Completed", "author": "alice", "created": "2024-01-12"},
        {"id": "PR-205", "title": "feat: MFA enrollment", "state": "Active", "author": "dave", "created": "2024-01-17"},
        {"id": "PR-206", "title": "fix: Rate limiter race condition", "state": "Active", "author": "bob", "created": "2024-01-18"},
    ],
    "security_findings": [
        {"id": "SEC-001", "title": "SQL Injection in login query", "severity": "Critical", "status": "Open", "file": "auth/login_service.py", "line": 42},
        {"id": "SEC-002", "title": "Hardcoded secret in config", "severity": "High", "status": "Open", "file": "config/settings.py", "line": 15},
        {"id": "SEC-003", "title": "Missing CSRF token validation", "severity": "High", "status": "Resolved", "file": "middleware/csrf.py", "line": 28},
        {"id": "SEC-004", "title": "Insecure password hashing (MD5)", "severity": "Critical", "status": "Open", "file": "auth/password_utils.py", "line": 7},
        {"id": "SEC-005", "title": "Open redirect vulnerability", "severity": "Medium", "status": "Open", "file": "auth/callback_handler.py", "line": 33},
        {"id": "SEC-006", "title": "Verbose error messages in production", "severity": "Low", "status": "Open", "file": "middleware/error_handler.py", "line": 55},
    ],
    "flows": [
        {"flow_id": "auth-login", "path_sequence": "/api/auth/login → AuthService → UserDB → SessionStore", "total_calls": 15000, "exception_count": 315, "fragility_score": 0.82, "metrics": [
            {"time_window": "2024-01-18T08:00:00", "calls_in_window": 1200, "exceptions_in_window": 28},
            {"time_window": "2024-01-18T09:00:00", "calls_in_window": 1800, "exceptions_in_window": 42},
            {"time_window": "2024-01-18T10:00:00", "calls_in_window": 2100, "exceptions_in_window": 55},
            {"time_window": "2024-01-18T11:00:00", "calls_in_window": 1950, "exceptions_in_window": 38},
        ], "incidents": ["Login timeout spike during peak hours"]},
        {"flow_id": "auth-refresh", "path_sequence": "/api/auth/refresh → TokenService → Redis", "total_calls": 8500, "exception_count": 25, "fragility_score": 0.12, "metrics": [
            {"time_window": "2024-01-18T08:00:00", "calls_in_window": 700, "exceptions_in_window": 2},
            {"time_window": "2024-01-18T09:00:00", "calls_in_window": 900, "exceptions_in_window": 3},
            {"time_window": "2024-01-18T10:00:00", "calls_in_window": 1100, "exceptions_in_window": 2},
        ], "incidents": []},
        {"flow_id": "auth-mfa-verify", "path_sequence": "/api/auth/mfa/verify → MFAService → OTP_Provider → UserDB", "total_calls": 3200, "exception_count": 173, "fragility_score": 0.91, "metrics": [
            {"time_window": "2024-01-18T08:00:00", "calls_in_window": 250, "exceptions_in_window": 15},
            {"time_window": "2024-01-18T09:00:00", "calls_in_window": 380, "exceptions_in_window": 22},
            {"time_window": "2024-01-18T10:00:00", "calls_in_window": 420, "exceptions_in_window": 35},
            {"time_window": "2024-01-18T11:00:00", "calls_in_window": 350, "exceptions_in_window": 28},
        ], "incidents": ["MFA verification timeout — OTP provider degraded"]},
        {"flow_id": "auth-oauth-callback", "path_sequence": "/api/auth/oauth/callback → OAuthService → ExternalIDP → SessionStore", "total_calls": 2100, "exception_count": 101, "fragility_score": 0.74, "metrics": [
            {"time_window": "2024-01-18T08:00:00", "calls_in_window": 150, "exceptions_in_window": 8},
            {"time_window": "2024-01-18T09:00:00", "calls_in_window": 250, "exceptions_in_window": 15},
            {"time_window": "2024-01-18T10:00:00", "calls_in_window": 310, "exceptions_in_window": 18},
        ], "incidents": []},
        {"flow_id": "user-profile", "path_sequence": "/api/users/profile → UserService → UserDB → CacheLayer", "total_calls": 12000, "exception_count": 144, "fragility_score": 0.45, "metrics": [
            {"time_window": "2024-01-18T08:00:00", "calls_in_window": 900, "exceptions_in_window": 10},
            {"time_window": "2024-01-18T09:00:00", "calls_in_window": 1400, "exceptions_in_window": 18},
            {"time_window": "2024-01-18T10:00:00", "calls_in_window": 1600, "exceptions_in_window": 22},
        ], "incidents": []},
        {"flow_id": "password-reset", "path_sequence": "/api/auth/password/reset → PasswordService → EmailProvider → UserDB", "total_calls": 800, "exception_count": 26, "fragility_score": 0.65, "metrics": [
            {"time_window": "2024-01-18T08:00:00", "calls_in_window": 60, "exceptions_in_window": 2},
            {"time_window": "2024-01-18T09:00:00", "calls_in_window": 85, "exceptions_in_window": 4},
            {"time_window": "2024-01-18T10:00:00", "calls_in_window": 95, "exceptions_in_window": 5},
        ], "incidents": []},
        {"flow_id": "auth-logout", "path_sequence": "/api/auth/logout → SessionService → Redis", "total_calls": 4200, "exception_count": 4, "fragility_score": 0.05, "metrics": [], "incidents": []},
        {"flow_id": "admin-users", "path_sequence": "/api/admin/users → AdminService → UserDB → AuditLog", "total_calls": 500, "exception_count": 1, "fragility_score": 0.08, "metrics": [], "incidents": []},
    ],
    "iterations": [
        {"name": "Sprint 23.1", "start": "2024-01-01", "end": "2024-01-14", "state": "Completed"},
        {"name": "Sprint 23.2", "start": "2024-01-15", "end": "2024-01-28", "state": "Active"},
        {"name": "Sprint 23.3", "start": "2024-01-29", "end": "2024-02-11", "state": "Planned"},
    ],
}


class GraphService:
    def __init__(self):
        self._driver = None
        self._demo_mode = False
        try:
            self._driver = GraphDatabase.driver(
                settings.NEO4J_URI,
                auth=(settings.NEO4J_USER, settings.NEO4J_PASSWORD),
            )
            # Quick connectivity test
            self._driver.verify_connectivity()
            logger.info("Connected to Neo4j at %s", settings.NEO4J_URI)
        except Exception as e:
            logger.warning("Neo4j unavailable (%s) — running in DEMO mode with mock graph data", e)
            self._demo_mode = True

    def close(self):
        if self._driver:
            self._driver.close()

    def execute_query(self, query: str, params: dict[str, Any] = None) -> list[dict]:
        if self._demo_mode:
            return self._demo_query(query, params)
        with self._driver.session() as session:
            result = session.run(query, params or {})
            return [self._serialize_record(record.data()) for record in result]

    def execute_write(self, query: str, params: dict[str, Any] = None) -> list[dict]:
        if self._demo_mode:
            return [{"id": "demo-write-ok"}]
        with self._driver.session() as session:
            result = session.run(query, params or {})
            return [self._serialize_record(record.data()) for record in result]

    @staticmethod
    def _serialize_record(data: dict) -> dict:
        """Convert Neo4j temporal types to JSON-serializable strings."""
        for key, value in data.items():
            if isinstance(value, Neo4jDateTime):
                data[key] = value.isoformat()
            elif isinstance(value, Neo4jDate):
                data[key] = value.isoformat()
            elif isinstance(value, Neo4jDuration):
                data[key] = str(value)
            elif isinstance(value, list):
                data[key] = [
                    v.isoformat() if isinstance(v, (Neo4jDateTime, Neo4jDate)) else v
                    for v in value
                ]
            elif isinstance(value, dict):
                data[key] = GraphService._serialize_record(value)
        return data

    def get_graph_stats(self) -> dict:
        if self._demo_mode:
            return DEMO_GRAPH_STATS
        nodes = self.execute_query("MATCH (n) RETURN labels(n)[0] AS label, count(*) AS count")
        rels = self.execute_query(
            "MATCH ()-[r]->() RETURN type(r) AS type, count(*) AS count"
        )
        return {"nodes": nodes, "relationships": rels}

    def _demo_query(self, query: str, params: dict[str, Any] = None) -> list[dict]:
        """Return appropriate LIMS demo data based on query content."""
        q = query.lower()
        p = params or {}

        # PromptEngineer / detailed work item context (wi_title in RETURN)
        if "wi_title" in query and "wi_description" in query:
            wi_id = p.get("work_item_id", "WI-101")
            wi = next((w for w in DEMO_QUERY_RESULTS["work_items"] if w["id"] == wi_id), DEMO_QUERY_RESULTS["work_items"][0])
            return [
                {
                    "wi_title": wi["title"],
                    "wi_description": wi["description"],
                    "wi_ac": wi["acceptanceCriteria"],
                    "doc_heading": "Sample Registration",
                    "doc_content": "Laboratory personnel register samples with accession numbers. Validation ensures completeness of patient demographics and collection details.",
                    "doc_name": "Functional Requirements Specification",
                    "file_path": "/src/api/controllers/SampleController.cs",
                    "class_name": "SampleController",
                    "method_name": "RegisterSample",
                    "method_signature": "RegisterSample(RegisterSampleRequest request)",
                    "test_name": "ShouldRegisterSample",
                    "tested_method": "RegisterSampleService",
                    "bug_title": "Duplicate Sample Registration Allowed",
                    "bug_id": "BUG-201",
                    "bug_root_cause": "Missing duplicate detection before persistence call",
                },
                {
                    "wi_title": None, "wi_description": None, "wi_ac": None,
                    "doc_heading": "Sample Accessioning",
                    "doc_content": "Accessioning confirms sample suitability and validates all required information before testing workflows begin.",
                    "doc_name": "Functional Requirements Specification",
                    "file_path": "/src/services/SampleService.cs",
                    "class_name": "SampleService",
                    "method_name": "ValidateSampleMetadata",
                    "method_signature": "ValidateSampleMetadata()",
                    "test_name": None, "tested_method": None,
                    "bug_title": "Invalid Sample Type Accepted",
                    "bug_id": "BUG-202",
                    "bug_root_cause": "Sample type validation rules incomplete in metadata validator",
                },
            ]

        # Functional reviewer (acceptance_criteria in RETURN)
        elif "acceptance_criteria" in query and "work_item_id" in query:
            wi_id = p.get("work_item_id", "WI-101")
            wi = next((w for w in DEMO_QUERY_RESULTS["work_items"] if w["id"] == wi_id), DEMO_QUERY_RESULTS["work_items"][0])
            return [
                {
                    "acceptance_criteria": wi.get("acceptanceCriteria", "N/A"),
                    "wi_title": wi["title"],
                    "class_name": "SampleService",
                    "method_name": "RegisterSampleService",
                    "file_path": "/src/services/SampleService.cs",
                    "test_name": "ShouldRegisterSample",
                    "tested_method": "RegisterSampleService",
                },
            ]

        # Security reviewer (HAS_FINDING)
        elif "has_finding" in q or ("pr_id" in q and "method_name" in query):
            return [
                {"method_name": "RegisterSampleService", "class_name": "SampleService", "file_path": "/src/services/SampleService.cs", "finding_rule": None, "finding_severity": None, "line_number": None, "finding_status": None, "finding_source": None},
                {"method_name": "ValidateSampleMetadata", "class_name": "SampleService", "file_path": "/src/services/SampleService.cs", "finding_rule": None, "finding_severity": None, "line_number": None, "finding_status": None, "finding_source": None},
            ]

        # Log analyzer / flows
        elif "flow" in q and ("metric" in q or "fragility" in q):
            return DEMO_QUERY_RESULTS["flows"]

        # Documentor — iteration work items
        elif "iteration_name" in q or ("iteration" in q and "wi_title" in query):
            iter_name = p.get("iteration_name", "Sprint 1 - Sample Management")
            return [
                {"wi_title": w["title"], "wi_type": w["type"], "wi_state": w["state"], "wi_description": w["description"], "doc_heading": None, "doc_name": None}
                for w in DEMO_QUERY_RESULTS["work_items"]
                if w.get("iteration") == iter_name
            ] or [{"wi_title": w["title"], "wi_type": w["type"], "wi_state": w["state"], "wi_description": w["description"], "doc_heading": None, "doc_name": None} for w in DEMO_QUERY_RESULTS["work_items"][:5]]

        # Release planner — files changed in iteration
        elif "iteration_name" in q and ("file_path" in query or "commit" in q):
            return [
                {"file_path": "/src/api/controllers/SampleController.cs", "file_name": "SampleController.cs", "commit_hash": "commit-101", "commit_message": "Implement sample registration workflow", "pipeline_name": "Sample Service Pipeline", "release_name": "2026.1: Sprint 1 Release"},
                {"file_path": "/src/services/SampleService.cs", "file_name": "SampleService.cs", "commit_hash": "commit-102", "commit_message": "Implement sample metadata validation", "pipeline_name": "Sample Service Pipeline", "release_name": "2026.1: Sprint 1 Release"},
                {"file_path": "/src/persistence/SampleRepository.cs", "file_name": "SampleRepository.cs", "commit_hash": "commit-101", "commit_message": "Implement sample registration workflow", "pipeline_name": "Sample Service Pipeline", "release_name": "2026.1: Sprint 1 Release"},
            ]

        # Traceability
        elif "work_item_id" in q and "pr_id" in query:
            wi_id = p.get("work_item_id", "WI-101")
            wi = next((w for w in DEMO_QUERY_RESULTS["work_items"] if w["id"] == wi_id), DEMO_QUERY_RESULTS["work_items"][0])
            return [
                {"wi_title": wi["title"], "wi_id": wi_id, "pr_title": "Register Sample", "pr_id": "PR-101", "commit_hash": "commit-101", "commit_message": "Implement sample registration workflow", "file_path": "/src/api/controllers/SampleController.cs", "class_name": "SampleController", "method_name": "RegisterSample", "test_name": "ShouldRegisterSample", "security_finding": None, "doc_section": "Sample Registration"},
                {"wi_title": None, "wi_id": None, "pr_title": None, "pr_id": None, "commit_hash": "commit-101", "commit_message": None, "file_path": "/src/services/SampleService.cs", "class_name": "SampleService", "method_name": "RegisterSampleService", "test_name": "ShouldRegisterSample", "security_finding": None, "doc_section": None},
            ]

        # Work items
        elif "workitem" in q or "work_item" in q:
            items = DEMO_QUERY_RESULTS["work_items"]
            if "work_item_id" in p:
                return [i for i in items if i["id"] == p["work_item_id"]] or items[:1]
            return items

        # Pull requests
        elif "pullrequest" in q or "pr_id" in q:
            prs = DEMO_QUERY_RESULTS["pull_requests"]
            if "pr_id" in p:
                return [pr for pr in prs if pr["id"] == p["pr_id"]] or prs[:1]
            return prs

        # Iterations
        elif "iteration" in q:
            return DEMO_QUERY_RESULTS["iterations"]

        # Documents / sections
        elif "documentsection" in q or "document" in q:
            search = p.get("search_text", "")
            return [
                {"heading": "Sample Registration", "content": "Biological samples arrive from hospitals and collection centres. Each sample receives a unique accession number.", "doc_name": "Functional Requirements Specification"},
                {"heading": "Result Validation", "content": "Validation activities compare results against reference ranges and review quality control data before approval.", "doc_name": "Result Processing Standard Operating Procedure"},
                {"heading": "Authentication Standards", "content": "Authentication events contribute to auditability and support investigation activities.", "doc_name": "Security and Compliance Guidelines"},
            ]

        # Default
        else:
            return DEMO_QUERY_RESULTS["work_items"][:3]


graph_service = GraphService()
