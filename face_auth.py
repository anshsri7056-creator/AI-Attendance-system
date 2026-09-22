import cv2
import face_recognition
import pickle

def capture_admin_face():
    cam = cv2.VideoCapture(0)
    print("Look at camera...")

    ret, frame = cam.read()
    cv2.imwrite("admin.jpg", frame)

    cam.release()
    cv2.destroyAllWindows()

    image = face_recognition.load_image_file("admin.jpg")
    encoding = face_recognition.face_encodings(image)[0]

    with open("admin_encoding.pkl", "wb") as f:
        pickle.dump(encoding, f)

    print("Admin face saved ✅")


def face_login():
    try:
        with open("admin_encoding.pkl", "rb") as f:
            known_encoding = pickle.load(f)
    except:
        return False

    cam = cv2.VideoCapture(0)

    while True:
        ret, frame = cam.read()
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        faces = face_recognition.face_locations(rgb)
        encodings = face_recognition.face_encodings(rgb, faces)

        for encoding in encodings:
            match = face_recognition.compare_faces([known_encoding], encoding)

            if True in match:
                cam.release()
                cv2.destroyAllWindows()
                return True

        cv2.imshow("Face Login - Press ESC to exit", frame)

        if cv2.waitKey(1) == 27:
            break

    cam.release()
    cv2.destroyAllWindows()
    return False
