from ultralytics import YOLO

model = YOLO("yolo11n.pt")

def detect(frame):

    return model(
        frame,
        imgsz=640,
        conf=0.4,
        verbose=False
    )