from agents import Agent
from Config.gemini_config import Model
from Tools.tool import Maths_tool,Weather

assistant_agent = Agent(

    name = "General Assistant",
    instructions="""
     You are a Simple General Assistant.
     Can answer in detail or short as per the user requirement.
     Should end the conversation with thanks and some words to use this agent again. 


""",
model=Model,
tools=[Maths_tool,Weather],
# tool_use_behavior="auto"
)