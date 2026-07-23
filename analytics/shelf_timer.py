import time

customer_shelf_time = {}
customer_last_seen = {}

def update_shelf_time(customer_id, shelf):

    current_time = time.time()

    if customer_id not in customer_last_seen:

        customer_last_seen[customer_id] = (
            shelf,
            current_time
        )

        customer_shelf_time[customer_id] = {}

        return

    previous_shelf, previous_time = customer_last_seen[customer_id]

    elapsed = current_time - previous_time

    customer_shelf_time.setdefault(
        customer_id,
        {}
    )

    customer_shelf_time[customer_id].setdefault(
        previous_shelf,
        0
    )

    customer_shelf_time[customer_id][previous_shelf] += elapsed

    customer_last_seen[customer_id] = (
        shelf,
        current_time
    )


def finalize_times():

    current_time = time.time()

    for customer_id in customer_last_seen:

        shelf, last_time = customer_last_seen[customer_id]

        elapsed = current_time - last_time

        customer_shelf_time.setdefault(
            customer_id,
            {}
        )

        customer_shelf_time[customer_id].setdefault(
            shelf,
            0
        )

        customer_shelf_time[customer_id][shelf] += elapsed