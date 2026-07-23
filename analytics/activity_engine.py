import math

# -----------------------------
# Store customer states
# -----------------------------
customer_state = {}


def initialize_customer(customer_id):

    if customer_id not in customer_state:

        customer_state[customer_id] = {
            "center": None,
            "last_activity": "Standing",
            "stationary_frames": 0,
            "frames_on_shelf": 0
        }


def calculate_movement(old_center, new_center):

    if old_center is None:
        return 0

    return math.sqrt(
        (new_center[0] - old_center[0]) ** 2 +
        (new_center[1] - old_center[1]) ** 2
    )


def detect_activity(
    customer_id,
    box,
    shelf,
    pose_results
):

    initialize_customer(customer_id)

    state = customer_state[customer_id]

    x1, y1, x2, y2 = map(int, box)

    center = (
        (x1 + x2) // 2,
        (y1 + y2) // 2
    )

    movement = calculate_movement(
        state["center"],
        center
    )

    state["center"] = center

    # -----------------------------
    # WALKING
    # -----------------------------
    if movement >= 8:

        state["stationary_frames"] = 0
        state["frames_on_shelf"] = 0
        state["last_activity"] = "Walking"

        return "Walking"

    # -----------------------------
    # STATIONARY
    # -----------------------------
    state["stationary_frames"] += 1

    # -----------------------------
    # BROWSING
    # -----------------------------
    if shelf != "Walkway":

        state["frames_on_shelf"] += 1

        if state["frames_on_shelf"] >= 20:

            state["last_activity"] = "Browsing Shelf"

            return "Browsing Shelf"

    else:

        state["frames_on_shelf"] = 0

    # -----------------------------
    # STANDING
    # -----------------------------
    if state["stationary_frames"] >= 5:

        state["last_activity"] = "Standing"

        return "Standing"

    return state["last_activity"]