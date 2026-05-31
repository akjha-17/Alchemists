package omnibus.testing

default allow = false
default reason = "Testing gate evaluation pending"

# Allow if coverage meets threshold
allow {
    input.coverage >= 80
}

reason = sprintf("BLOCKED: Test coverage %v%% is below required 80%% threshold", [input.coverage]) {
    input.coverage < 80
}

reason = sprintf("Testing gate passed — coverage at %v%%", [input.coverage]) {
    input.coverage >= 80
}
