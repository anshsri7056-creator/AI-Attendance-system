# import cv2
# import face_recognition
# import pickle
# import pandas as pd
# from datetime import datetime
# import os

# def mark_attendance():
#     # Load encodings
#     with open("encodings.pkl", "rb") as f:
#         data = pickle.load(f)

#     known_encodings = data["encodings"]
#     names = data["names"]

#     # Load existing attendance file
#     if os.path.exists("attendance.csv"):
#         df_existing = pd.read_csv("attendance.csv")
#     else:
#         df_existing = pd.DataFrame(columns=["Name", "Date", "Time"])

#     cam = cv2.VideoCapture(0)

#     while True:
#         ret, frame = cam.read()
#         rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

#         faces = face_recognition.face_locations(rgb)
#         encodings = face_recognition.face_encodings(rgb, faces)

#         for encoding in encodings:
#             matches = face_recognition.compare_faces(known_encodings, encoding)

#             if True in matches:
#                 name = names[matches.index(True)]

#                 today = str(datetime.now().date())

#                 # 🔍 Check if already marked today
#                 already_marked = ((df_existing["Name"] == name) &
#                                   (df_existing["Date"] == today)).any()

#                 if not already_marked:
#                     now = datetime.now()

#                     new_entry = pd.DataFrame([[name, now.date(), now.time()]],
#                                              columns=["Name", "Date", "Time"])

#                     new_entry.to_csv("attendance.csv", mode="a",
#                                      header=not os.path.exists("attendance.csv"),
#                                      index=False)

#                     # Update memory also
#                     df_existing = pd.concat([df_existing, new_entry], ignore_index=True)

#                     print(f"{name} Marked ✅")
#                 else:
#                     print(f"{name} already marked today ⚠️")

#         cv2.imshow("Attendance", frame)

#         if cv2.waitKey(1) == 27:
#             break

#     cam.release()
#     cv2.destroyAllWindows()
import pandas as pd
from datetime import datetime
import os

FILE = "attendance.csv"

def mark_attendance(name):
    today = str(datetime.now().date())
    time_now = datetime.now().strftime("%H:%M:%S")

    if not os.path.exists(FILE):
        df = pd.DataFrame(columns=["Name","Date","Entry Time","Exit Time"])
    else:
        df = pd.read_csv(FILE)

    person = df[(df["Name"]==name) & (df["Date"]==today)]

    if person.empty:
        new = {"Name":name,"Date":today,"Entry Time":time_now,"Exit Time":""}
        df = pd.concat([df,pd.DataFrame([new])], ignore_index=True)

    else:
        idx = person.index[0]
        if df.at[idx,"Exit Time"]=="" or pd.isna(df.at[idx,"Exit Time"]):
            df.at[idx,"Exit Time"] = time_now
        else:
            return "done"

    df.to_csv(FILE,index=False)