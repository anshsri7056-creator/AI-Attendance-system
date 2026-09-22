import face_recognition
import cv2
import os
import numpy as np
from attendance import mark_attendance

def load_faces():
    path = "faces"
    images = []
    names = []

    for file in os.listdir(path):
        img = face_recognition.load_image_file(f"{path}/{file}")
        images.append(img)
        names.append(os.path.splitext(file)[0])

    encodings = []
    for img in images:
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        enc = face_recognition.face_encodings(img)
        if enc:
            encodings.append(enc[0])
    return encodings, names


def recognize_face(frame, encodeListKnown, classNames):
    imgS = cv2.resize(frame,(0,0),None,0.25,0.25)
    imgS = cv2.cvtColor(imgS,cv2.COLOR_BGR2RGB)

    faces = face_recognition.face_locations(imgS)
    encodes = face_recognition.face_encodings(imgS,faces)

    names_detected = []

    for encodeFace, faceLoc in zip(encodes,faces):
        matches = face_recognition.compare_faces(encodeListKnown,encodeFace)
        faceDis = face_recognition.face_distance(encodeListKnown,encodeFace)

        matchIndex = np.argmin(faceDis)

        if matches[matchIndex]:
            name = classNames[matchIndex]
            mark_attendance(name)
            names_detected.append(name)

    return names_detected


def add_new_user(name, frame):
    path = f"faces/{name}.jpg"
    cv2.imwrite(path, frame)