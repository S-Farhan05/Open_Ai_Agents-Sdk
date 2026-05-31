from agents import Runner ,set_tracing_disabled ,set_tracing_export_api_key ,RunConfig ,InputGuardrailTripwireTriggered ,OutputGuardrailTripwireTriggered
from decouple import config
from my_agents.agents import Civil_Engineer
from my_agents.guardrail import Guardrail_agent

# open_key = config("OPENAI_API_KEY")
# set_tracing_export_api_key()
set_tracing_disabled(True)
print("Simple Assistant agent")
ques = input("Ask question : ")


# ,run_config=RunConfig()
try:
    res = Runner.run_sync(starting_agent=Civil_Engineer,input=ques)
    print(res.final_output)

except InputGuardrailTripwireTriggered as e:
    print(f"Stoped due to : \n{e}")

except OutputGuardrailTripwireTriggered as e:
    print(f"Stopped due to \n{e}")
