package omnibus.security

default allow = false
default reason = "Security gate evaluation pending"

# Allow if no critical vulnerabilities
allow {
    input.critical_vulnerabilities == 0
}

# Deny if critical vulnerabilities exist
reason = "BLOCKED: Critical security vulnerabilities detected. Fix required before deployment." {
    input.critical_vulnerabilities > 0
}

reason = "Security gate passed — no critical vulnerabilities" {
    input.critical_vulnerabilities == 0
}
