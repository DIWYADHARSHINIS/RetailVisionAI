import json

def search_events(target_shelf):

    with open(
        "database/events.json",
        "r"
    ) as file:

        events = json.load(file)

    results = []

    for event in events:

        if event["shelf"] == target_shelf:

            results.append(event)

    return results