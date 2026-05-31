from agents import AsyncOpenAI,OpenAIChatCompletionsModel
from decouple import config


api = config("GEMINI_API_KEY")
Url = config("BASE_URL")

client = AsyncOpenAI(api_key=api,base_url=Url)
Model = OpenAIChatCompletionsModel(openai_client=client,model="gemini-2.5-flash")