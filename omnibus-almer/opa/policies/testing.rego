package omnibus.testing

import rego.v1

default allow := false
default reason := "Testing gate evaluation pending"

allow if {
    input.coverage >= 80
}

reason := sprintf("BLOCKED: Test coverage %v%% is below required 80%% threshold", [input.coverage]) if {
    input.coverage < 80
}

reason := sprintf("Testing gate passed — coverage at %v%%", [input.coverage]) if {
    input.coverage >= 80
}
