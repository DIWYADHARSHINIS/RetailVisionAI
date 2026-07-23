import csv
import os

from analytics.hot_shelf import (
    update_hot_shelf,
    get_hot_shelves
)

def save_report(
    customer_paths,
    customer_times
):

    os.makedirs(
        "outputs",
        exist_ok=True
    )

    update_hot_shelf(
        customer_times
    )

    with open(
        "outputs/customer_report.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow(
            [
                "Customer",
                "Journey",
                "Shelf",
                "TimeSpent"
            ]
        )

        for customer in customer_paths:

            journey = " -> ".join(
                customer_paths[customer]
            )

            shelves = customer_times.get(
                customer,
                {}
            )

            for shelf, duration in shelves.items():

                writer.writerow(
                    [
                        customer,
                        journey,
                        shelf,
                        round(duration, 2)
                    ]
                )

        writer.writerow([])
        writer.writerow(
            ["HOT SHELF ANALYTICS"]
        )

        for shelf, duration in get_hot_shelves():

            writer.writerow(
                [
                    shelf,
                    round(duration, 2)
                ]
            )

    print("CSV Report Generated")