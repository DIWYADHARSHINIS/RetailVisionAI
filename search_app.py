from search.query_parser import parse_query
from search.event_search import search_events

print()
print("RetailVisionAI Search")
print()

query = input(
    "Ask a question: "
)

parsed = parse_query(query)

if parsed is None:

    print(
        "Query not understood"
    )

else:

    results = search_events(
        parsed["value"]
    )

    print()

    print(
        "Results Found:",
        len(results)
    )

    print()

    for event in results:

        print(
            f"{event['customer']} | "
            f"{event['shelf']} | "
            f"{event['timestamp']}"
        )