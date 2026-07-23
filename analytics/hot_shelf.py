shelf_heat = {}

def update_hot_shelf(
    customer_shelf_time
):

    shelf_heat.clear()

    for customer in customer_shelf_time:

        for shelf, duration in customer_shelf_time[customer].items():

            shelf_heat.setdefault(
                shelf,
                0
            )

            shelf_heat[shelf] += duration


def get_hot_shelves():

    return sorted(
        shelf_heat.items(),
        key=lambda x: x[1],
        reverse=True
    )