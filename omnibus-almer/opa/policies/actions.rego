package omnibus.actions

import rego.v1

default allow := true
default reason := "Action permitted"

builtin_agents := {
    "WIConstructor",
    "PromptEngineer",
    "FunctionalReviewer",
    "SecurityReviewer",
    "TestCaseConstructor",
    "Documentor",
    "ReleasePlanner",
    "LogAnalyzer",
    "SupportAgent",
}

reason := "Action permitted — built-in agent" if {
    builtin_agents[input.source_agent]
}

reason := "Action permitted — dynamic agent" if {
    startswith(input.source_agent, "Dynamic_")
}

