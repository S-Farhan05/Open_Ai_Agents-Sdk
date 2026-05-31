from agents import Agent ,handoff
from Config.Gemini_config import Gemini_Model
from my_tools.tool import plus ,youtube 
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX
from databasedata.contextdata import data ,Type ,validate
from agents.extensions import handoff_filters

math_assistant=Agent(
  name="math_assistant",
  instructions=f"""{RECOMMENDED_PROMPT_PREFIX}
  Simple Agent for math questions
  you must answer question of other maths poblems as well that cantt be done with tools
  """,
  model=Gemini_Model,
  tools=[plus],
  handoff_description="A simple assistant of maths"
)
# handoff from main to customize real agent
math_teacher = handoff(
    agent=math_assistant, # the real agnet that is been custiomized,  overide happens for llm
    tool_name_override="Simple_math_assistant",
    tool_description_override="A simple teacher of maths",
    on_handoff=data, # to run databse / fetch retrive beore agent runs
    input_type=Type,
    input_filter=handoff_filters.remove_all_tools,
    is_enabled=validate
    
)



Assistant=Agent(
  name="Assistant",
  instructions="""Simple Agent , can answer text wise must handoff if math question come or related """,
  model=Gemini_Model,
  handoffs=[math_teacher],
  tools=[youtube] # the ans should not reach math assistamnt thats why in handoff filters use
 
)

# print(Assistant.handoffs)