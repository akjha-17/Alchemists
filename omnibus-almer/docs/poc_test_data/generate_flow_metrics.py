import csv
import random
from datetime import date, timedelta, datetime

# ============================================================
# CONFIG
# ============================================================

START_DATE = date(2026, 2, 1)
END_DATE   = date(2026, 4, 30)

REL_002_DATE = date(2026, 2, 2)
REL_003_DATE = date(2026, 2, 16)

ENVIRONMENTS = [
    "Production US",
    "Production EU"
]

ENVIRONMENT_MULTIPLIER = {
    "Production US": 1.0,
    "Production EU": 0.7
}

# ============================================================
# FLOWS
# ============================================================

FLOWS = {

    # --------------------------------------------------------
    # CRITICAL STABLE
    # --------------------------------------------------------

    "RegisterSample-RegisterSampleService-SaveSample": {
        "profile": "critical_stable",
        "calls": (3500, 4500),
        "exceptions": (1, 5),
        "duration": (80, 140)
    },

    "RegisterSample-RegisterSampleService-ValidateSampleMetadata": {
        "profile": "critical_stable",
        "calls": (4000, 5000),
        "exceptions": (1, 6),
        "duration": (90, 150)
    },

    "EnterResults-EnterResultsService-SaveResult": {
        "profile": "critical_stable",
        "calls": (3000, 4200),
        "exceptions": (1, 5),
        "duration": (90, 160)
    },

    # --------------------------------------------------------
    # HERO REGRESSION
    # --------------------------------------------------------

    "ReleaseResults-ReleaseResultsService-PublishReportToEhr-SendEmailNotification": {
        "profile": "degrading"
    },

    "ReleaseResults-ReleaseResultsService-SendResultNotification": {
        "profile": "minor_degrading"
    },

    # --------------------------------------------------------
    # SECURITY IMPROVEMENT
    # --------------------------------------------------------

    "AuthenticateUser-GenerateChallenge": {
        "profile": "improving"
    },

    "AuthenticateUser-IssueToken": {
        "profile": "improving"
    },

    "AuthenticateUser-VerifyChallenge": {
        "profile": "improving"
    },

    # --------------------------------------------------------
    # BUG FIX IMPROVEMENTS
    # --------------------------------------------------------

    "ValidateResults-ValidateResultsService-WriteAuditEvent-SaveAuditRecord": {
        "profile": "improving"
    },

    "ApproveResults-ApproveResultsService-AuthorizeUser": {
        "profile": "improving"
    },

    # --------------------------------------------------------
    # EVERYTHING ELSE
    # --------------------------------------------------------

    "ApproveResults-ApproveResultsService-WriteAuditEvent-SaveAuditRecord": {
        "profile": "background"
    },

    "AssignLaboratory-AssignLaboratoryService-SaveSample": {
        "profile": "background"
    },

    "CreateTestOrder-SaveSample": {
        "profile": "background"
    },

    "HandleRegistrationException-WriteAuditEvent-SaveAuditRecord": {
        "profile": "background"
    },

    "ImportInstrumentResults-EnterResultsService-SaveResult": {
        "profile": "background"
    },

    "RegisterSample-RegisterSampleService-WriteAuditEvent-SaveAuditRecord": {
        "profile": "background"
    }
}

# ============================================================
# HELPERS
# ============================================================

def generate_values(profile, current_date):

    if profile == "critical_stable":

        calls = random.randint(3500, 5000)
        exceptions = random.randint(1, 6)
        avg = random.randint(80, 160)

    elif profile == "background":

        calls = random.randint(500, 1800)
        exceptions = random.randint(0, 4)
        avg = random.randint(100, 250)

    elif profile == "minor_degrading":

        calls = random.randint(3500, 4500)

        if current_date < REL_002_DATE:
            exceptions = random.randint(2, 5)
            avg = random.randint(200, 350)
        else:
            exceptions = random.randint(10, 25)
            avg = random.randint(250, 500)

    elif profile == "degrading":

        calls = random.randint(5000, 6500)

        if current_date < REL_002_DATE:
            exceptions = random.randint(2, 5)
            avg = random.randint(200, 350)
        else:
            exceptions = random.randint(60, 120)
            avg = random.randint(700, 1500)

    elif profile == "improving":

        calls = random.randint(1800, 3500)

        if current_date < REL_003_DATE:
            exceptions = random.randint(15, 35)
            avg = random.randint(180, 350)
        else:
            exceptions = random.randint(2, 8)
            avg = random.randint(80, 160)

    else:
        raise Exception("Unknown profile")

    return calls, exceptions, avg

# ============================================================
# GENERATE CSV
# ============================================================

metric_counter = 1

with open(
    "flow_metrics_daily.csv",
    "w",
    newline="",
    encoding="utf-8"
) as f:

    writer = csv.writer(f)

    writer.writerow([
        "metric_id",
        "flow_name",
        "environment_name",
        "period_type",
        "period_start",
        "period_end",
        "total_calls",
        "exception_count",
        "avg_duration_ms",
        "min_duration_ms",
        "max_duration_ms",
        "fragility_score",
        "criticality_score",
        "risk_score"
    ])

    current_date = START_DATE

    while current_date <= END_DATE:

        for flow_name, flow_def in FLOWS.items():

            for environment in ENVIRONMENTS:

                calls, exceptions, avg = generate_values(
                    flow_def["profile"],
                    current_date
                )

                multiplier = ENVIRONMENT_MULTIPLIER[environment]

                calls = int(calls * multiplier)

                min_duration = max(20, int(avg * 0.4))
                max_duration = int(avg * 3.5)

                fragility = (
                    exceptions / calls
                    if calls > 0
                    else 0.0
                )

                metric_id = f"FM-{metric_counter:06}"

                metric_counter += 1

                writer.writerow([
                    metric_id,
                    flow_name,
                    environment,
                    "DAILY",
                    f"{current_date}T00:00:00",
                    f"{current_date}T23:59:59",
                    calls,
                    exceptions,
                    avg,
                    min_duration,
                    max_duration,
                    round(fragility, 6),

                    0.0,
                    0.0
                ])

        current_date += timedelta(days=1)

print("Done")
print(f"Generated {metric_counter-1} Daily FlowMetrics")