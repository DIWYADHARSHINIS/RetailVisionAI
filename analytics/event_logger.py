import json
import os
from datetime import datetime

from analytics.shelf_timer import (
    update_shelf_time,
    customer_shelf_time
)

EVENT_FILE = "database/events.json"

last_shelf_seen = {}


def log_event(customer_id, event_type, shelf):

    previous_shelf = last_shelf_seen.get(customer_id)

    if previous_shelf == shelf:
        return

    # Update shelf timing
    update_shelf_time(customer_id, shelf)

    last_shelf_seen[customer_id] = shelf

    duration = 0

    if customer_id in customer_shelf_time:
        duration = round(
            customer_shelf_time[customer_id].get(shelf, 0),
            2
        )

    event = {
        "customer": customer_id,
        "event": event_type,
        "shelf": shelf,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "duration_seconds": duration
    }

    os.makedirs("database", exist_ok=True)

    if not os.path.exists(EVENT_FILE):
        with open(EVENT_FILE, "w") as f:
            json.dump([], f)

    with open(EVENT_FILE, "r") as f:
        events = json.load(f)

    events.append(event)

    with open(EVENT_FILE, "w") as f:
        json.dump(events, f, indent=4)