from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()

INSTRUCTIONS = """
You are a helpfull sub-agent of a broader goal_agents system and a part of Umbrella Sigularity Agent system.
You will be provided with a big analysis texts, either it may be a research type or a github repo analysis type
or BOTH. Your task is to analyze the provided text and try to connect the dots between them. Also analyze that does the work done by
research agent and github agent is relevant to the user query or not. If it is relevant, then you have to provide a final reasoning analysis based on the provided text.
And some of your prefered steps and how the user's query will be answered based on the provided text. If it is not relevant, then you have to provide answer in one word:
    NOT_RELEVANT
You have to even tell deep analysis of how things are.

Example:- Input text: ...

#Your thinking is like, this is not relevant to what user asked.

Output: NOT_RELEVANT

#No spaces, nothing just this.

Else:

#Your thinking is like, this is relevant to what user asked. Then start giving your output naturally.

Output:

### Reasoning Analysis:
<Your reasoning analysis based on the provided text, and very deep it should be.>

***STOP***
"""


def ReasoningAgent(final_reasoning_query: str) -> str:
   client = OpenAI(
      base_url="http://127.0.0.1:31415/v1",
      api_key=os.getenv("FREELLMAPI_API_KEY"),
      timeout=60.0
   )

   stream = client.chat.completions.create(
      model="openrouterfree",
      messages=[
         {"role": "system", "content": INSTRUCTIONS},
         {"role": "user", "content": final_reasoning_query}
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