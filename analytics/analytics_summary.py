import json
import os
from collections import defaultdict

EVENT_FILE = "database/events.json"
OUTPUT_FILE = "database/analytics_summary.json"


def generate_summary():

    if not os.path.exists(EVENT_FILE):
        print("events.json not found.")
        return

    with open(EVENT_FILE, "r") as f:
        events = json.load(f)

    summary = {
        "TotalCustomers": 0,
        "TotalProductsPicked": 0,
        "MostVisitedShelf": "",
        "Customers": {}
    }

    shelf_visits = defaultdict(int)
    customers = {}

    for event in events:

        customer = event.get("customer", "Unknown")
        shelf = event.get("shelf", "Unknown")
        activity = event.get("event", "Unknown")
        duration = float(event.get("duration_seconds", 0))

        if customer not in customers:
            customers[customer] = {
                "VisitedShelves": [],
                "ShelfTime": defaultdict(float),
                "ProductsPicked": 0,
                "Activities": []
            }

        if shelf not in customers[customer]["VisitedShelves"]:
            customers[customer]["VisitedShelves"].append(shelf)

        customers[customer]["ShelfTime"][shelf] += duration
        customers[customer]["Activities"].append(activity)

        shelf_visits[shelf] += 1

        if "Picking" in activity or "Pick" in activity:
            customers[customer]["ProductsPicked"] += 1
            summary["TotalProductsPicked"] += 1

    summary["TotalCustomers"] = len(customers)

    if shelf_visits:
        summary["MostVisitedShelf"] = max(
            shelf_visits,
            key=shelf_visits.get
        )

    for customer in customers:
        customers[customer]["ShelfTime"] = dict(
            customers[customer]["ShelfTime"]
        )

    summary["Customers"] = customers

    with open(OUTPUT_FILE, "w") as f:
        json.dump(summary, f, indent=4)

    print("Analytics Summary Generated Successfully!")
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    generate_summary()