package omnibus.actions

import rego.v1

default allow := true
default reason := "Action permitted by default policy"

valid_agents := {"WIConstructor", "PromptEngineer", "FunctionalReviewer", "SecurityReviewer", "TestCaseConstructor", "Documentor", "ReleasePlanner", "LogAnalyzer"}

deny if {
    not valid_agents[input.source_agent]
}

allow := false if {
    deny
}

reason := "Unknown agent — action blocked" if {
    deny
}
