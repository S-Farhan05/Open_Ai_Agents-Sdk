from agents import Agent
from config.gemini_config import Model
from my_tools.tool import plus
from hooks.agent_hooks import Hooks
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX

math_Teacher= Agent(

    name= "math Teacher",
    instructions=f"""{{RECOMMENDED_PROMPT_PREFIX}}
    A math assistant which answer math related questions""",
    model=Model,
    tools=[plus],
    handoff_description="This is a math teacher"
    # hooks=Hooks()
)

Assistant = Agent(

    name= "General Assistant",
    instructions="""A simple assistamnt which reply to tasks , must handoff math tasks""",
    model=Model,
    hooks=Hooks(),
    #  tools=[plus],
    handoffs=[math_Teacher]
)