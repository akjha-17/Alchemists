package omnibus.actions

default allow = true
default reason = "Action permitted by default policy"

# Block actions from unknown agents
deny {
    not valid_agents[input.source_agent]
}

valid_agents := {"WIConstructor", "PromptEngineer", "FunctionalReviewer", "SecurityReviewer", "TestCaseConstructor", "Documentor", "ReleasePlanner", "LogAnalyzer"}

allow = false {
    deny
}

reason = "Unknown agent — action blocked" {
    deny
}
