from google import genai
import os

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(
    api_key=API_KEY
)

MODEL_NAME = "gemini-2.5-flash"