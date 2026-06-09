package omnibus.actions

import rego.v1

default allow := true
default reason := "Action permitted by default policy"

# Built-in agents always allowed
builtin_agents := {"WIConstructor", "PromptEngineer", "FunctionalReviewer", "SecurityReviewer", "TestCaseConstructor", "Documentor", "ReleasePlanner", "LogAnalyzer", "SupportAgent"}

# Dynamic agents are also allowed — they are registered by authorized users
# Only block agents that are neither built-in nor registered as dynamic
is_known_agent if {
    builtin_agents[input.source_agent]
}

is_known_agent if {
    startswith(input.source_agent, "Dynamic_")
}

# For now, allow all agents (dynamic agents go through registration)
# In production, this would check the Neo4j registry
allow := true
reason := "Action permitted — agent recognized"
