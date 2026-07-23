import json
import os

EVENTS_FILE = "database/events.json"


def load_events():

    if not os.path.exists(EVENTS_FILE):
        return []

    try:
        with open(EVENTS_FILE, "r") as f:
            return json.load(f)
    except:
        return []


def search_events(query):

    events = load_events()

    if len(events) == 0:
        return []

    query = query.lower()

    results = []

    for event in events:

        customer = str(event.get("customer", "")).lower()
        activity = str(event.get("event", "")).lower()
        shelf = str(event.get("shelf", "")).lower()
        timestamp = str(event.get("timestamp", "")).lower()

        text = f"{customer} {activity} {shelf} {timestamp}"

        if query in text:
            results.append(event)

    return results


if __name__ == "__main__":

    while True:

        q = input("\nAsk your search query (type exit to quit): ")

        if q.lower() == "exit":
            break

        result = search_events(q)

        if len(result) == 0:
            print("\nNo matching events found.\n")
        else:
            print("\nSearch Results:\n")

            for r in result:
                print(r)