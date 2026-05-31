from agents import Agent, RunContextWrapper
from schema.schemaa import Data


def dynamic_instruction(ctx :RunContextWrapper[Data],Agent:Agent[Data]):
    return f"""The name of user is{ctx.context.name} , you are a simple helpfull assistant .
    U can answer text based questions if can answer without tools
    """


#ctx.context.name wont work till i give data hrough context and not from runner