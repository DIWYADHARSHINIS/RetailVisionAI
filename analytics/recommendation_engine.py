import json
import csv
import os

from ai.gemini_config import model
from ai.prompt_templates import RECOMMENDATION_PROMPT

EVENTS_FILE = "database/events.json"
CSV_FILE = "outputs/customer_report.csv"
OUTPUT_FILE = "outputs/recommendations.txt"


def load_events():

    if not os.path.exists(EVENTS_FILE):
        return []

    try:
        with open(EVENTS_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return []


def load_csv():

    if not os.path.exists(CSV_FILE):
        return []

    rows = []

    with open(CSV_FILE, "r", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:
            rows.append(row)

    return rows


def generate_recommendations():

    events = load_events()

    report = load_csv()

    if len(events) == 0 and len(report) == 0:
        print("No retail data available.")
        return

    retail_data = {

        "events": events,
        "customer_report": report

    }

    prompt = RECOMMENDATION_PROMPT.format(

        retail_data=json.dumps(retail_data, indent=2)

    )

    try:

        response = model.generate_content(prompt)

        os.makedirs("outputs", exist_ok=True)

        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:

            f.write(response.text)

        print("AI Recommendations Generated")

    except Exception as e:

        print("Recommendation Error:", e)


if __name__ == "__main__":

    generate_recommendations()