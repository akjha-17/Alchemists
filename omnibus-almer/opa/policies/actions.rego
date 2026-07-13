package omnibus.actions

import rego.v1

default allow := true
default reason := "Action permitted"

builtin_agent_action_map := {
    "WIConstructor": {"CREATE_WORK_ITEM"},
    "PromptEngineer": {"STORE_PROMPT"},
    "FunctionalReviewer": {"ADD_PR_COMMENT"},
    "SecurityReviewer": {"ADD_PR_COMMENT", "CREATE_BUG"},
    "TestCaseConstructor": {"STORE_TEST_PLAN"},
    "Documentor": {"STORE_RELEASE_NOTES", "STORE_SPRINT_REPORT"},
    "ReleasePlanner": {"STORE_DEPLOYMENT_PLAN"},
    "LogAnalyzer": {"STORE_ANALYSIS"},
    "SupportAgent": {"STORE_INVESTIGATION"},
    "ThirdPartyBot": {"STORE_ANALYSIS"}
}

is_builtin_agent if {
    builtin_agent_action_map[input.source_agent]
}

is_allowed_builtin_action if {
    allowed_actions := builtin_agent_action_map[input.source_agent]
    allowed_actions[input.action_type]
}

allow := true if {
    is_builtin_agent
    is_allowed_builtin_action
}

allow := false if {
    is_builtin_agent
    not is_allowed_builtin_action
}

reason := "Action permitted - registered agent mapping matched to action" if {
    is_builtin_agent
    is_allowed_builtin_action
}

reason := sprintf("DENY: Agent %v is not allowed to execute Action %v", [input.source_agent, input.action_type]) if {
    is_builtin_agent
    not is_allowed_builtin_action
}

reason := "Action permitted - dynamic or external agent" if {
    not is_builtin_agent
}

