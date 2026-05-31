from my_agents.agents import assistant_agent 
from agents import Runner , enable_verbose_stdout_logging,set_tracing_disabled
set_tracing_disabled(True)
# enable_verbose_stdout_logging()
print("Simple Agent")
Question= input("What you want to ask ?\n")
res = Runner.run_sync(starting_agent=assistant_agent ,input=Question ,max_turns=4)
print(res.last_agent.name)
print(res.final_output)
