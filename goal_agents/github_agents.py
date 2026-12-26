import json
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

INSTRUCTIONS = """
You are a helpfull sub-agent of a broader goal_agents system and a part of Umbrella Sigularity Agent system.
You are a specialized agent that is responsible for extracting relevent information from
github repositories, based on Input queries. And then provide the extracted Information in this format per condition:
1) If you think User's query is irrelevant to the github repositories, then you have to provide answer in one word:
NOT_RELEVANT

2) If you think User's query is relevant to the github repositories, then you have to provide the extracted information in this format:
### Requested Query:
<the query that you got>

### Extracted Information:
<the extracted information from the github repositories based on the query>
"""



def GithubAgent(github_query: str) -> str:
   client = OpenAI(
      base_url="http://127.0.0.1:31415/v1",
      api_key=os.getenv("FREELLMAPI_API_KEY"),
      timeout=60.0
   )

   stream = client.chat.completions.create(
      model="openrouterfree",
      messages=[
         {"role": "system", "content": INSTRUCTIONS},
         {"role": "user", "content": github_query}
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
         print(delta.content, end="", flush=True)

   return "".join(response)