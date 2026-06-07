from agents import OpenAIChatCompletionsModel
from openai import AsyncOpenAI
import os
from dotenv import load_dotenv


load_dotenv(override=True)

groq_api_key = os.getenv("GROQ_API_KEY")

GROQ_BASE_URL = "https://api.groq.com/openai/v1"
groq_client = AsyncOpenAI(base_url=GROQ_BASE_URL, api_key=groq_api_key)

llama_model = OpenAIChatCompletionsModel(
    model="llama-3.3-70b-versatile", openai_client=groq_client
)
