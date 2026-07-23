customer_paths = {}

def update_journey(customer_id, shelf):

    if customer_id not in customer_paths:
        customer_paths[customer_id] = []

    if len(customer_paths[customer_id]) == 0:
        customer_paths[customer_id].append(shelf)

    elif customer_paths[customer_id][-1] != shelf:
        customer_paths[customer_id].append(shelf)

def get_journey(customer_id):

    return customer_paths.get(
        customer_id,
        []
    )