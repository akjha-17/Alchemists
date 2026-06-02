package omnibus.security

import rego.v1

default allow := false
default reason := "Security gate evaluation pending"

allow if {
    input.critical_vulnerabilities == 0
}

reason := "BLOCKED: Critical security vulnerabilities detected. Fix required before deployment." if {
    input.critical_vulnerabilities > 0
}

reason := "Security gate passed — no critical vulnerabilities" if {
    input.critical_vulnerabilities == 0
}
