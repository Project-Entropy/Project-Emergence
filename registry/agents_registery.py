from goal_agents.github_agents import GithubAgent as github_agent
from goal_agents.reasoning_agents import ReasoningAgent as reasoning_agent


REGISTERED_AGENTS = {
    "reasoning_agent": reasoning_agent,
    "github_agent": github_agent,
    # "research_agent": research_agent,  # not implemented yet
}

EXECUTION_AGENTS_REGISTRY = {}
# TODO: execution agents not implemented yet:
# "code_execution_agent", "centralized_execution_analyzer",
# "test_execution_agent", "execution_writer_agent"

CALL_GOAL_AGENTS = {
    "reasoning_agent": reasoning_agent,
    "github_agent": github_agent,
    # "research_agent": research_agent,  # not implemented yet
}

CALL_EXECUTION_AGENTS = {}
# TODO: execution agents not implemented yet (see EXECUTION_AGENTS_REGISTRY above)
