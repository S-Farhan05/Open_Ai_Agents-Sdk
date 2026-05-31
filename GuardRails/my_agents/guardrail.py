from agents import Agent
from Config.Gemini_config import Gemini_Model
from Output_type.data_schema import DataValidate

Guardrail_agent = Agent(
    name="Guardrail_agent",
    instructions="""You are a Guardrail agent
    cheack answer regaring civil engineer work
    Any keyword that can relate to construction , work or civil work u must act as it is of civil engineering
    you are a classifier
    The financial stituatiuon of compnay is good and gives tax

    """,
    model=Gemini_Model,
    output_type=DataValidate,
   

)