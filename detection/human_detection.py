import cv2

human_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_fullbody.xml"
)

def detect_humans(gray):
    return human_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=3
    )
