import time
import json
import os
from dotenv import load_dotenv

from planner import plan_execution_strategy
from init_router import goal_executive_router
from registry.agents_registery import REGISTERED_AGENTS, EXECUTION_AGENTS_REGISTRY, CALL_GOAL_AGENTS, CALL_EXECUTION_AGENTS


def main():
    query = input("Ask Anything: ")
    
    routing_decision = json.loads(goal_executive_router(query))
    call_goal_agents = CALL_GOAL_AGENTS[routing_decision["agent"]]("\n\nROUTER MAIN WORKING QUERY" + routing_decision["query"] + "\n\nUSER QUERY (Only for Reference)" + query)

    if call_goal_agents.startswith("NOT"):
        print("Github Agent thinks that the query is NOT_RELEVANT to the github repositories.\nTOOL CALL REJECTED BY AGENT.\n...")
        
    reasoning_agent_response = CALL_GOAL_AGENTS["reasoning_agent"](call_goal_agents + "\n\nUser Query: " + query)


if __name__ == "__main__":
    main()