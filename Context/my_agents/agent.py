from agents import Agent  ,ModelSettings
from agents.agent import StopAtTools
from gemini_config.config import Model
from my_tools.tools import get_age,get_food
# get_food,
from instructions.dynamic import dynamic_instruction
from schema.schemaa import Data,Tool_schema


Assistant = Agent[Data](
    name="Assistant",
    instructions=dynamic_instruction,
    model=Model,
    tools=[get_age,get_food],
   tool_use_behavior=StopAtTools(stop_at_tool_names=["get_food"]),
#    model_settings=ModelSettings(tool_choice="get_age")

    # get_food
    
)
# print(Assistant.tools)
for para in Assistant.tools:
    print(para.params_json_schema)