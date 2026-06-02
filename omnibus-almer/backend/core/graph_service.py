from neo4j import GraphDatabase
from config import settings
from typing import Any
import logging

logger = logging.getLogger(__name__)

# Demo data returned when Neo4j is not available
DEMO_GRAPH_STATS = {
    "nodes": [
        {"label": "WorkItem", "count": 12},
        {"label": "Document", "count": 5},
        {"label": "DocumentSection", "count": 8},
        {"label": "Repository", "count": 1},
        {"label": "File", "count": 12},
        {"label": "Class", "count": 11},
        {"label": "Method", "count": 18},
        {"label": "DatabaseTable", "count": 4},
        {"label": "UnitTest", "count": 14},
        {"label": "PullRequest", "count": 6},
        {"label": "Commit", "count": 7},
        {"label": "Pipeline", "count": 4},
        {"label": "Release", "count": 2},
        {"label": "Flow", "count": 8},
        {"label": "FlowMetric", "count": 8},
        {"label": "Iteration", "count": 3},
        {"label": "Incident", "count": 2},
        {"label": "SecurityFinding", "count": 6},
        {"label": "Bug", "count": 3},
    ],
    "relationships": [
        {"type": "BELONGS_TO", "count": 12},
        {"type": "IMPLEMENTS", "count": 8},
        {"type": "LINKED_TO", "count": 5},
        {"type": "CONTAINS_COMMIT", "count": 7},
        {"type": "CHANGED_FILE", "count": 12},
        {"type": "CONTAINS", "count": 18},
        {"type": "CALLS", "count": 10},
        {"type": "USES_TABLE", "count": 6},
        {"type": "TESTED_BY", "count": 14},
        {"type": "HAS_FINDING", "count": 6},
        {"type": "PART_OF_FLOW", "count": 8},
        {"type": "HAS_METRIC", "count": 8},
        {"type": "TRACED_TO", "count": 12},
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
            return [record.data() for record in result]

    def execute_write(self, query: str, params: dict[str, Any] = None) -> list[dict]:
        if self._demo_mode:
            return [{"id": "demo-write-ok"}]
        with self._driver.session() as session:
            result = session.run(query, params or {})
            return [record.data() for record in result]

    def get_graph_stats(self) -> dict:
        if self._demo_mode:
            return DEMO_GRAPH_STATS
        nodes = self.execute_query("MATCH (n) RETURN labels(n)[0] AS label, count(*) AS count")
        rels = self.execute_query(
            "MATCH ()-[r]->() RETURN type(r) AS type, count(*) AS count"
        )
        return {"nodes": nodes, "relationships": rels}

    def _demo_query(self, query: str, params: dict[str, Any] = None) -> list[dict]:
        """Return appropriate demo data based on query content."""
        q = query.lower()

        # PromptEngineer / detailed work item context
        if "wi_title" in query or "wi_description" in query:
            wi_id = (params or {}).get("work_item_id", "WI-101")
            return [
                {
                    "wi_title": "Implement user authentication flow",
                    "wi_description": "As a user, I want to authenticate using email/password or OAuth2 so I can securely access the banking portal.",
                    "wi_ac": "1. User can login with email/password\\n2. OAuth2 (Google, GitHub) supported\\n3. Session persists for 24h\\n4. Failed attempts locked after 5 tries",
                    "doc_heading": "Authentication Architecture",
                    "doc_content": "The authentication module uses JWT tokens with RS256 signing. Refresh tokens stored in HttpOnly cookies with 7-day expiry. OAuth2 flow implements PKCE for public clients.",
                    "file_path": "src/auth/login_service.py",
                    "class_name": "LoginService",
                    "method_name": "authenticate_user",
                    "method_signature": "async def authenticate_user(self, email: str, password: str) -> AuthToken",
                    "test_name": "test_authenticate_user_success",
                    "tested_method": "authenticate_user",
                    "bug_title": None,
                    "bug_id": None,
                    "bug_root_cause": None,
                },
                {
                    "wi_title": "Implement user authentication flow",
                    "wi_description": None,
                    "wi_ac": None,
                    "doc_heading": "Security Requirements",
                    "doc_content": "All passwords must be hashed with bcrypt (cost 12). Rate limiting: 5 requests/min on login. CSRF protection via double-submit cookie pattern.",
                    "file_path": "src/auth/password_utils.py",
                    "class_name": "PasswordHasher",
                    "method_name": "hash_password",
                    "method_signature": "def hash_password(self, raw: str) -> str",
                    "test_name": "test_hash_password_bcrypt",
                    "tested_method": "hash_password",
                    "bug_title": "Password hash timing attack vulnerability",
                    "bug_id": "BUG-031",
                    "bug_root_cause": "Used string comparison instead of constant-time compare for hash validation",
                },
                {
                    "wi_title": None,
                    "wi_description": None,
                    "wi_ac": None,
                    "doc_heading": "Session Management",
                    "doc_content": "Sessions stored in Redis with TTL. Sliding window refresh. Concurrent session limit: 3 per user.",
                    "file_path": "src/auth/session_manager.py",
                    "class_name": "SessionManager",
                    "method_name": "create_session",
                    "method_signature": "async def create_session(self, user_id: str, device_info: dict) -> Session",
                    "test_name": "test_create_session_limit",
                    "tested_method": "create_session",
                    "bug_title": "Session not invalidated on password change",
                    "bug_id": "BUG-028",
                    "bug_root_cause": "Missing event broadcast to session store when password updated",
                },
            ]

        # Functional reviewer
        elif "acceptance_criteria" in query:
            return [
                {
                    "acceptance_criteria": "1. Login with email/password\\n2. OAuth2 supported\\n3. Session persists 24h\\n4. Account lockout after 5 failed attempts",
                    "wi_title": "Implement user authentication flow",
                    "file_path": "src/auth/login_service.py",
                    "class_name": "LoginService",
                    "method_name": "authenticate_user",
                    "test_name": "test_authenticate_user_success",
                    "test_status": "Passing",
                },
            ]

        # Security reviewer
        elif "securityfinding" in q or "severity" in q or "has_finding" in q:
            return [
                {"rule": "sql-injection", "severity": "Critical", "line": 42, "status": "Open", "source": "SonarQube", "method": "authenticate_user", "class_name": "LoginService", "file": "src/auth/login_service.py"},
                {"rule": "hardcoded-secret", "severity": "High", "line": 15, "status": "Open", "source": "Trivy", "method": "__init__", "class_name": "Settings", "file": "config/settings.py"},
                {"rule": "missing-csrf", "severity": "High", "line": 28, "status": "Resolved", "source": "SonarQube", "method": "validate_request", "class_name": "CsrfMiddleware", "file": "middleware/csrf.py"},
                {"rule": "weak-hash-md5", "severity": "Critical", "line": 7, "status": "Open", "source": "SonarQube", "method": "hash_password", "class_name": "PasswordHasher", "file": "src/auth/password_utils.py"},
                {"rule": "open-redirect", "severity": "Medium", "line": 33, "status": "Open", "source": "Trivy", "method": "handle_callback", "class_name": "OAuthCallback", "file": "src/auth/callback_handler.py"},
                {"rule": "verbose-errors", "severity": "Low", "line": 55, "status": "Open", "source": "SonarQube", "method": "handle_exception", "class_name": "ErrorHandler", "file": "middleware/error_handler.py"},
            ]

        # Test case constructor
        elif "test" in q and ("workitem" in q or "work_item" in q):
            return [
                {"wi_title": "Implement user authentication flow", "ac": "Login with email/password", "class_name": "LoginService", "method_name": "authenticate_user", "file_path": "src/auth/login_service.py"},
                {"wi_title": "Implement user authentication flow", "ac": "OAuth2 supported", "class_name": "OAuthProvider", "method_name": "handle_callback", "file_path": "src/auth/oauth_provider.py"},
            ]

        # Work items generic (must be before "iteration" check since WI query also joins Iteration)
        elif "workitem" in q or "work_item" in q:
            items = DEMO_QUERY_RESULTS["work_items"]
            if params and "work_item_id" in params:
                return [i for i in items if i["id"] == params["work_item_id"]] or items[:1]
            return items

        # Documentor / iterations (standalone iteration queries)
        elif "iteration" in q or "sprint" in q:
            return DEMO_QUERY_RESULTS["iterations"]

        # Release planner
        elif "pipeline" in q or "deployment" in q or "release" in q:
            return [
                {"pipeline_name": "Build-API", "env": "production", "last_status": "Succeeded", "changed_files": 4, "component": "auth-service"},
                {"pipeline_name": "Build-Frontend", "env": "production", "last_status": "Succeeded", "changed_files": 2, "component": "web-portal"},
                {"pipeline_name": "Deploy-Infra", "env": "staging", "last_status": "Failed", "changed_files": 1, "component": "infrastructure"},
            ]

        # Log analyzer / flows
        elif "flow" in q or "metric" in q or "incident" in q:
            return DEMO_QUERY_RESULTS["flows"]

        # Pull requests
        elif "pullrequest" in q or "pull_request" in q or "pr" in q:
            prs = DEMO_QUERY_RESULTS["pull_requests"]
            if params and "pr_id" in params:
                return [p for p in prs if p["id"] == params["pr_id"]] or prs[:1]
            return prs

        # Traceability
        elif "traced_to" in q or "traceab" in q:
            return [
                {"source_type": "WorkItem", "source_id": "WI-101", "source_title": "Implement user authentication flow", "target_type": "PullRequest", "target_id": "PR-201", "rel": "LINKED_TO"},
                {"source_type": "PullRequest", "source_id": "PR-201", "target_type": "Commit", "target_id": "abc1234", "rel": "CONTAINS_COMMIT", "target_title": "feat: OAuth2 provider integration"},
                {"source_type": "Commit", "source_id": "abc1234", "target_type": "File", "target_id": "src/auth/login_service.py", "rel": "CHANGED_FILE", "target_title": "login_service.py"},
                {"source_type": "File", "source_id": "src/auth/login_service.py", "target_type": "Method", "target_id": "authenticate_user", "rel": "CONTAINS", "target_title": "LoginService.authenticate_user()"},
                {"source_type": "Method", "source_id": "authenticate_user", "target_type": "UnitTest", "target_id": "test_auth_success", "rel": "TESTED_BY", "target_title": "test_authenticate_user_success"},
            ]

        # Documents / sections
        elif "document" in q:
            return [
                {"heading": "Authentication Architecture", "content": "JWT tokens with RS256 signing. Refresh tokens stored in HttpOnly cookies.", "doc_name": "System Design Document"},
                {"heading": "Security Requirements", "content": "Bcrypt cost 12. Rate limiting 5 req/min on login. CSRF double-submit.", "doc_name": "Security Policy"},
                {"heading": "API Specifications", "content": "POST /auth/login, POST /auth/refresh, POST /auth/logout, GET /auth/me", "doc_name": "API Reference"},
            ]

        # Default
        else:
            return DEMO_QUERY_RESULTS["work_items"][:3]


graph_service = GraphService()
