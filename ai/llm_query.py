import json
import os

from gemini_config import client, MODEL_NAME

# -------------------------------
# Load events.json
# -------------------------------

EVENT_FILE = "database/events.json"


def load_events():

    if not os.path.exists(EVENT_FILE):
        return []

    try:

        with open(EVENT_FILE, "r") as f:
            return json.load(f)

    except Exception as e:

        print("Error loading events:", e)
        return []


# -------------------------------
# Ask Gemini
# -------------------------------

def ask_gemini(question):

    events = load_events()

    prompt = f"""
You are RetailVisionAI.

You answer questions ONLY using the shopping analytics below.

Shopping Analytics:

{json.dumps(events, indent=2)}

Rules:
- Answer only from the provided data.
- If the answer is unavailable, reply:
"I could not find that information from the analyzed video."

Question:
{question}
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text


# -------------------------------
# Main
# -------------------------------

if __name__ == "__main__":

    print("=" * 60)
    print("RetailVisionAI AI Assistant")
    print("=" * 60)

    while True:

        question = input("\nAsk your question (type 'exit' to quit): ")

        if question.lower() == "exit":
            break

        try:

            answer = ask_gemini(question)

            print("\nAI Answer:\n")
            print(answer)

        except Exception as e:

            print("\nError:")
            print(e)