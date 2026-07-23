import json
import os

# ---------------------------------------------------
# Load Analytics Summary
# ---------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

summary_path = os.path.join(
    BASE_DIR,
    "database",
    "analytics_summary.json"
)

if not os.path.exists(summary_path):
    print("analytics_summary.json not found.")
    exit()

with open(summary_path, "r") as f:
    data = json.load(f)

# ---------------------------------------------------
# Question Answering Function
# ---------------------------------------------------

def answer_question(question):

    q = question.lower()

    # ------------------------------------------------

    if "how many customer" in q or "total customer" in q:

        total = data.get("TotalCustomers", 0)

        return f"Total customers visited: {total}"

    # ------------------------------------------------

    elif "most visited shelf" in q:

        shelf = data.get("MostVisitedShelf", "Unknown")

        return f"The most visited shelf is {shelf}."

    # ------------------------------------------------

    elif "product" in q and "pick" in q:

        customers = data.get("Customers", {})

        picked = []

        for cid, info in customers.items():

            if info.get("ProductsPicked", 0) > 0:

                picked.append(
                    f"{cid} picked {info['ProductsPicked']} product(s)"
                )

        if picked:

            return "\n".join(picked)

        return "No products were picked."

    # ------------------------------------------------

    elif "shopping journey" in q:

        customers = data.get("Customers", {})

        response = ""

        for cid, info in customers.items():

            response += f"\n{cid}\n"

            journey = info.get("VisitedShelves", [])

            if journey:

                response += " -> ".join(journey)

            else:

                response += "No shelf journey available."

            response += "\n"

        return response

    # ------------------------------------------------

    elif "how long" in q:

        customers = data.get("Customers", {})

        for cid, info in customers.items():

            if cid.lower() in q:

                shelf_times = info.get("ShelfTime", {})

                for shelf, sec in shelf_times.items():

                    if shelf.lower() in q:

                        return f"{cid} stayed at {shelf} for {round(sec,2)} seconds."

        return "Customer or Shelf not found."

    # ------------------------------------------------

    elif "summary" in q:

        text = []

        text.append(
            f"Total Customers : {data.get('TotalCustomers',0)}"
        )

        text.append(
            f"Most Visited Shelf : {data.get('MostVisitedShelf','Unknown')}"
        )

        customers = data.get("Customers", {})

        total_products = 0

        for info in customers.values():

            total_products += info.get("ProductsPicked",0)

        text.append(
            f"Products Picked : {total_products}"
        )

        return "\n".join(text)

    # ------------------------------------------------

    elif "customer" in q:

        customers = data.get("Customers", {})

        for cid in customers.keys():

            if cid.lower() in q:

                return json.dumps(customers[cid], indent=4)

        return "Customer not found."

    # ------------------------------------------------

    return (
        "Sorry.\n"
        "I can answer questions about:\n"
        "- Total Customers\n"
        "- Most Visited Shelf\n"
        "- Shelf Time\n"
        "- Product Picking\n"
        "- Shopping Journey\n"
        "- Summary"
    )


# ---------------------------------------------------
# Main Loop
# ---------------------------------------------------

print("="*55)
print(" RetailVisionAI Smart Analytics Assistant ")
print("="*55)

print("\nAsk your questions.")
print("Type 'exit' to quit.\n")

while True:

    question = input("Question : ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    answer = answer_question(question)

    print("\nAnswer:")
    print(answer)
    print("-"*55)