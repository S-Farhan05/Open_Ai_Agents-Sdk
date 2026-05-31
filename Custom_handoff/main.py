from agents import Runner , set_tracing_disabled
from my_agents.agents import Assistant
set_tracing_disabled(True)
print("Welcome to simple agent")
Question = input("Ask any prompt : ")
Res= Runner.run_sync(starting_agent=Assistant,input=Question,max_turns=4
       ,context={"name":"FAR","age":10 ,"Eat":[1,2,3,"yes",False]}         )




print(Res.last_agent.name)
print(Res.final_output)