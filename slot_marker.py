import cv2
import json
import math

VIDEO_PATH = "data/videos/parking.mp4"
OUTPUT_FILE = "slots.json"

slots = []   # list of dicts
selected = None
dragging = False
points = []

def distance(p1, p2):
    return math.hypot(p1[0]-p2[0], p1[1]-p2[1])

def mouse(event, x, y, flags, param):
    global points, slots, selected, dragging

    # Left click → create slot
    if event == cv2.EVENT_LBUTTONDOWN:
        points.append((x, y))
        if len(points) == 2:
            x1, y1 = points[0]
            x2, y2 = points[1]
            slot = {
                "id": len(slots) + 1,
                "x": min(x1, x2),
                "y": min(y1, y2),
                "w": abs(x1 - x2),
                "h": abs(y1 - y2)
            }
            slots.append(slot)
            points.clear()

    # Right click → delete nearest slot
    elif event == cv2.EVENT_RBUTTONDOWN:
        for i, s in enumerate(slots):
            cx = s["x"] + s["w"]//2
            cy = s["y"] + s["h"]//2
            if distance((x, y), (cx, cy)) < 40:
                slots.pop(i)
                break

    # Drag to resize
    elif event == cv2.EVENT_LBUTTONDOWN and flags & cv2.EVENT_FLAG_CTRLKEY:
        for s in slots:
            if s["x"] < x < s["x"]+s["w"] and s["y"] < y < s["y"]+s["h"]:
                selected = s
                dragging = True

    elif event == cv2.EVENT_MOUSEMOVE and dragging and selected:
        selected["w"] = max(10, x - selected["x"])
        selected["h"] = max(10, y - selected["y"])

    elif event == cv2.EVENT_LBUTTONUP:
        dragging = False
        selected = None

def main():
    cap = cv2.VideoCapture(VIDEO_PATH)
    ret, frame = cap.read()
    cap.release()
    if not ret:
        return

    cv2.namedWindow("Slot Marker")
    cv2.setMouseCallback("Slot Marker", mouse)

    while True:
        display = frame.copy()

        for s in slots:
            cv2.rectangle(display,
                          (s["x"], s["y"]),
                          (s["x"]+s["w"], s["y"]+s["h"]),
                          (0,255,0), 2)
            cv2.putText(display, f'ID {s["id"]}',
                        (s["x"], s["y"]-5),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,0), 2)

        cv2.putText(display,
                    "Left-click: draw | Right-click: delete | U: undo | S: save | ESC: exit",
                    (20,30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,255), 2)

        cv2.imshow("Slot Marker", display)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('u') and slots:
            slots.pop()

        if key == ord('s'):
            with open(OUTPUT_FILE, "w") as f:
                json.dump(slots, f, indent=2)
            print(f"Saved {len(slots)} slots")
            break

        if key == 27:
            break

    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
