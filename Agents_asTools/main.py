from my_agents.agent import Assistant_agent ,Sleeping_agent
from agents import Runner , enable_verbose_stdout_logging,set_tracing_disabled
set_tracing_disabled(True)
# enable_verbose_stdout_logging()
print("Simple Agent")
Question= input("What you want to ask ?\n")
res = Runner.run_sync(starting_agent=Sleeping_agent,input=Question)
print(res.final_output)