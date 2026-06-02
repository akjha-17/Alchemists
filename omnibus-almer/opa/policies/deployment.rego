package omnibus.deployment

import rego.v1

default allow := false
default reason := "Deployment gate evaluation pending"

allow if {
    input.qa_approved == true
    input.security_gate_passed == true
}

reason := "BLOCKED: QA approval required before deployment" if {
    not input.qa_approved
}

reason := "BLOCKED: Security gate must pass before deployment" if {
    input.qa_approved == true
    not input.security_gate_passed
}

reason := "Deployment gate passed — QA approved and security cleared" if {
    input.qa_approved == true
    input.security_gate_passed == true
}
