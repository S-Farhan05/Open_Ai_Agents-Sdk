from agents import Runner ,set_tracing_disabled
from my_agents.agents import Assistant
from hooks.runner_hooks import Hooks



set_tracing_disabled(True)

print("Simple Agent")
ques = input("What do u wanna ask? : ")
res = Runner.run_sync(starting_agent=Assistant , input=ques,context={"name":"Far","id":"2"},hooks=Hooks())
print(res.final_output)

