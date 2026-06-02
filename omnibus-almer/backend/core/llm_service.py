import openai
import logging
from config import settings

logger = logging.getLogger(__name__)


class LLMService:
    def __init__(self):
        self.azure_client = None
        self.openai_client = None
        self.provider = "mock"

        # Prefer Azure OpenAI when configured
        if settings.AZURE_OPENAI_API_KEY and settings.AZURE_OPENAI_ENDPOINT and settings.AZURE_OPENAI_DEPLOYMENT:
            try:
                self.azure_client = openai.AzureOpenAI(
                    api_key=settings.AZURE_OPENAI_API_KEY,
                    azure_endpoint=settings.AZURE_OPENAI_ENDPOINT,
                    api_version=settings.AZURE_OPENAI_API_VERSION,
                )
                self.provider = "azure"
                logger.info("LLM provider: Azure OpenAI (deployment=%s)", settings.AZURE_OPENAI_DEPLOYMENT)
            except Exception as e:
                logger.warning("Azure OpenAI init failed: %s", e)

        # Fallback to standard OpenAI
        if not self.azure_client and settings.OPENAI_API_KEY:
            try:
                self.openai_client = openai.OpenAI(api_key=settings.OPENAI_API_KEY)
                self.provider = "openai"
                logger.info("LLM provider: OpenAI (model=%s)", settings.OPENAI_MODEL)
            except Exception as e:
                logger.warning("OpenAI init failed: %s", e)

        if self.provider == "mock":
            logger.warning("LLM provider: MOCK — no API key configured")

    async def generate(self, system_prompt: str, user_prompt: str, temperature: float = 0.3) -> dict:
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]

        # Try Azure first
        if self.azure_client:
            try:
                response = self.azure_client.chat.completions.create(
                    model=settings.AZURE_OPENAI_DEPLOYMENT,
                    messages=messages,
                    temperature=temperature,
                )
                return {
                    "response": response.choices[0].message.content,
                    "tokens": {
                        "input": response.usage.prompt_tokens,
                        "output": response.usage.completion_tokens,
                    },
                    "model": f"azure/{settings.AZURE_OPENAI_DEPLOYMENT}",
                }
            except Exception as e:
                logger.warning("Azure call failed (%s), falling back to OpenAI/mock", e)

        # Try OpenAI
        if self.openai_client:
            try:
                response = self.openai_client.chat.completions.create(
                    model=settings.OPENAI_MODEL,
                    messages=messages,
                    temperature=temperature,
                )
                return {
                    "response": response.choices[0].message.content,
                    "tokens": {
                        "input": response.usage.prompt_tokens,
                        "output": response.usage.completion_tokens,
                    },
                    "model": settings.OPENAI_MODEL,
                }
            except Exception as e:
                logger.warning("OpenAI call failed (%s), falling back to mock", e)

        # Mock fallback
        return {
            "response": self._mock_response(user_prompt),
            "tokens": {"input": 0, "output": 0},
            "model": "mock",
        }

    def _mock_response(self, prompt: str) -> str:
        """Provide realistic mock responses when no API key is configured."""
        if "work item" in prompt.lower() or "feature" in prompt.lower():
            return """## Generated Work Items

### Epic: User Authentication System
**Type:** Epic | **Priority:** High

### Feature: Login Module
**Type:** Feature | **Priority:** High
**Description:** Implement secure login functionality with MFA support.

### User Story 1: Basic Login
**Type:** User Story | **Priority:** High
**Acceptance Criteria:**
- AC1: User can enter email and password
- AC2: System validates credentials against database
- AC3: Failed login shows error message after 3 attempts

### User Story 2: Multi-Factor Authentication
**Type:** User Story | **Priority:** Medium
**Acceptance Criteria:**
- AC1: User receives OTP via registered email
- AC2: OTP expires after 5 minutes
- AC3: User can choose SMS or email for OTP

### Task 1: Implement LoginService class
**Type:** Task | **Estimated Hours:** 8
**Description:** Create LoginService with authenticate() and validateToken() methods.

### Task 2: Create Login UI Component
**Type:** Task | **Estimated Hours:** 4
**Description:** React login form with validation and error states."""

        if "security" in prompt.lower() or "vulnerability" in prompt.lower():
            return """## Security Analysis Report

### Critical Findings
1. **SQL Injection in LoginService.authenticate()** (Critical)
   - Line 45: Direct string concatenation in SQL query
   - Fix: Use parameterized queries via ORM
   
2. **Hardcoded API Key in PaymentGateway.processPayment()** (High)
   - Line 12: API key stored as string literal
   - Fix: Move to environment variables / secrets manager

### Medium Findings
3. **Missing Input Validation in UserController.updateProfile()** (Medium)
   - No length/format validation on user input
   - Fix: Add Pydantic validation schema

### Recommendation
Block deployment until Critical findings are resolved. Estimated fix time: 4 hours."""

        if "test" in prompt.lower():
            return """## Test Plan

### Test Suite: Authentication Module

| # | Test Case | Type | Priority | AC Coverage |
|---|-----------|------|----------|-------------|
| 1 | Valid login with correct credentials | Positive | High | AC1, AC2 |
| 2 | Invalid login with wrong password | Negative | High | AC3 |
| 3 | Account lockout after 3 failed attempts | Negative | High | AC3 |
| 4 | Session token expiry after 30min | Edge Case | Medium | AC2 |
| 5 | SQL injection attempt in email field | Security | Critical | AC1 |
| 6 | MFA OTP validation within 5 minutes | Positive | High | AC2 (MFA) |
| 7 | Expired OTP rejection | Negative | Medium | AC3 (MFA) |

### Coverage Matrix
- AC1 (Login Form): Covered by Tests 1, 5
- AC2 (Credential Validation): Covered by Tests 1, 2, 4
- AC3 (Error Handling): Covered by Tests 2, 3
- MFA AC1 (OTP Delivery): NOT COVERED ⚠️"""

        if "release" in prompt.lower() or "deployment" in prompt.lower():
            return """## Deployment Plan — Sprint 24 Release

### Release Version: 2.4.0
### Target Date: 2026-06-15

### Changed Components
| Component | Files Changed | Risk Level |
|-----------|--------------|------------|
| AuthService | 3 files | High (security-sensitive) |
| PaymentModule | 2 files | Critical |
| UserProfile | 1 file | Low |

### Deployment Sequence
1. **Stage 1 (Dev):** All components → Pipeline: `build-dev-all`
2. **Stage 2 (QA):** Full regression suite → Pipeline: `deploy-qa`
3. **Stage 3 (UAT):** Business validation → Manual approval gate
4. **Stage 4 (Prod):** Blue-green deployment → Pipeline: `deploy-prod-bg`

### Rollback Plan
- Feature flags: `auth-mfa-enabled`, `payment-v2-enabled`
- Database: No schema changes (backward compatible)
- Estimated rollback time: < 5 minutes"""

        if "document" in prompt.lower() or "sprint" in prompt.lower():
            return """## Sprint 24 Report

### Sprint Goal: Implement User Authentication & Payment Security Hardening
**Status:** ✅ Completed (92% of planned points)

### Completed Work Items
| WI | Title | Type | Points |
|----|-------|------|--------|
| WI-201 | Login Module Implementation | Feature | 8 |
| WI-202 | MFA Integration | Story | 5 |
| WI-205 | Fix SQL Injection in Auth | Bug | 3 |
| WI-207 | Payment Encryption Upgrade | Story | 5 |

### Carried Over
| WI | Title | Reason |
|----|-------|--------|
| WI-206 | OAuth2 SSO Integration | Dependency on Identity Provider setup |

### Documentation Updates Required
- **Authentication SOP** — Section 3.2 (Login Flow) needs update for MFA
- **API Reference** — New endpoints: POST /auth/mfa/verify, POST /auth/mfa/resend
- **Architecture Decision Record** — ADR-015: MFA Provider Selection"""

        if "log" in prompt.lower() or "flow" in prompt.lower() or "incident" in prompt.lower():
            return """## Log Analysis Report

### Flow Fragility Analysis (Last 7 Days)

| Flow | Path | Calls | Exceptions | Fragility Score |
|------|------|-------|------------|-----------------|
| F-001 | LoginService→AuthDB→TokenGen | 12,450 | 234 | 0.82 (HIGH) |
| F-003 | PaymentGW→BankAPI→LedgerWrite | 8,200 | 156 | 0.74 (HIGH) |
| F-007 | UserProfile→CacheLayer→DB | 45,000 | 12 | 0.08 (LOW) |

### Anomaly Detection
- **Spike detected:** F-001 exception rate increased 340% after deployment v2.3.8
- **Correlation:** Matches commit `a3f2c9d` (LoginService refactor)
- **Recommendation:** Investigate connection pool exhaustion in AuthDB

### Incident Correlation
- INC-2024-089 (P1 Login Outage) → Traced to Flow F-001
- Root Cause: Connection pool limit (max=10) hit during peak traffic"""

        if "review" in prompt.lower() or "coverage" in prompt.lower():
            return """## Functional Review — PR #456

### Acceptance Criteria Coverage Matrix

| AC | Description | Covered By | Status |
|----|-------------|-----------|--------|
| AC1 | User can enter email and password | `LoginForm.handleSubmit()` | ✅ COVERED |
| AC2 | System validates credentials | `AuthService.authenticate()` | ✅ COVERED |
| AC3 | Error after 3 failed attempts | `AuthService.checkLockout()` | ✅ COVERED |
| AC4 | Session token generated on success | — | ⚠️ NOT COVERED |

### Test Coverage Check
| Method Changed | Has Test Update? | Risk |
|---------------|-----------------|------|
| `authenticate()` | ✅ Yes | Low |
| `checkLockout()` | ✅ Yes | Low |
| `generateToken()` | ❌ No | HIGH |

### Verdict
**2 risks identified.** AC4 has no implementation in this PR. `generateToken()` was modified but test was not updated."""

        return "Agent execution completed successfully. Results stored."


llm_service = LLMService()
