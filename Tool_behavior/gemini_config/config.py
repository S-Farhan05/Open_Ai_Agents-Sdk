from decouple import config
from agents import AsyncOpenAI,OpenAIChatCompletionsModel

Key=config("GEMINI_API_KEY")
base_url= config("BASE_URL")

Client =AsyncOpenAI(api_key=Key,base_url=base_url)
Model = OpenAIChatCompletionsModel(model="gemini-2.5-flash",openai_client=Client)