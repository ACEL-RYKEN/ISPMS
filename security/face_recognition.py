import face_recognition
import os

known_faces = []

def load_known_faces():
    base = "models/face_db"
    if not os.path.exists(base):
        return

    for f in os.listdir(base):
        img = face_recognition.load_image_file(f"{base}/{f}")
        enc = face_recognition.face_encodings(img)
        if enc:
            known_faces.append(enc[0])

def recognize_face(frame):
    if not known_faces:
        return False

    rgb = frame[:, :, ::-1]
    encs = face_recognition.face_encodings(rgb)

    for enc in encs:
        matches = face_recognition.compare_faces(
            known_faces, enc, tolerance=0.45
        )
        if True in matches:
            return True

    return False
