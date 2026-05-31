from gemini_config.config import Model
from agents import Agent , ModelSettings
from agents.agent import StopAtTools
from my_tol.tools import plus ,multiply,divide
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX


# Assistant_agent =Agent(
# name="general assistant",
# instructions= """ You are a general-purpose assistant.
#     You can answer any question directly in text.
#     Use tools only if the question requires calculations.
#     Always thank the user and invite them to use you again.
#     """,
# model=Model,
# tools=[plus,multiply,divide],
# tool_use_behavior=StopAtTools(stop_at_tool_names=["plus","multiply"]),
# model_settings=ModelSettings(tool_choice="divide",parallel_tool_calls=False),
# reset_tool_choice=True


# )

english=Agent(
    name="english teacher",
        instructions=f""" You are a english teacher 
    {RECOMMENDED_PROMPT_PREFIX}
    
    """,
    model=Model,
    handoff_description="You are a English teacher"
    
)
islamiat=Agent(
    name="islamiat teacher",
    instructions=f""" You are a islamiat teacher 
    {RECOMMENDED_PROMPT_PREFIX}
    
    """,
    model=Model,
    handoff_description="You are a Islamiat teacher"
)
science=Agent(
    name="science teacher",
       instructions=f""" You are a science teacher 
    {RECOMMENDED_PROMPT_PREFIX}
    
    """,
    model=Model,
    handoff_description="You are a Science teacher"
    
)


assistant_agent=Agent(
    name="Assistant",
    instructions=f""" You are a helpfull assistant
    you can answer text based on questions that is not in handoffs or tools
    """,
    model=Model,
    tools=[plus,multiply,divide],
    handoffs=[english,islamiat,science]
    )


# print(assistant_agent.handoffs)
for ag in assistant_agent.handoffs:
    print(f"Agent name : {ag.name}\n Agent instructions : {ag.instructions}")

# Sleeping_agent=Agent(
#     name="Sleep agent",
#     instructions="""
# you are a assistant
# """,
# model= Model,
# tools=[Assistant_agent.as_tool(tool_name="Assistant_agent",tool_description="This is a math tool which answer math questions")]
# )