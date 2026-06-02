// ============================================================
// OMNIBUS ALMer — Neo4j Seed Data
// Domain: "SecureBank Online Banking Portal"
// ============================================================

// --- CLEANUP ---
MATCH (n) DETACH DELETE n;

// ============================================================
// ITERATIONS
// ============================================================
CREATE (s23:Iteration {name: "Sprint 23", start_date: "2026-05-01", end_date: "2026-05-14", version: "2.3.0"})
CREATE (s24:Iteration {name: "Sprint 24", start_date: "2026-05-15", end_date: "2026-05-28", version: "2.4.0"})
CREATE (s25:Iteration {name: "Sprint 25", start_date: "2026-05-29", end_date: "2026-06-11", version: "2.5.0"});

// ============================================================
// DOCUMENTS & SECTIONS
// ============================================================
CREATE (doc1:Document {id: "DOC-001", title: "Authentication & Authorization SOP", sourceSystem: "SharePoint", url: "https://sharepoint.com/docs/auth-sop"})
CREATE (doc2:Document {id: "DOC-002", title: "Payment Processing Architecture", sourceSystem: "SharePoint", url: "https://sharepoint.com/docs/payment-arch"})
CREATE (doc3:Document {id: "DOC-003", title: "User Profile Management Specification", sourceSystem: "SharePoint", url: "https://sharepoint.com/docs/profile-spec"})
CREATE (doc4:Document {id: "DOC-004", title: "API Security Guidelines", sourceSystem: "SharePoint", url: "https://sharepoint.com/docs/api-security"})
CREATE (doc5:Document {id: "DOC-005", title: "Deployment & Release SOP", sourceSystem: "SharePoint", url: "https://sharepoint.com/docs/deploy-sop"})

CREATE (ds1:DocumentSection {id: "DS-001", heading: "Login Flow", content: "The login flow validates user credentials against the AuthDB. Users enter email and password, system checks bcrypt hash, and on success generates a JWT token with 30-minute expiry. Failed attempts are tracked and account locks after 3 consecutive failures.", doc_name: "Authentication & Authorization SOP", section_path: "3.1"})
CREATE (ds2:DocumentSection {id: "DS-002", heading: "Multi-Factor Authentication", content: "MFA is required for all transactions above $500. The system sends a 6-digit OTP via the user's preferred channel (SMS or email). OTP expires after 5 minutes. Users can register up to 3 MFA devices.", doc_name: "Authentication & Authorization SOP", section_path: "3.2"})
CREATE (ds3:DocumentSection {id: "DS-003", heading: "Session Management", content: "Sessions use JWT tokens stored in httpOnly cookies. Token refresh occurs at 50% lifetime. Concurrent session limit is 3 per user. Admin can force-expire all sessions for a user.", doc_name: "Authentication & Authorization SOP", section_path: "3.3"})
CREATE (ds4:DocumentSection {id: "DS-004", heading: "Payment Gateway Integration", content: "Payments are processed via Stripe API v3. All card data is tokenized client-side. The PaymentService handles charge creation, refunds, and dispute management. PCI-DSS compliance requires no raw card data in logs.", doc_name: "Payment Processing Architecture", section_path: "2.1"})
CREATE (ds5:DocumentSection {id: "DS-005", heading: "Transaction Validation Rules", content: "All transactions must pass: amount validation (>0, <daily limit), currency validation (supported currencies list), fraud detection score (<0.7), and sufficient balance check. Transactions above $10,000 require manual approval.", doc_name: "Payment Processing Architecture", section_path: "2.2"})
CREATE (ds6:DocumentSection {id: "DS-006", heading: "User Profile Data Model", content: "User profiles contain: personal info (name, email, phone), preferences (language, timezone, notification settings), security settings (MFA config, trusted devices), and account metadata (created date, last login, status).", doc_name: "User Profile Management Specification", section_path: "1.1"})
CREATE (ds7:DocumentSection {id: "DS-007", heading: "Rate Limiting & Throttling", content: "API rate limits: 100 requests/minute for authenticated users, 20/minute for unauthenticated. Burst allowance of 150% for 10 seconds. Rate limit headers (X-RateLimit-Remaining) included in all responses.", doc_name: "API Security Guidelines", section_path: "4.1"})
CREATE (ds8:DocumentSection {id: "DS-008", heading: "Blue-Green Deployment Strategy", content: "Production uses blue-green deployment with Kubernetes. New version deployed to green cluster, health checks pass, traffic gradually shifted (10% → 50% → 100%). Rollback triggers: error rate >1%, latency p99 >500ms.", doc_name: "Deployment & Release SOP", section_path: "5.1"});

// ============================================================
// WORK ITEMS
// ============================================================
CREATE (wi1:WorkItem {id: "WI-201", title: "Implement Login Module", description: "Create the complete login flow including credential validation, JWT generation, and account lockout mechanism.", acceptanceCriteria: "AC1: User can enter email and password on login form\nAC2: System validates credentials against AuthDB using bcrypt\nAC3: Failed login shows error message and locks after 3 attempts\nAC4: Successful login generates JWT token with 30-min expiry", state: "Done", workItemType: "Feature"})
CREATE (wi2:WorkItem {id: "WI-202", title: "MFA Integration", description: "Add multi-factor authentication via OTP for high-value transactions.", acceptanceCriteria: "AC1: User receives 6-digit OTP via registered channel\nAC2: OTP expires after 5 minutes\nAC3: User can choose SMS or email for OTP delivery\nAC4: 3 incorrect OTP attempts locks the transaction", state: "Done", workItemType: "Story"})
CREATE (wi3:WorkItem {id: "WI-203", title: "Payment Processing Service", description: "Implement Stripe integration for handling payments, refunds, and disputes.", acceptanceCriteria: "AC1: Process card payments via Stripe API\nAC2: Handle refund requests within 24h\nAC3: No raw card data in application logs\nAC4: Transactions above $10K require manual approval", state: "Active", workItemType: "Feature"})
CREATE (wi4:WorkItem {id: "WI-204", title: "User Profile CRUD Operations", description: "Implement create, read, update, delete operations for user profiles with validation.", acceptanceCriteria: "AC1: Users can update their profile information\nAC2: Email changes require verification\nAC3: Phone number format validated per country\nAC4: Profile deletion is soft-delete with 30-day recovery", state: "Done", workItemType: "Story"})
CREATE (wi5:WorkItem {id: "WI-205", title: "Fix SQL Injection in Auth Module", description: "Critical security vulnerability found in LoginService.authenticate() method using string concatenation for SQL query.", acceptanceCriteria: "AC1: Replace string concatenation with parameterized queries\nAC2: Add input sanitization for email field\nAC3: Security scan passes with zero critical findings", state: "Done", workItemType: "Bug"})
CREATE (wi6:WorkItem {id: "WI-206", title: "OAuth2 SSO Integration", description: "Enable single sign-on via OAuth2 providers (Google, Microsoft, Okta).", acceptanceCriteria: "AC1: Users can login via Google OAuth2\nAC2: Users can login via Microsoft Azure AD\nAC3: New OAuth users auto-provisioned with default role\nAC4: Existing users can link OAuth account", state: "New", workItemType: "Feature"})
CREATE (wi7:WorkItem {id: "WI-207", title: "Payment Encryption Upgrade", description: "Upgrade payment encryption from AES-128 to AES-256 for PCI-DSS compliance.", acceptanceCriteria: "AC1: All payment tokens encrypted with AES-256\nAC2: Migration script for existing tokens\nAC3: Zero downtime during migration\nAC4: Backward compatible with existing integrations", state: "Done", workItemType: "Story"})
CREATE (wi8:WorkItem {id: "WI-208", title: "API Rate Limiting Implementation", description: "Implement rate limiting middleware to protect against abuse and DDoS.", acceptanceCriteria: "AC1: 100 req/min limit for authenticated users\nAC2: 20 req/min for unauthenticated\nAC3: Return X-RateLimit-Remaining header\nAC4: Configurable per-endpoint limits", state: "Active", workItemType: "Story"})
CREATE (wi9:WorkItem {id: "WI-209", title: "Session Timeout Bug", description: "Users are getting logged out after 5 minutes instead of 30 minutes. Token refresh logic not triggering correctly.", acceptanceCriteria: "AC1: Sessions remain active for 30 minutes of activity\nAC2: Token refresh triggers at 15 minutes\nAC3: Idle timeout at 30 minutes\nAC4: Concurrent session limit enforced", state: "Done", workItemType: "Bug"})
CREATE (wi10:WorkItem {id: "WI-210", title: "Transaction History Dashboard", description: "Create a dashboard showing user transaction history with filters and export.", acceptanceCriteria: "AC1: Display last 90 days of transactions\nAC2: Filter by date range, amount, status\nAC3: Export to CSV/PDF\nAC4: Pagination with 25 items per page", state: "Active", workItemType: "Story"})
CREATE (wi11:WorkItem {id: "WI-211", title: "Fraud Detection Score Integration", description: "Integrate fraud detection ML model scores into payment validation pipeline.", acceptanceCriteria: "AC1: Call fraud detection API before processing payment\nAC2: Block transactions with score > 0.7\nAC3: Flag transactions with score 0.5-0.7 for review\nAC4: Log all scores for audit trail", state: "New", workItemType: "Story"})
CREATE (wi12:WorkItem {id: "WI-212", title: "Notification Service Setup", description: "Create notification service for email, SMS, and push notifications.", acceptanceCriteria: "AC1: Send email notifications via SendGrid\nAC2: Send SMS via Twilio\nAC3: Template system for all notification types\nAC4: Delivery status tracking", state: "New", workItemType: "Feature"});

// ============================================================
// REPOSITORY & FILES
// ============================================================
CREATE (repo:Repository {name: "securebank-api", url: "https://dev.azure.com/securebank/api"})

CREATE (f1:File {path: "src/services/AuthService.cs", name: "AuthService.cs", language: "C#"})
CREATE (f2:File {path: "src/services/PaymentService.cs", name: "PaymentService.cs", language: "C#"})
CREATE (f3:File {path: "src/services/UserProfileService.cs", name: "UserProfileService.cs", language: "C#"})
CREATE (f4:File {path: "src/controllers/AuthController.cs", name: "AuthController.cs", language: "C#"})
CREATE (f5:File {path: "src/controllers/PaymentController.cs", name: "PaymentController.cs", language: "C#"})
CREATE (f6:File {path: "src/middleware/RateLimitMiddleware.cs", name: "RateLimitMiddleware.cs", language: "C#"})
CREATE (f7:File {path: "src/services/TokenService.cs", name: "TokenService.cs", language: "C#"})
CREATE (f8:File {path: "src/services/MFAService.cs", name: "MFAService.cs", language: "C#"})
CREATE (f9:File {path: "src/services/NotificationService.cs", name: "NotificationService.cs", language: "C#"})
CREATE (f10:File {path: "src/services/FraudDetectionService.cs", name: "FraudDetectionService.cs", language: "C#"})
CREATE (f11:File {path: "src/models/Transaction.cs", name: "Transaction.cs", language: "C#"})
CREATE (f12:File {path: "src/services/EncryptionService.cs", name: "EncryptionService.cs", language: "C#"})

// CLASSES
CREATE (c1:Class {name: "AuthService", namespace: "SecureBank.Services"})
CREATE (c2:Class {name: "PaymentService", namespace: "SecureBank.Services"})
CREATE (c3:Class {name: "UserProfileService", namespace: "SecureBank.Services"})
CREATE (c4:Class {name: "AuthController", namespace: "SecureBank.Controllers"})
CREATE (c5:Class {name: "PaymentController", namespace: "SecureBank.Controllers"})
CREATE (c6:Class {name: "RateLimitMiddleware", namespace: "SecureBank.Middleware"})
CREATE (c7:Class {name: "TokenService", namespace: "SecureBank.Services"})
CREATE (c8:Class {name: "MFAService", namespace: "SecureBank.Services"})
CREATE (c9:Class {name: "NotificationService", namespace: "SecureBank.Services"})
CREATE (c10:Class {name: "FraudDetectionService", namespace: "SecureBank.Services"})
CREATE (c11:Class {name: "EncryptionService", namespace: "SecureBank.Services"})

// METHODS
CREATE (m1:Method {name: "authenticate", signature: "authenticate(string email, string password): AuthResult", start_line: 15, end_line: 45})
CREATE (m2:Method {name: "validateToken", signature: "validateToken(string token): TokenPayload", start_line: 47, end_line: 62})
CREATE (m3:Method {name: "checkLockout", signature: "checkLockout(string email): bool", start_line: 64, end_line: 78})
CREATE (m4:Method {name: "generateToken", signature: "generateToken(User user): string", start_line: 10, end_line: 35})
CREATE (m5:Method {name: "refreshToken", signature: "refreshToken(string token): string", start_line: 37, end_line: 55})
CREATE (m6:Method {name: "processPayment", signature: "processPayment(PaymentRequest req): PaymentResult", start_line: 20, end_line: 65})
CREATE (m7:Method {name: "processRefund", signature: "processRefund(string transactionId): RefundResult", start_line: 67, end_line: 90})
CREATE (m8:Method {name: "validateTransaction", signature: "validateTransaction(Transaction tx): ValidationResult", start_line: 92, end_line: 120})
CREATE (m9:Method {name: "updateProfile", signature: "updateProfile(string userId, ProfileUpdate update): Profile", start_line: 25, end_line: 60})
CREATE (m10:Method {name: "deleteProfile", signature: "deleteProfile(string userId): bool", start_line: 62, end_line: 80})
CREATE (m11:Method {name: "handleLogin", signature: "handleLogin(LoginRequest req): IActionResult", start_line: 12, end_line: 35})
CREATE (m12:Method {name: "handleMFA", signature: "handleMFA(MFARequest req): IActionResult", start_line: 37, end_line: 55})
CREATE (m13:Method {name: "checkRateLimit", signature: "checkRateLimit(HttpContext ctx): bool", start_line: 15, end_line: 45})
CREATE (m14:Method {name: "sendOTP", signature: "sendOTP(string userId, string channel): bool", start_line: 10, end_line: 35})
CREATE (m15:Method {name: "verifyOTP", signature: "verifyOTP(string userId, string code): bool", start_line: 37, end_line: 58})
CREATE (m16:Method {name: "calculateFraudScore", signature: "calculateFraudScore(Transaction tx): float", start_line: 12, end_line: 40})
CREATE (m17:Method {name: "encryptPaymentToken", signature: "encryptPaymentToken(string cardToken): string", start_line: 10, end_line: 28})
CREATE (m18:Method {name: "migrateEncryption", signature: "migrateEncryption(): MigrationResult", start_line: 30, end_line: 55})

// DATABASE TABLES
CREATE (t1:DatabaseTable {name: "Users", columns: "id, email, password_hash, status, created_at, last_login", database_name: "SecureBankDB"})
CREATE (t2:DatabaseTable {name: "Transactions", columns: "id, user_id, amount, currency, status, created_at, stripe_id", database_name: "SecureBankDB"})
CREATE (t3:DatabaseTable {name: "Sessions", columns: "id, user_id, token_hash, expires_at, device_info", database_name: "SecureBankDB"})
CREATE (t4:DatabaseTable {name: "AuditLog", columns: "id, user_id, action, resource, timestamp, ip_address", database_name: "SecureBankDB"})

// UNIT TESTS
CREATE (ut1:UnitTest {name: "test_authenticate_valid_credentials", file: "tests/AuthServiceTests.cs", class_name: "AuthServiceTests"})
CREATE (ut2:UnitTest {name: "test_authenticate_invalid_password", file: "tests/AuthServiceTests.cs", class_name: "AuthServiceTests"})
CREATE (ut3:UnitTest {name: "test_account_lockout_after_3_attempts", file: "tests/AuthServiceTests.cs", class_name: "AuthServiceTests"})
CREATE (ut4:UnitTest {name: "test_token_generation", file: "tests/TokenServiceTests.cs", class_name: "TokenServiceTests"})
CREATE (ut5:UnitTest {name: "test_token_refresh", file: "tests/TokenServiceTests.cs", class_name: "TokenServiceTests"})
CREATE (ut6:UnitTest {name: "test_process_payment_success", file: "tests/PaymentServiceTests.cs", class_name: "PaymentServiceTests"})
CREATE (ut7:UnitTest {name: "test_process_payment_insufficient_funds", file: "tests/PaymentServiceTests.cs", class_name: "PaymentServiceTests"})
CREATE (ut8:UnitTest {name: "test_validate_transaction_amount", file: "tests/PaymentServiceTests.cs", class_name: "PaymentServiceTests"})
CREATE (ut9:UnitTest {name: "test_refund_processing", file: "tests/PaymentServiceTests.cs", class_name: "PaymentServiceTests"})
CREATE (ut10:UnitTest {name: "test_update_profile_valid", file: "tests/UserProfileTests.cs", class_name: "UserProfileServiceTests"})
CREATE (ut11:UnitTest {name: "test_soft_delete_profile", file: "tests/UserProfileTests.cs", class_name: "UserProfileServiceTests"})
CREATE (ut12:UnitTest {name: "test_otp_generation", file: "tests/MFAServiceTests.cs", class_name: "MFAServiceTests"})
CREATE (ut13:UnitTest {name: "test_otp_expiry", file: "tests/MFAServiceTests.cs", class_name: "MFAServiceTests"})
CREATE (ut14:UnitTest {name: "test_rate_limit_enforcement", file: "tests/RateLimitTests.cs", class_name: "RateLimitMiddlewareTests"})

// PULL REQUESTS
CREATE (pr1:PullRequest {id: "PR-450", title: "feat: Implement login flow with JWT", status: "Merged", merge_timestamp: "2026-05-10T14:30:00Z"})
CREATE (pr2:PullRequest {id: "PR-451", title: "feat: Add MFA via OTP", status: "Merged", merge_timestamp: "2026-05-12T09:15:00Z"})
CREATE (pr3:PullRequest {id: "PR-452", title: "fix: SQL injection in authenticate()", status: "Merged", merge_timestamp: "2026-05-18T11:00:00Z"})
CREATE (pr4:PullRequest {id: "PR-453", title: "feat: Payment processing with Stripe", status: "Active", merge_timestamp: ""})
CREATE (pr5:PullRequest {id: "PR-454", title: "fix: Session timeout token refresh", status: "Merged", merge_timestamp: "2026-05-20T16:45:00Z"})
CREATE (pr6:PullRequest {id: "PR-455", title: "feat: AES-256 encryption upgrade", status: "Merged", merge_timestamp: "2026-05-22T10:00:00Z"})

// COMMITS
CREATE (cm1:Commit {hash: "a3f2c9d", timestamp: "2026-05-10T14:00:00Z", author: "dev.alice@securebank.com", message: "Implement authenticate() with bcrypt validation"})
CREATE (cm2:Commit {hash: "b7e4a1f", timestamp: "2026-05-10T14:15:00Z", author: "dev.alice@securebank.com", message: "Add JWT token generation and validation"})
CREATE (cm3:Commit {hash: "c9d3f2e", timestamp: "2026-05-12T09:00:00Z", author: "dev.bob@securebank.com", message: "Implement MFA OTP generation and verification"})
CREATE (cm4:Commit {hash: "d1a8b3c", timestamp: "2026-05-18T10:30:00Z", author: "dev.alice@securebank.com", message: "Fix SQL injection — use parameterized queries"})
CREATE (cm5:Commit {hash: "e5f7c2d", timestamp: "2026-05-19T15:00:00Z", author: "dev.bob@securebank.com", message: "Implement Stripe payment processing"})
CREATE (cm6:Commit {hash: "f2b9a4e", timestamp: "2026-05-20T16:00:00Z", author: "dev.alice@securebank.com", message: "Fix token refresh timing — trigger at 15min"})
CREATE (cm7:Commit {hash: "g8c1d5f", timestamp: "2026-05-22T09:30:00Z", author: "dev.bob@securebank.com", message: "Upgrade encryption to AES-256"})

// PIPELINES
CREATE (p1:Pipeline {id: "PL-001", name: "build-dev-all", environment: "Development"})
CREATE (p2:Pipeline {id: "PL-002", name: "deploy-qa", environment: "QA"})
CREATE (p3:Pipeline {id: "PL-003", name: "deploy-staging", environment: "Staging"})
CREATE (p4:Pipeline {id: "PL-004", name: "deploy-prod-bg", environment: "Production"})

// RELEASES
CREATE (r1:Release {version: "2.3.0", date: "2026-05-14", notes: "Login module + MFA integration"})
CREATE (r2:Release {version: "2.4.0", date: "2026-05-28", notes: "Security fixes + Payment service + Encryption upgrade"})

// FLOWS (Production execution paths)
CREATE (fl1:Flow {flow_id: "F-001", path_sequence: "AuthController.handleLogin→AuthService.authenticate→TokenService.generateToken", total_calls: 12450, exception_count: 234, fragility_score: 0.82})
CREATE (fl2:Flow {flow_id: "F-002", path_sequence: "AuthController.handleMFA→MFAService.verifyOTP→AuthService.authenticate", total_calls: 3200, exception_count: 45, fragility_score: 0.35})
CREATE (fl3:Flow {flow_id: "F-003", path_sequence: "PaymentController→PaymentService.processPayment→EncryptionService.encryptPaymentToken", total_calls: 8200, exception_count: 156, fragility_score: 0.74})
CREATE (fl4:Flow {flow_id: "F-004", path_sequence: "PaymentController→PaymentService.validateTransaction→FraudDetectionService.calculateFraudScore", total_calls: 8150, exception_count: 23, fragility_score: 0.12})
CREATE (fl5:Flow {flow_id: "F-005", path_sequence: "UserProfileService.updateProfile→NotificationService.sendOTP", total_calls: 5600, exception_count: 8, fragility_score: 0.05})
CREATE (fl6:Flow {flow_id: "F-006", path_sequence: "AuthService.authenticate→AuthService.checkLockout→NotificationService.sendOTP", total_calls: 890, exception_count: 67, fragility_score: 0.61})
CREATE (fl7:Flow {flow_id: "F-007", path_sequence: "TokenService.refreshToken→TokenService.validateToken", total_calls: 45000, exception_count: 12, fragility_score: 0.03})
CREATE (fl8:Flow {flow_id: "F-008", path_sequence: "PaymentService.processRefund→PaymentService.validateTransaction", total_calls: 1200, exception_count: 89, fragility_score: 0.68})

// FLOW METRICS (hourly aggregates)
CREATE (fm1:FlowMetric {time_window: "2026-05-27T10:00", calls_in_window: 520, exceptions_in_window: 45})
CREATE (fm2:FlowMetric {time_window: "2026-05-27T11:00", calls_in_window: 610, exceptions_in_window: 52})
CREATE (fm3:FlowMetric {time_window: "2026-05-27T12:00", calls_in_window: 890, exceptions_in_window: 78})
CREATE (fm4:FlowMetric {time_window: "2026-05-27T13:00", calls_in_window: 430, exceptions_in_window: 12})
CREATE (fm5:FlowMetric {time_window: "2026-05-27T14:00", calls_in_window: 550, exceptions_in_window: 34})
CREATE (fm6:FlowMetric {time_window: "2026-05-28T10:00", calls_in_window: 480, exceptions_in_window: 8})
CREATE (fm7:FlowMetric {time_window: "2026-05-28T11:00", calls_in_window: 720, exceptions_in_window: 15})
CREATE (fm8:FlowMetric {time_window: "2026-05-28T12:00", calls_in_window: 950, exceptions_in_window: 22})

// INCIDENTS
CREATE (inc1:Incident {id: "INC-2026-089", title: "P1 Login Outage — Connection Pool Exhaustion", severity: "P1", status: "Resolved"})
CREATE (inc2:Incident {id: "INC-2026-092", title: "Payment Processing Timeout During Peak", severity: "P2", status: "Investigating"})

// SECURITY FINDINGS
CREATE (sf1:SecurityFinding {rule_id: "SQL_INJECTION", severity: "Critical", line_number: 45, status: "Fixed", source: "SonarQube"})
CREATE (sf2:SecurityFinding {rule_id: "HARDCODED_SECRET", severity: "High", line_number: 12, status: "Open", source: "SonarQube"})
CREATE (sf3:SecurityFinding {rule_id: "MISSING_INPUT_VALIDATION", severity: "Medium", line_number: 28, status: "Open", source: "SonarQube"})
CREATE (sf4:SecurityFinding {rule_id: "WEAK_ENCRYPTION", severity: "High", line_number: 15, status: "Fixed", source: "Trivy"})
CREATE (sf5:SecurityFinding {rule_id: "INSECURE_DESERIALIZATION", severity: "Medium", line_number: 67, status: "Open", source: "Trivy"})
CREATE (sf6:SecurityFinding {rule_id: "XSS_REFLECTED", severity: "Medium", line_number: 33, status: "Open", source: "SonarQube"})

// BUGS (as special WorkItems)
CREATE (bug1:Bug {id: "BUG-301", title: "SQL Injection in LoginService", description: "authenticate() uses string concatenation for SQL queries allowing injection attacks", rootCause: "Direct string interpolation in SQL query instead of parameterized queries"})
CREATE (bug2:Bug {id: "BUG-302", title: "Session timeout too short", description: "Users logged out after 5 minutes instead of 30 minutes", rootCause: "Token refresh interval miscalculated — was checking against creation time instead of last activity"})
CREATE (bug3:Bug {id: "BUG-303", title: "Payment double-charge on timeout", description: "When Stripe API times out, retry logic causes duplicate charges", rootCause: "Missing idempotency key in Stripe API calls"});

// ============================================================
// RELATIONSHIPS
// ============================================================

// WorkItem → Iteration
MATCH (wi:WorkItem {id: "WI-201"}), (iter:Iteration {name: "Sprint 23"}) CREATE (wi)-[:BELONGS_TO]->(iter);
MATCH (wi:WorkItem {id: "WI-202"}), (iter:Iteration {name: "Sprint 23"}) CREATE (wi)-[:BELONGS_TO]->(iter);
MATCH (wi:WorkItem {id: "WI-203"}), (iter:Iteration {name: "Sprint 24"}) CREATE (wi)-[:BELONGS_TO]->(iter);
MATCH (wi:WorkItem {id: "WI-204"}), (iter:Iteration {name: "Sprint 23"}) CREATE (wi)-[:BELONGS_TO]->(iter);
MATCH (wi:WorkItem {id: "WI-205"}), (iter:Iteration {name: "Sprint 24"}) CREATE (wi)-[:BELONGS_TO]->(iter);
MATCH (wi:WorkItem {id: "WI-206"}), (iter:Iteration {name: "Sprint 25"}) CREATE (wi)-[:BELONGS_TO]->(iter);
MATCH (wi:WorkItem {id: "WI-207"}), (iter:Iteration {name: "Sprint 24"}) CREATE (wi)-[:BELONGS_TO]->(iter);
MATCH (wi:WorkItem {id: "WI-208"}), (iter:Iteration {name: "Sprint 24"}) CREATE (wi)-[:BELONGS_TO]->(iter);
MATCH (wi:WorkItem {id: "WI-209"}), (iter:Iteration {name: "Sprint 24"}) CREATE (wi)-[:BELONGS_TO]->(iter);
MATCH (wi:WorkItem {id: "WI-210"}), (iter:Iteration {name: "Sprint 25"}) CREATE (wi)-[:BELONGS_TO]->(iter);
MATCH (wi:WorkItem {id: "WI-211"}), (iter:Iteration {name: "Sprint 25"}) CREATE (wi)-[:BELONGS_TO]->(iter);
MATCH (wi:WorkItem {id: "WI-212"}), (iter:Iteration {name: "Sprint 25"}) CREATE (wi)-[:BELONGS_TO]->(iter);

// WorkItem → DocumentSection (IMPLEMENTS with similarity scores)
MATCH (wi:WorkItem {id: "WI-201"}), (ds:DocumentSection {id: "DS-001"}) CREATE (wi)-[:IMPLEMENTS {confidence: 0.94}]->(ds);
MATCH (wi:WorkItem {id: "WI-202"}), (ds:DocumentSection {id: "DS-002"}) CREATE (wi)-[:IMPLEMENTS {confidence: 0.91}]->(ds);
MATCH (wi:WorkItem {id: "WI-201"}), (ds:DocumentSection {id: "DS-003"}) CREATE (wi)-[:IMPLEMENTS {confidence: 0.72}]->(ds);
MATCH (wi:WorkItem {id: "WI-203"}), (ds:DocumentSection {id: "DS-004"}) CREATE (wi)-[:IMPLEMENTS {confidence: 0.96}]->(ds);
MATCH (wi:WorkItem {id: "WI-203"}), (ds:DocumentSection {id: "DS-005"}) CREATE (wi)-[:IMPLEMENTS {confidence: 0.88}]->(ds);
MATCH (wi:WorkItem {id: "WI-204"}), (ds:DocumentSection {id: "DS-006"}) CREATE (wi)-[:IMPLEMENTS {confidence: 0.92}]->(ds);
MATCH (wi:WorkItem {id: "WI-208"}), (ds:DocumentSection {id: "DS-007"}) CREATE (wi)-[:IMPLEMENTS {confidence: 0.97}]->(ds);
MATCH (wi:WorkItem {id: "WI-207"}), (ds:DocumentSection {id: "DS-004"}) CREATE (wi)-[:IMPLEMENTS {confidence: 0.65}]->(ds);

// WorkItem → PullRequest
MATCH (wi:WorkItem {id: "WI-201"}), (pr:PullRequest {id: "PR-450"}) CREATE (wi)-[:LINKED_TO]->(pr);
MATCH (wi:WorkItem {id: "WI-202"}), (pr:PullRequest {id: "PR-451"}) CREATE (wi)-[:LINKED_TO]->(pr);
MATCH (wi:WorkItem {id: "WI-205"}), (pr:PullRequest {id: "PR-452"}) CREATE (wi)-[:LINKED_TO]->(pr);
MATCH (wi:WorkItem {id: "WI-203"}), (pr:PullRequest {id: "PR-453"}) CREATE (wi)-[:LINKED_TO]->(pr);
MATCH (wi:WorkItem {id: "WI-209"}), (pr:PullRequest {id: "PR-454"}) CREATE (wi)-[:LINKED_TO]->(pr);
MATCH (wi:WorkItem {id: "WI-207"}), (pr:PullRequest {id: "PR-455"}) CREATE (wi)-[:LINKED_TO]->(pr);

// PullRequest → Commit
MATCH (pr:PullRequest {id: "PR-450"}), (c:Commit {hash: "a3f2c9d"}) CREATE (pr)-[:CONTAINS_COMMIT]->(c);
MATCH (pr:PullRequest {id: "PR-450"}), (c:Commit {hash: "b7e4a1f"}) CREATE (pr)-[:CONTAINS_COMMIT]->(c);
MATCH (pr:PullRequest {id: "PR-451"}), (c:Commit {hash: "c9d3f2e"}) CREATE (pr)-[:CONTAINS_COMMIT]->(c);
MATCH (pr:PullRequest {id: "PR-452"}), (c:Commit {hash: "d1a8b3c"}) CREATE (pr)-[:CONTAINS_COMMIT]->(c);
MATCH (pr:PullRequest {id: "PR-453"}), (c:Commit {hash: "e5f7c2d"}) CREATE (pr)-[:CONTAINS_COMMIT]->(c);
MATCH (pr:PullRequest {id: "PR-454"}), (c:Commit {hash: "f2b9a4e"}) CREATE (pr)-[:CONTAINS_COMMIT]->(c);
MATCH (pr:PullRequest {id: "PR-455"}), (c:Commit {hash: "g8c1d5f"}) CREATE (pr)-[:CONTAINS_COMMIT]->(c);

// Commit → File
MATCH (c:Commit {hash: "a3f2c9d"}), (f:File {name: "AuthService.cs"}) CREATE (c)-[:CHANGED_FILE]->(f);
MATCH (c:Commit {hash: "b7e4a1f"}), (f:File {name: "TokenService.cs"}) CREATE (c)-[:CHANGED_FILE]->(f);
MATCH (c:Commit {hash: "c9d3f2e"}), (f:File {name: "MFAService.cs"}) CREATE (c)-[:CHANGED_FILE]->(f);
MATCH (c:Commit {hash: "d1a8b3c"}), (f:File {name: "AuthService.cs"}) CREATE (c)-[:CHANGED_FILE]->(f);
MATCH (c:Commit {hash: "e5f7c2d"}), (f:File {name: "PaymentService.cs"}) CREATE (c)-[:CHANGED_FILE]->(f);
MATCH (c:Commit {hash: "f2b9a4e"}), (f:File {name: "TokenService.cs"}) CREATE (c)-[:CHANGED_FILE]->(f);
MATCH (c:Commit {hash: "g8c1d5f"}), (f:File {name: "EncryptionService.cs"}) CREATE (c)-[:CHANGED_FILE]->(f);

// File → Class
MATCH (f:File {name: "AuthService.cs"}), (c:Class {name: "AuthService"}) CREATE (f)-[:CONTAINS]->(c);
MATCH (f:File {name: "PaymentService.cs"}), (c:Class {name: "PaymentService"}) CREATE (f)-[:CONTAINS]->(c);
MATCH (f:File {name: "UserProfileService.cs"}), (c:Class {name: "UserProfileService"}) CREATE (f)-[:CONTAINS]->(c);
MATCH (f:File {name: "AuthController.cs"}), (c:Class {name: "AuthController"}) CREATE (f)-[:CONTAINS]->(c);
MATCH (f:File {name: "PaymentController.cs"}), (c:Class {name: "PaymentController"}) CREATE (f)-[:CONTAINS]->(c);
MATCH (f:File {name: "RateLimitMiddleware.cs"}), (c:Class {name: "RateLimitMiddleware"}) CREATE (f)-[:CONTAINS]->(c);
MATCH (f:File {name: "TokenService.cs"}), (c:Class {name: "TokenService"}) CREATE (f)-[:CONTAINS]->(c);
MATCH (f:File {name: "MFAService.cs"}), (c:Class {name: "MFAService"}) CREATE (f)-[:CONTAINS]->(c);
MATCH (f:File {name: "NotificationService.cs"}), (c:Class {name: "NotificationService"}) CREATE (f)-[:CONTAINS]->(c);
MATCH (f:File {name: "FraudDetectionService.cs"}), (c:Class {name: "FraudDetectionService"}) CREATE (f)-[:CONTAINS]->(c);
MATCH (f:File {name: "EncryptionService.cs"}), (c:Class {name: "EncryptionService"}) CREATE (f)-[:CONTAINS]->(c);

// Class → Method
MATCH (c:Class {name: "AuthService"}), (m:Method {name: "authenticate"}) CREATE (c)-[:CONTAINS]->(m);
MATCH (c:Class {name: "AuthService"}), (m:Method {name: "checkLockout"}) CREATE (c)-[:CONTAINS]->(m);
MATCH (c:Class {name: "TokenService"}), (m:Method {name: "validateToken"}) CREATE (c)-[:CONTAINS]->(m);
MATCH (c:Class {name: "TokenService"}), (m:Method {name: "generateToken"}) CREATE (c)-[:CONTAINS]->(m);
MATCH (c:Class {name: "TokenService"}), (m:Method {name: "refreshToken"}) CREATE (c)-[:CONTAINS]->(m);
MATCH (c:Class {name: "PaymentService"}), (m:Method {name: "processPayment"}) CREATE (c)-[:CONTAINS]->(m);
MATCH (c:Class {name: "PaymentService"}), (m:Method {name: "processRefund"}) CREATE (c)-[:CONTAINS]->(m);
MATCH (c:Class {name: "PaymentService"}), (m:Method {name: "validateTransaction"}) CREATE (c)-[:CONTAINS]->(m);
MATCH (c:Class {name: "UserProfileService"}), (m:Method {name: "updateProfile"}) CREATE (c)-[:CONTAINS]->(m);
MATCH (c:Class {name: "UserProfileService"}), (m:Method {name: "deleteProfile"}) CREATE (c)-[:CONTAINS]->(m);
MATCH (c:Class {name: "AuthController"}), (m:Method {name: "handleLogin"}) CREATE (c)-[:CONTAINS]->(m);
MATCH (c:Class {name: "AuthController"}), (m:Method {name: "handleMFA"}) CREATE (c)-[:CONTAINS]->(m);
MATCH (c:Class {name: "RateLimitMiddleware"}), (m:Method {name: "checkRateLimit"}) CREATE (c)-[:CONTAINS]->(m);
MATCH (c:Class {name: "MFAService"}), (m:Method {name: "sendOTP"}) CREATE (c)-[:CONTAINS]->(m);
MATCH (c:Class {name: "MFAService"}), (m:Method {name: "verifyOTP"}) CREATE (c)-[:CONTAINS]->(m);
MATCH (c:Class {name: "FraudDetectionService"}), (m:Method {name: "calculateFraudScore"}) CREATE (c)-[:CONTAINS]->(m);
MATCH (c:Class {name: "EncryptionService"}), (m:Method {name: "encryptPaymentToken"}) CREATE (c)-[:CONTAINS]->(m);
MATCH (c:Class {name: "EncryptionService"}), (m:Method {name: "migrateEncryption"}) CREATE (c)-[:CONTAINS]->(m);

// Method → Method (CALLS)
MATCH (m1:Method {name: "handleLogin"}), (m2:Method {name: "authenticate"}) CREATE (m1)-[:CALLS]->(m2);
MATCH (m1:Method {name: "authenticate"}), (m2:Method {name: "checkLockout"}) CREATE (m1)-[:CALLS]->(m2);
MATCH (m1:Method {name: "authenticate"}), (m2:Method {name: "generateToken"}) CREATE (m1)-[:CALLS]->(m2);
MATCH (m1:Method {name: "handleMFA"}), (m2:Method {name: "verifyOTP"}) CREATE (m1)-[:CALLS]->(m2);
MATCH (m1:Method {name: "processPayment"}), (m2:Method {name: "validateTransaction"}) CREATE (m1)-[:CALLS]->(m2);
MATCH (m1:Method {name: "processPayment"}), (m2:Method {name: "encryptPaymentToken"}) CREATE (m1)-[:CALLS]->(m2);
MATCH (m1:Method {name: "validateTransaction"}), (m2:Method {name: "calculateFraudScore"}) CREATE (m1)-[:CALLS]->(m2);
MATCH (m1:Method {name: "refreshToken"}), (m2:Method {name: "validateToken"}) CREATE (m1)-[:CALLS]->(m2);

// Method → DatabaseTable (USES_TABLE)
MATCH (m:Method {name: "authenticate"}), (t:DatabaseTable {name: "Users"}) CREATE (m)-[:USES_TABLE]->(t);
MATCH (m:Method {name: "processPayment"}), (t:DatabaseTable {name: "Transactions"}) CREATE (m)-[:USES_TABLE]->(t);
MATCH (m:Method {name: "generateToken"}), (t:DatabaseTable {name: "Sessions"}) CREATE (m)-[:USES_TABLE]->(t);
MATCH (m:Method {name: "updateProfile"}), (t:DatabaseTable {name: "Users"}) CREATE (m)-[:USES_TABLE]->(t);

// Method → UnitTest (TESTED_BY)
MATCH (m:Method {name: "authenticate"}), (ut:UnitTest {name: "test_authenticate_valid_credentials"}) CREATE (m)-[:TESTED_BY]->(ut);
MATCH (m:Method {name: "authenticate"}), (ut:UnitTest {name: "test_authenticate_invalid_password"}) CREATE (m)-[:TESTED_BY]->(ut);
MATCH (m:Method {name: "checkLockout"}), (ut:UnitTest {name: "test_account_lockout_after_3_attempts"}) CREATE (m)-[:TESTED_BY]->(ut);
MATCH (m:Method {name: "generateToken"}), (ut:UnitTest {name: "test_token_generation"}) CREATE (m)-[:TESTED_BY]->(ut);
MATCH (m:Method {name: "refreshToken"}), (ut:UnitTest {name: "test_token_refresh"}) CREATE (m)-[:TESTED_BY]->(ut);
MATCH (m:Method {name: "processPayment"}), (ut:UnitTest {name: "test_process_payment_success"}) CREATE (m)-[:TESTED_BY]->(ut);
MATCH (m:Method {name: "processPayment"}), (ut:UnitTest {name: "test_process_payment_insufficient_funds"}) CREATE (m)-[:TESTED_BY]->(ut);
MATCH (m:Method {name: "validateTransaction"}), (ut:UnitTest {name: "test_validate_transaction_amount"}) CREATE (m)-[:TESTED_BY]->(ut);
MATCH (m:Method {name: "processRefund"}), (ut:UnitTest {name: "test_refund_processing"}) CREATE (m)-[:TESTED_BY]->(ut);
MATCH (m:Method {name: "updateProfile"}), (ut:UnitTest {name: "test_update_profile_valid"}) CREATE (m)-[:TESTED_BY]->(ut);
MATCH (m:Method {name: "deleteProfile"}), (ut:UnitTest {name: "test_soft_delete_profile"}) CREATE (m)-[:TESTED_BY]->(ut);
MATCH (m:Method {name: "sendOTP"}), (ut:UnitTest {name: "test_otp_generation"}) CREATE (m)-[:TESTED_BY]->(ut);
MATCH (m:Method {name: "verifyOTP"}), (ut:UnitTest {name: "test_otp_expiry"}) CREATE (m)-[:TESTED_BY]->(ut);
MATCH (m:Method {name: "checkRateLimit"}), (ut:UnitTest {name: "test_rate_limit_enforcement"}) CREATE (m)-[:TESTED_BY]->(ut);

// Method → SecurityFinding
MATCH (m:Method {name: "authenticate"}), (sf:SecurityFinding {rule_id: "SQL_INJECTION"}) CREATE (m)-[:HAS_FINDING]->(sf);
MATCH (m:Method {name: "processPayment"}), (sf:SecurityFinding {rule_id: "HARDCODED_SECRET"}) CREATE (m)-[:HAS_FINDING]->(sf);
MATCH (m:Method {name: "updateProfile"}), (sf:SecurityFinding {rule_id: "MISSING_INPUT_VALIDATION"}) CREATE (m)-[:HAS_FINDING]->(sf);
MATCH (m:Method {name: "encryptPaymentToken"}), (sf:SecurityFinding {rule_id: "WEAK_ENCRYPTION"}) CREATE (m)-[:HAS_FINDING]->(sf);
MATCH (m:Method {name: "processRefund"}), (sf:SecurityFinding {rule_id: "INSECURE_DESERIALIZATION"}) CREATE (m)-[:HAS_FINDING]->(sf);
MATCH (m:Method {name: "handleLogin"}), (sf:SecurityFinding {rule_id: "XSS_REFLECTED"}) CREATE (m)-[:HAS_FINDING]->(sf);

// Method → Flow (PART_OF_FLOW with position)
MATCH (m:Method {name: "handleLogin"}), (f:Flow {flow_id: "F-001"}) CREATE (m)-[:PART_OF_FLOW {position: 0}]->(f);
MATCH (m:Method {name: "authenticate"}), (f:Flow {flow_id: "F-001"}) CREATE (m)-[:PART_OF_FLOW {position: 1}]->(f);
MATCH (m:Method {name: "generateToken"}), (f:Flow {flow_id: "F-001"}) CREATE (m)-[:PART_OF_FLOW {position: 2}]->(f);
MATCH (m:Method {name: "handleMFA"}), (f:Flow {flow_id: "F-002"}) CREATE (m)-[:PART_OF_FLOW {position: 0}]->(f);
MATCH (m:Method {name: "verifyOTP"}), (f:Flow {flow_id: "F-002"}) CREATE (m)-[:PART_OF_FLOW {position: 1}]->(f);
MATCH (m:Method {name: "authenticate"}), (f:Flow {flow_id: "F-002"}) CREATE (m)-[:PART_OF_FLOW {position: 2}]->(f);
MATCH (m:Method {name: "processPayment"}), (f:Flow {flow_id: "F-003"}) CREATE (m)-[:PART_OF_FLOW {position: 0}]->(f);
MATCH (m:Method {name: "encryptPaymentToken"}), (f:Flow {flow_id: "F-003"}) CREATE (m)-[:PART_OF_FLOW {position: 1}]->(f);
MATCH (m:Method {name: "validateTransaction"}), (f:Flow {flow_id: "F-004"}) CREATE (m)-[:PART_OF_FLOW {position: 0}]->(f);
MATCH (m:Method {name: "calculateFraudScore"}), (f:Flow {flow_id: "F-004"}) CREATE (m)-[:PART_OF_FLOW {position: 1}]->(f);

// Flow → FlowMetric
MATCH (f:Flow {flow_id: "F-001"}), (fm:FlowMetric {time_window: "2026-05-27T10:00"}) CREATE (f)-[:HAS_METRIC]->(fm);
MATCH (f:Flow {flow_id: "F-001"}), (fm:FlowMetric {time_window: "2026-05-27T11:00"}) CREATE (f)-[:HAS_METRIC]->(fm);
MATCH (f:Flow {flow_id: "F-001"}), (fm:FlowMetric {time_window: "2026-05-27T12:00"}) CREATE (f)-[:HAS_METRIC]->(fm);
MATCH (f:Flow {flow_id: "F-001"}), (fm:FlowMetric {time_window: "2026-05-27T13:00"}) CREATE (f)-[:HAS_METRIC]->(fm);
MATCH (f:Flow {flow_id: "F-003"}), (fm:FlowMetric {time_window: "2026-05-28T10:00"}) CREATE (f)-[:HAS_METRIC]->(fm);
MATCH (f:Flow {flow_id: "F-003"}), (fm:FlowMetric {time_window: "2026-05-28T11:00"}) CREATE (f)-[:HAS_METRIC]->(fm);
MATCH (f:Flow {flow_id: "F-003"}), (fm:FlowMetric {time_window: "2026-05-28T12:00"}) CREATE (f)-[:HAS_METRIC]->(fm);

// Incident → Flow
MATCH (inc:Incident {id: "INC-2026-089"}), (f:Flow {flow_id: "F-001"}) CREATE (inc)-[:TRACED_TO]->(f);
MATCH (inc:Incident {id: "INC-2026-092"}), (f:Flow {flow_id: "F-003"}) CREATE (inc)-[:TRACED_TO]->(f);

// Iteration → Release
MATCH (iter:Iteration {name: "Sprint 23"}), (r:Release {version: "2.3.0"}) CREATE (iter)-[:INCLUDES_RELEASE]->(r);
MATCH (iter:Iteration {name: "Sprint 24"}), (r:Release {version: "2.4.0"}) CREATE (iter)-[:INCLUDES_RELEASE]->(r);

// Repository → File
MATCH (repo:Repository {name: "securebank-api"}), (f:File) CREATE (repo)-[:CONTAINS_FILE]->(f);
