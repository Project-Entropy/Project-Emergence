import time
import json
import os
from dotenv import load_dotenv

from planner import plan_execution_strategy
from init_router import goal_executive_router
from registery.agents_registery import REGISTERED_AGENTS, EXECUTION_AGENTS_REGISTRY, CALL_GOAL_AGENTS, CALL_EXECUTION_AGENTS


def main():
    query = input("Ask Anything: ")
    
    routing_decision = json.loads(goal_executive_router(query))
    call_goal_agents = CALL_GOAL_AGENTS[routing_decision["agent"]](routing_decision["query"])


if __name__ == "__main__":
    main()