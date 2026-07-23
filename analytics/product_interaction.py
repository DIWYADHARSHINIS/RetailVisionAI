previous_hand_height = {}

def detect_product_action(
    customer_id,
    box
):

    x1, y1, x2, y2 = box

    hand_height = y1

    if customer_id not in previous_hand_height:

        previous_hand_height[
            customer_id
        ] = hand_height

        return None

    movement = abs(
        hand_height -
        previous_hand_height[
            customer_id
        ]
    )

    previous_hand_height[
        customer_id
    ] = hand_height

    if movement > 25:

        return "Picking Product"

    return None