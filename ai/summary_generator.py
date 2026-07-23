import json
import os

from ai.gemini_config import model
from ai.prompt_templates import SHOPPING_SUMMARY_PROMPT


EVENTS_FILE = "database/events.json"
OUTPUT_FILE = "outputs/ai_summary.txt"


def load_events():
    if not os.path.exists(EVENTS_FILE):
        return []

    try:
        with open(EVENTS_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return []


def build_customer_data(events):

    customer_map = {}

    for event in events:

        customer = event.get("customer", "Unknown")

        if customer not in customer_map:
            customer_map[customer] = []

        customer_map[customer].append(event)

    return customer_map


def generate_summary():

    events = load_events()

    if len(events) == 0:
        return

    customers = build_customer_data(events)

    summaries = []

    for customer, customer_events in customers.items():

        text = json.dumps(customer_events, indent=2)

        prompt = SHOPPING_SUMMARY_PROMPT.format(
            customer_data=text
        )

        try:

            response = model.generate_content(prompt)

            summaries.append(
                f"\n=============================\n"
                f"{customer}\n"
                f"=============================\n\n"
                f"{response.text}\n"
            )

        except Exception as e:

            summaries.append(
                f"{customer}\nError : {str(e)}\n"
            )

    os.makedirs("outputs", exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:

        f.write("\n".join(summaries))

    print("AI Shopping Summary Generated")


if __name__ == "__main__":
    generate_summary()