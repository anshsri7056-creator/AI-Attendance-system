import cv2
import face_recognition
import pickle

name = input("Enter student name: ")

cam = cv2.VideoCapture(0)
ret, frame = cam.read()

cv2.imshow("Capture", frame)
cv2.waitKey(2000)

cv2.imwrite(f"{name}.jpg", frame)

cam.release()
cv2.destroyAllWindows()

image = face_recognition.load_image_file(f"{name}.jpg")
encoding = face_recognition.face_encodings(image)[0]

try:
    with open("encodings.pkl", "rb") as f:
        data = pickle.load(f)
except:
    data = {"encodings": [], "names": []}

data["encodings"].append(encoding)
data["names"].append(name)

with open("encodings.pkl", "wb") as f:
    pickle.dump(data, f)

print("Student Registered ✅")