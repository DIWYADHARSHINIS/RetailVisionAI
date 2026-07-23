from google import genai
import os

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

for model in client.models.list():
    print("-" * 60)
    print("Name:", model.name)

    if hasattr(model, "supported_actions"):
        print("Supported Actions:", model.supported_actions)