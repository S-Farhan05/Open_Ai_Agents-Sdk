from agents import OpenAIChatCompletionsModel ,AsyncOpenAI
from decouple import config


Gemini_key = config("GEMINI_API_KEY")
Base_url = config("BASE_URL")

Client = AsyncOpenAI(api_key=Gemini_key ,base_url =Base_url)
Model = OpenAIChatCompletionsModel(openai_client=Client ,model="gemini-2.5-flash")