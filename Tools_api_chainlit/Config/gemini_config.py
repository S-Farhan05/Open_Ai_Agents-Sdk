from agents import AsyncOpenAI,OpenAIChatCompletionsModel
from decouple import config

Api_Key = config("GEMINI_API_KEY")
base_url = config("BASE_URL")

Client = AsyncOpenAI(api_key=Api_Key , base_url= base_url)
Model = OpenAIChatCompletionsModel(model="gemini-2.5-flash",openai_client=Client)