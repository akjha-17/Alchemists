package omnibus.deployment

default allow = false
default reason = "Deployment gate evaluation pending"

# Allow only if QA approved AND security gate passed
allow {
    input.qa_approved == true
    input.security_gate_passed == true
}

reason = "BLOCKED: QA approval required before deployment" {
    not input.qa_approved
}

reason = "BLOCKED: Security gate must pass before deployment" {
    input.qa_approved == true
    not input.security_gate_passed
}

reason = "Deployment gate passed — QA approved and security cleared" {
    input.qa_approved == true
    input.security_gate_passed == true
}
