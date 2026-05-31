from agents import Agent 
from Config.Gemini_config import Gemini_Model


Assistant =Agent(
    name="Assistant",
    instructions="""A simple helfull assistant which answers questions""",
    model=Gemini_Model

) 
