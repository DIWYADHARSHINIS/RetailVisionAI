import supervision as sv

tracker = sv.ByteTrack(
    track_activation_threshold=0.25,
    lost_track_buffer=60,
    minimum_matching_threshold=0.8,
    frame_rate=30
)

def track(results):

    detections = sv.Detections.from_ultralytics(
        results[0]
    )

    detections = detections[
        detections.class_id == 0
    ]

    tracks = tracker.update_with_detections(
        detections
    )

    return tracks