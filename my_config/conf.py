from decouple import config
from openai import AsyncOpenAI
from agents import OpenAIChatCompletionsModel

my_key = config("GEMINI_API_KEY")
base_url = config("BASE_URL")  # ✅ corrected spelling

client = AsyncOpenAI(
    api_key=my_key,
    base_url=base_url  # ✅ corrected spelling
)

MODEL = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=client,
)
