import cv2
import json
import csv
from datetime import datetime

from detection.vehicle_detection import detect_vehicles
from slots.slot_status import check_slot_occupancy

VIDEO_PATH = "data/videos/parking.mp4"
SLOTS_FILE = "slots.json"
YOLO_INTERVAL = 5


def export_status(status):
    timestamp = datetime.now().isoformat()

    rows = []
    for sid, occ in status.items():
        rows.append({
            "slot_id": sid,
            "occupied": occ,
            "timestamp": timestamp
        })

    with open("occupancy.json", "w") as f:
        json.dump(rows, f, indent=2)

    with open("occupancy.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def main():
    with open(SLOTS_FILE) as f:
        slots = json.load(f)

    cap = cv2.VideoCapture(VIDEO_PATH)
    frame_count = 0
    last_status = {}

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if frame_count % YOLO_INTERVAL == 0:
            vehicles = detect_vehicles(frame)
            last_status = check_slot_occupancy(slots, vehicles)

        # Stats
        total = len(slots)
        occupied = sum(last_status.values())
        free = total - occupied

        # Draw slots
        for i, s in enumerate(slots):
            if isinstance(s, dict):
                x, y, w, h = s["x"], s["y"], s["w"], s["h"]
                sid = s["id"]
            else:
                x, y, w, h = s
                sid = i + 1

            is_occ = last_status.get(sid, False)
            color = (0, 0, 255) if is_occ else (0, 255, 0)
            label = "Occupied" if is_occ else "Free"

            cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
            cv2.putText(frame, label, (x, y - 5),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

        # UI overlays
        cv2.putText(frame,
                    "Legend: Blue=Vehicle | Green=Free | Red=Occupied",
                    (20, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

        cv2.putText(frame,
                    f"Total: {total}  Free: {free}  Occupied: {occupied}",
                    (20, 60),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)

        cv2.putText(frame,
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    (20, 90),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

        export_status(last_status)

        cv2.imshow("ISPMS - Vehicle & Slot View", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

        frame_count += 1

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
