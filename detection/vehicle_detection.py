from ultralytics import YOLO

model = YOLO("yolov8s.pt")

def detect_vehicles(frame):
    vehicles = []

    # CRITICAL CHANGES:
    # - lower confidence
    # - increase input size
    results = model(
        frame,
        conf=0.15,      # was 0.4 (too high)
        imgsz=960,      # detect small aerial vehicles
        verbose=False
    )

    for r in results:
        if r.boxes is None:
            continue

        for box in r.boxes:
            cls_id = int(box.cls[0])
            cls_name = model.names[cls_id]

            if cls_name in ["car", "truck", "bus"]:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                vehicles.append((x1, y1, x2, y2))

    return vehicles
