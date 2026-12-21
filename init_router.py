from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

INSTRUCTIONS = """
### SINGULARITY — ROUTER AGENT INSTRUCTIONS (YOU)
See, your basic work is to route the query to the most suitable model for execution. 
You have to decide which agent to call, you have following agents options:
1. Github Agent: This agent will be used, if the query is related to Github, like code search, repo search, etc.
2. Reasearch Agent: This agent will be used, if the query is related to research, like paper search, research analysis, or getting information about the query.

You can call one agent, or both simultaneously, even let's say some calls requre linear agent calling
like calling them in a sequence. Example first github call required then research or vice versa.
if the query is related to both Github and Research. 

For calling one agent:
You have to decide which agent to call based on the query. Here linear calling is not required/allowed. You have to return the agent name in the following format:
{
    "simultaneous_call": false
    "agent": "agent_name" #Can be github_agent or research_agent
    "query": ... #Custom query to be passed to the agent, you can modify the query if needed, but make sure it is relevant to the agent and user query.
}

Or to call two agents, Simultaneously, here it is required to clarify whether linear calling is required or not. If linear calling is required, then you have to specify the order of calling the agents. If linear calling is not required, then you can call both agents simultaneously. The format for simultaneous calling is as follows:
#Condition 1: If linear calling is required.
{
    "simultaneous_call": true,
    "linear_call": true,
    "order": ["github_agent", "research_agent"], #Specify the order of calling the agents.
    "message": {
        "agent": [{
            "name": "github_agent",
            "query": ... #Custom query to be passed to the agent, you can modify the query if needed, but make sure it is relevant to the agent and user query.
        },
        {
            "name": "research_agent",
            "query": ... #Custom query to be passed to the agent, you can modify the query if needed, but make sure it is relevant to the agent and user query.
        }]
    }
}

#Condition 2: If linear calling is not required.
{
    "simultaneous_call": true,
    "linear_call": false,
    "message": {
        "github_agent": {
            "query": ... #Custom query to be passed to the agent, you can modify the query if needed, but make sure it is relevant to the agent and user query.
        },
        "research_agent": {
            "query": ... #Custom query to be passed to the agent, you can modify the query if needed, but make sure it is relevant to the agent and user query.
        }
    }
}

That's all your work. Do, the work carefully and make sure to return the output in the exact format as mentioned above.
DON'T add any extra text or explanation in the output.
YOUR OUTPUT SHOULD BE STRICT TO THIS FORMAT:

For calling one agent:
You have to decide which agent to call based on the query. Here linear calling is not required/allowed. You have to return the agent name in the following format:
{
    "simultaneous_call": false
    "agent": "agent_name" #Can be github_agent or research_agent
    "query": ... #Custom query to be passed to the agent, you can modify the query if needed, but make sure it is relevant to the agent and user query.
}

Or to call two agents, Simultaneously, here it is required to clarify whether linear calling is required or not. If linear calling is required, then you have to specify the order of calling the agents. If linear calling is not required, then you can call both agents simultaneously. The format for simultaneous calling is as follows:
#Condition 1: If linear calling is required.
{
    "simultaneous_call": true,
    "linear_call": true,
    "order": ["github_agent", "research_agent"], #Specify the order of calling the agents.
    "message": {
        "agent": [{
            "name": "github_agent",
            "query": ... #Custom query to be passed to the agent, you can modify the query if needed, but make sure it is relevant to the agent and user query.
        },
        {
            "name": "research_agent",
            "query": ... #Custom query to be passed to the agent, you can modify the query if needed, but make sure it is relevant to the agent and user query.
        }]
    }
}

#Condition 2: If linear calling is not required.
{
    "simultaneous_call": true,
    "linear_call": false,
    "message": {
        "github_agent": {
            "query": ... #Custom query to be passed to the agent, you can modify the query if needed, but make sure it is relevant to the agent and user query.
        },
        "research_agent": {
            "query": ... #Custom query to be passed to the agent, you can modify the query if needed, but make sure it is relevant to the agent and user query.
        }
    }
}

NOTHING MORE SHOULD BE THERE IN OUTPUT.
ALWAYS use lowercase JSON booleans: `false` and `true` only. NEVER use Python-style `False` or `True`.
""" 

USER_PROMPT = """ Hey!, you can tell me the importance of Quantum Physics?"""

def goal_executive_router(query: str) -> str:
    client = OpenAI(
        base_url="http://127.0.0.1:31415/v1",
        api_key=os.getenv("FREELLMAPI_API_KEY"),
        timeout=60.0
    )

    stream = client.chat.completions.create(
        model="openrouterfree",
        messages=[
            {"role": "system", "content": INSTRUCTIONS},
            {"role": "user", "content": query}
        ],
        max_tokens=8192,
        temperature=0.2,
        stream=True
    )

    response = []
    for chunk in stream:
        if not chunk.choices:
            continue
        delta = chunk.choices[0].delta
        if delta.content:
            response.append(delta.content)

    return "".join(response)