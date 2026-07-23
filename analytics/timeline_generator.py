import json
import os
from collections import defaultdict
from datetime import datetime

EVENTS_FILE = "database/events.json"
TIMELINE_JSON = "database/timeline.json"
TIMELINE_TXT = "outputs/timeline.txt"


def load_events():

    if not os.path.exists(EVENTS_FILE):
        return []

    try:
        with open(EVENTS_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return []


def parse_timestamp(timestamp):

    try:
        return datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")
    except:
        return datetime.min


def generate_timeline():

    events = load_events()

    if len(events) == 0:
        print("No events found.")
        return

    customer_events = defaultdict(list)

    for event in events:

        customer = event.get("customer", "Unknown")
        customer_events[customer].append(event)

    timeline_database = []

    text_output = []

    for customer, event_list in customer_events.items():

        event_list.sort(
            key=lambda x: parse_timestamp(
                x.get("timestamp", "")
            )
        )

        text_output.append("=" * 50)
        text_output.append(customer)
        text_output.append("=" * 50)

        customer_timeline = []

        for e in event_list:

            timestamp = e.get("timestamp", "")
            activity = e.get("event", "")
            shelf = e.get("shelf", "")

            line = f"{timestamp}  -->  {activity} ({shelf})"

            text_output.append(line)

            customer_timeline.append({
                "timestamp": timestamp,
                "activity": activity,
                "shelf": shelf
            })

        text_output.append("")

        timeline_database.append({
            "customer": customer,
            "timeline": customer_timeline
        })

    os.makedirs("database", exist_ok=True)
    os.makedirs("outputs", exist_ok=True)

    with open(TIMELINE_JSON, "w") as f:
        json.dump(timeline_database, f, indent=4)

    with open(TIMELINE_TXT, "w", encoding="utf-8") as f:
        f.write("\n".join(text_output))

    print("Customer Timeline Generated")


if __name__ == "__main__":
    generate_timeline()