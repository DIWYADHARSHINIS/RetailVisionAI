import cv2
import numpy as np

customer_database = {}
next_customer_id = 1


def get_color_signature(frame, box):

    x1, y1, x2, y2 = map(int, box)

    h = y2 - y1
    w = x2 - x1

    if h <= 0 or w <= 0:
        return None

    upper = frame[y1:y1 + h // 2, x1:x2]
    lower = frame[y1 + h // 2:y2, x1:x2]

    if upper.size == 0 or lower.size == 0:
        return None

    upper_color = np.mean(
        upper.reshape(-1, 3),
        axis=0
    )

    lower_color = np.mean(
        lower.reshape(-1, 3),
        axis=0
    )

    return np.concatenate(
        [upper_color, lower_color]
    )


def get_customer_id(frame, box):

    global next_customer_id

    signature = get_color_signature(frame, box)

    if signature is None:

        cid = f"Customer_{next_customer_id}"

        customer_database[cid] = None

        next_customer_id += 1

        return cid

    best_match = None
    best_distance = float("inf")

    for cid, old_sig in customer_database.items():

        if old_sig is None:
            continue

        distance = np.linalg.norm(signature - old_sig)

        if distance < best_distance:

            best_distance = distance
            best_match = cid

    if best_match is not None and best_distance < 45:

        customer_database[best_match] = (
            0.9 * customer_database[best_match]
            + 0.1 * signature
        )

        return best_match

    cid = f"Customer_{next_customer_id}"

    customer_database[cid] = signature

    next_customer_id += 1

    return cid