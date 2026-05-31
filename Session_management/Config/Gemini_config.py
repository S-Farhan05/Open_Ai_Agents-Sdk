from decouple import config
from agents import OpenAIChatCompletionsModel ,AsyncOpenAI

key = config("GEMINI_API_KEY")
url=config("BASE_URL")

Client = AsyncOpenAI(api_key=key,base_url=url)
Gemini_Model= OpenAIChatCompletionsModel(openai_client=Client ,model="gemini-2.5-flash")