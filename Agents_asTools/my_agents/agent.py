from gemini_config.config import Model
from agents import Agent
from my_tools.tools import plus,multiply,divide

Assistant_agent =Agent(
name="general assistant",
instructions= """ You are a general-purpose assistant.
    You can answer any question directly in text.
    Use tools only if the question requires calculations.
    Always thank the user and invite them to use you again.
    """,
model=Model,
tools=[plus,multiply,divide],
tool_use_behavior="run_llm_again"

)

Sleeping_agent=Agent(
    name="Sleep agent",
    instructions="""
you are a assistant
""",
model= Model,
tools=[Assistant_agent.as_tool(tool_name="Assistant_agent",tool_description="This is a math tool which answer math questions")]
)

# print(Sleeping_agent.tools)