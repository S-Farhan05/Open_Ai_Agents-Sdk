from my_agents.agent import Assistant 
from agents import Runner,set_tracing_disabled
from schema.schemaa import Data ,Tool_schema
#

set_tracing_disabled(True) 

print("Simple Agent")

usr1 = Data("ASAMA" ,18 ,"Biryani" )
# usr2 = Tool_schema(age=12)

question = input("What you wanna ask?\n")
res = Runner.run_sync(starting_agent=Assistant,input=question,
context=usr1
,max_turns=3)
print(res.final_output)

