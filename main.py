# ----------------------------- RUN HOOKS --------------------------------------

import os

from dotenv import load_dotenv

from agents import (
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
    Agent,
    function_tool,
    Runner, 
    RunHooks
)

from my_hooks.run_hooks import MyRunHooks

load_dotenv()

os.environ["OPENAI_API_KEY"]= os.getenv("OPENAI_API_KEY", "")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

client: AsyncOpenAI = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url=BASE_URL
)

model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=client
)

@function_tool
async def add(a: int, b:int) -> str:
    """This is a addition tool"""
    return a + b

math_agent: Agent = Agent(
    name="Helpful Math Assistant",
    instructions="You are a helpful math teacher.",
    model=model,
    tools=[add],
    handoff_description="This is a helpful math teacher"
)

agent: Agent = Agent(
    name="Helpful Assistant",
    instructions="You are a helpful assistant",
    model=model,
    handoffs=[math_agent]
)
    
result: Runner = Runner.run_sync(
    agent,
    "10+44",
    hooks=MyRunHooks()
)


print(result.final_output)

