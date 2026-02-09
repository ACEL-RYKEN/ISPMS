import cv2

prev = None

def detect_motion(gray):
    global prev

    if prev is None:
        prev = gray
        return False

    diff = cv2.absdiff(prev, gray)
    prev = gray

    return diff.sum() > 50000
