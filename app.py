import cv2

from detector import detect
from tracker import track

from analytics.shelf_analyzer import get_shelf

from appearance_matcher import get_customer_id

from analytics.customer_journey import (
    update_journey,
    customer_paths
)

from analytics.shelf_timer import (
    customer_shelf_time,
    finalize_times
)

from analytics.report_generator import (
    save_report
)

from analytics.event_logger import (
    log_event
)

from analytics.activity_engine import (
    detect_activity
)

from analytics.pose_detector import (
    get_pose
)

from analytics.product_interaction import (
    detect_product_action
)

# NEW IMPORT
from analytics.analytics_summary import (
    generate_summary
)

VIDEO = "videos/store_turning_to_shelf.mp4"

cap = cv2.VideoCapture(VIDEO)

if not cap.isOpened():
    print("Video open failed")
    exit()

print("Video Loaded Successfully")

while True:

    ret, frame = cap.read()

    if not ret:
        break

    results = detect(frame)

    pose_results = get_pose(frame)

    tracks = track(results)

    try:

        xyxy = tracks.xyxy

        for box in xyxy:

            x1, y1, x2, y2 = map(int, box)

            customer_id = "Customer_1"

            foot_x = int((x1 + x2) / 2)
            foot_y = int(y2)

            shelf = get_shelf(
                foot_x,
                foot_y
            )

            # -----------------------------
            # Activity Detection
            # -----------------------------

            try:

                activity = detect_activity(
                    customer_id=customer_id,
                    box=box,
                    shelf=shelf,
                    pose_results=pose_results
                )

            except Exception as e:

                print("Activity Error:", e)

                activity = "Standing"

            # -----------------------------
            # Product Detection
            # -----------------------------

            try:

                product_action = detect_product_action(
                    customer_id,
                    box
                )

                if product_action:
                    activity = product_action

            except Exception as e:

                print("Product Error:", e)

            # -----------------------------
            # Customer Journey
            # -----------------------------

            update_journey(
                customer_id,
                shelf
            )

            # -----------------------------
            # Event Logging
            # -----------------------------

            log_event(
                customer_id,
                activity,
                shelf
            )

            # -----------------------------
            # Draw Bounding Box
            # -----------------------------

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                customer_id,
                (x1, y1 - 60),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                activity,
                (x1, y1 - 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 0, 255),
                2
            )

            cv2.putText(
                frame,
                shelf,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 0, 0),
                2
            )

    except Exception as e:

        print("Tracking Error:", e)

    cv2.imshow(
        "RetailVisionAI",
        frame
    )

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()

# -----------------------------
# Final Shelf Time
# -----------------------------

finalize_times()

print("\n========================")
print("CUSTOMER JOURNEY DATA")
print(customer_paths)

print("\nCUSTOMER SHELF TIMES")
print(customer_shelf_time)
print("========================\n")

save_report(
    customer_paths,
    customer_shelf_time
)

# -----------------------------
# Generate Analytics Summary
# -----------------------------

print("\nGenerating Analytics Summary...")
generate_summary()
print("Analytics Summary Generated!")

cv2.destroyAllWindows()