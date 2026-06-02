package omnibus.release

import rego.v1

default allow := false
default reason := "Release gate evaluation pending"

allow if {
    input.all_tests_passed == true
    input.security_gate_passed == true
    input.qa_approved == true
}

reason := "BLOCKED: All tests must pass before release" if {
    not input.all_tests_passed
}

reason := "BLOCKED: Security gate must pass before release" if {
    input.all_tests_passed == true
    not input.security_gate_passed
}

reason := "BLOCKED: QA approval required for release" if {
    input.all_tests_passed == true
    input.security_gate_passed == true
    not input.qa_approved
}

reason := "Release gate passed — all checks cleared" if {
    input.all_tests_passed == true
    input.security_gate_passed == true
    input.qa_approved == true
}
