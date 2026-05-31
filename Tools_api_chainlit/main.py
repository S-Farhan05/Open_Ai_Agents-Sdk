from agents import Runner,enable_verbose_stdout_logging,set_tracing_disabled
from my_Agent.agents import assistant_agent
set_tracing_disabled(True)

print("Welcome to Agent chat bot")
Question = input("What you want to ask today : \n")

# enable_verbose_stdout_logging()
res = Runner.run_sync(starting_agent=assistant_agent,input=Question)
print(res.final_output)




