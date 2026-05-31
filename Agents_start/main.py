from agents import Agent
from decouple import config
from agents import AsyncOpenAI , OpenAIChatCompletionsModel ,Runner,enable_verbose_stdout_logging


enable_verbose_stdout_logging()
key = config("GEMINI_API_KEY")
baase_url = config("BASE_URL")

client = AsyncOpenAI(api_key=key ,base_url=baase_url)
Model=OpenAIChatCompletionsModel(model="gemini-2.5-flash",openai_client=client)

agent = Agent(
name="Faq Agent",
instructions="You are a basic Faq answer agent . Give a short Answer of 3 lines . if asked a questions u dont know about leave it ",
model=Model,tools=[]
)
print("Welcome to Agent || Faq ")
que = input("Ask Any Question | Will be happy to Help \n")
res = Runner.run_sync(starting_agent=agent,input=que)

print(res.final_output)

