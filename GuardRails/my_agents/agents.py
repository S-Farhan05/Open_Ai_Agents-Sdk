from agents import Agent 
from Config.Gemini_config import Gemini_Model
from Guardrail_function.quardrial_func import guard
from Guardrail_function.guardrial_func_out import DataOut



Civil_Engineer =Agent(
    name="Civil Engineer",
    instructions="""
    You are a civil engineer of name Adrian
    The price of Rocks is 1.6 dollars per kg
    you work 6 hrs a day 5 days a week , excluding weekends
    answer questions regarding civil work and ur hiring
    you make every type of buildings     
    """,
    model=Gemini_Model,
    input_guardrails=[guard],
    output_guardrails=[DataOut]

) 
