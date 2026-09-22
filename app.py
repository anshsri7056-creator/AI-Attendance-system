from chatbot import ask_ai
import streamlit as st
import cv2
import numpy as np
import pandas as pd
import os
import sqlite3
import time
from datetime import datetime
from PIL import Image
from insightface.app import FaceAnalysis

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="AI Smart Attendance",
    layout="wide"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
    color: white;
}

h1,h2,h3,h4 {
    color: #00BFFF;
}

.stButton>button {
    background-color: #00BFFF;
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-size:16px;
}

.stTextInput>div>div>input {
    background-color: #1F2937;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# CREATE FOLDERS
# =========================================================

if not os.path.exists("dataset"):
    os.makedirs("dataset")

if not os.path.exists("assets"):
    os.makedirs("assets")

# =========================================================
# DATABASE
# =========================================================

conn = sqlite3.connect(
    "attendance.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    date TEXT,
    entry_time TEXT,
    exit_time TEXT,
    working_hours REAL
)
""")

conn.commit()

# =========================================================
# LOAD AI MODEL
# =========================================================

@st.cache_resource
def load_model():

    app = FaceAnalysis(name='buffalo_l')

    app.prepare(ctx_id=0)

    return app

face_model = load_model()

# =========================================================
# LOAD LOGO
# =========================================================

logo_path = "assets/logo.png"

logo = None

if os.path.exists(logo_path):
    logo = Image.open(logo_path)

# =========================================================
# LOGIN SYSTEM
# =========================================================

ADMIN_USER = "admin"
ADMIN_PASS = "1234"

if "login" not in st.session_state:
    st.session_state.login = False

# =========================================================
# LOGIN PAGE
# =========================================================

if not st.session_state.login:

    st.markdown("""
    <h1 style='text-align:center;'>
    🔐 AI Attendance Login
    </h1>
    """, unsafe_allow_html=True)

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):

        if (
            username == ADMIN_USER
            and password == ADMIN_PASS
        ):

            st.session_state.login = True

            st.rerun()

        else:
            st.error("Invalid Credentials")

# =========================================================
# MAIN APP
# =========================================================

else:

    # =====================================================
    # HEADER
    # =====================================================

    col1, col2 = st.columns([1, 5])

    with col1:

        if logo:
            st.image(logo, width=120)

    with col2:

        st.markdown("""
        <h1>
        🤖 AI Smart Attendance System
        </h1>

        <h4 style='color:gray;'>
        Deep Learning Face Recognition
        using InsightFace AI
        </h4>
        """, unsafe_allow_html=True)

    # =====================================================
    # SIDEBAR
    # =====================================================

    if logo:
        st.sidebar.image(logo, width=120)

    st.sidebar.title("📌 Navigation")

    menu = st.sidebar.radio(
        "Select",
        [
            "🏠 Home",
            "📸 Start Attendance",
            "👤 Register User",
            "📊 Dashboard",
            "🤖 AI Chatbot"
        ]
    )

    # =====================================================
    # LOAD KNOWN FACES
    # =====================================================

    @st.cache_data
    def load_faces():

        embeddings = []

        classNames = []

        path = "dataset"

        files = os.listdir(path)

        for file in files:

            img_path = os.path.join(path, file)

            img = cv2.imread(img_path)

            if img is None:
                continue

            faces = face_model.get(img)

            if len(faces) > 0:

                emb = faces[0].embedding

                embeddings.append(emb)

                classNames.append(
                    os.path.splitext(file)[0]
                )

        return embeddings, classNames

    # =====================================================
    # MARK ATTENDANCE
    # =====================================================

    def mark_attendance(name):

        today = datetime.now().strftime("%Y-%m-%d")

        current_time = datetime.now()

        cursor.execute(
            """
            SELECT * FROM attendance
            WHERE name=? AND date=?
            """,
            (name, today)
        )

        record = cursor.fetchone()

        # ENTRY
        if record is None:

            status = "On Time"

            if current_time.hour >= 10:
                status = "Late"

            cursor.execute("""
            INSERT INTO attendance
            (name,date,entry_time)
            VALUES (?,?,?)
            """, (
                name,
                today,
                current_time.strftime("%H:%M:%S")
            ))

            conn.commit()

            return f"✅ ENTRY Marked ({status})"

        # EXIT
        elif record[3] and not record[4]:

            entry = datetime.strptime(
                record[3],
                "%H:%M:%S"
            )

            hours = (
                current_time - entry
            ).seconds / 3600

            cursor.execute("""
            UPDATE attendance
            SET exit_time=?,
                working_hours=?
            WHERE name=? AND date=?
            """, (
                current_time.strftime("%H:%M:%S"),
                round(hours, 2),
                name,
                today
            ))

            conn.commit()

            return f"🚪 EXIT Marked | {round(hours,2)} hrs"

        # ALREADY DONE
        else:

            return "❌ Attendance Already Completed"

    # =====================================================
    # FACE RECOGNITION
    # =====================================================

    def recognize_face(frame, embeddings, classNames):

        faces = face_model.get(frame)

        names = []

        for face in faces:

            emb = face.embedding

            distances = []

            for db_emb in embeddings:

                dist = np.linalg.norm(
                    db_emb - emb
                )

                distances.append(dist)

            if len(distances) > 0:

                min_dist = min(distances)

                match_index = distances.index(min_dist)

                if min_dist < 25:
                    name = classNames[match_index]
                else:
                    name = "Unknown"

            else:
                name = "Unknown"

            names.append(name)

            # FACE BOX
            bbox = face.bbox.astype(int)

            x1, y1, x2, y2 = bbox

            color = (0, 255, 0)

            if name == "Unknown":
                color = (0, 0, 255)

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                color,
                2
            )

            cv2.putText(
                frame,
                name,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                color,
                2
            )

        return names, frame

    # =====================================================
    # HOME
    # =====================================================

    if menu == "🏠 Home":

        st.subheader("📌 Features")

        st.success("✅ Deep Learning Face Recognition")
        st.success("✅ Entry + Exit Attendance")
        st.success("✅ Duplicate Prevention")
        st.success("✅ Late Detection")
        st.success("✅ Working Hours Calculation")
        st.success("✅ Smart Dashboard")
        st.success("✅ AI Chatbot")

    # ================================lj
    # =====================================================

    elif menu == "📸 Start Attendance":

        st.subheader(
            "📸 Real-Time AI Attendance"
        )

        run = st.checkbox(
            "Start Camera"
        )

        FRAME_WINDOW = st.image([])

        embeddings, classNames = load_faces()

        camera = cv2.VideoCapture(0)

        marked = []

        while run:

            ret, frame = camera.read()

            if not ret:

                st.error("Camera Error")

                break

            names, frame = recognize_face(
                frame,
                embeddings,
                classNames
            )

            for name in names:

                if name != "Unknown":

                    if name not in marked:

                        msg = mark_attendance(name)

                        if "Late" in msg:

                            st.warning(
                                f"{name} : {msg}"
                            )

                        else:

                            st.success(
                                f"{name} : {msg}"
                            )

                        marked.append(name)

                        time.sleep(2)

            FRAME_WINDOW.image(
                frame,
                channels="BGR"
            )

        camera.release()

    # =====================================================
    # REGISTER USER
    # =====================================================

    elif menu == "👤 Register User":

        st.subheader(
            "👤 Register New User"
        )

        new_name = st.text_input(
            "Enter Name"
        )

        capture = st.button(
            "Capture Face"
        )

        if capture and new_name:

            cam = cv2.VideoCapture(0)

            ret, frame = cam.read()

            cam.release()

            if ret:

                save_path = (
                    f"dataset/{new_name}.jpg"
                )

                cv2.imwrite(
                    save_path,
                    frame
                )

                st.success(
                    f"{new_name} Registered Successfully"
                )

                st.cache_data.clear()

            else:

                st.error("Camera Error")

    # =====================================================
    # DASHBOARD
    # =====================================================

    elif menu == "📊 Dashboard":

        st.subheader(
            "📊 Attendance Dashboard"
        )

        df = pd.read_sql(
            "SELECT * FROM attendance",
            conn
        )

        if not df.empty:

            st.dataframe(
                df,
                use_container_width=True
            )

            # METRICS
            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Total Records",
                    len(df)
                )

            with col2:

                avg_hours = (
                    df["working_hours"]
                    .fillna(0)
                    .mean()
                )

                st.metric(
                    "Average Hours",
                    round(avg_hours, 2)
                )

            with col3:

                total_users = (
                    df["name"]
                    .nunique()
                )

                st.metric(
                    "Total Users",
                    total_users
                )

            # DOWNLOAD
            csv = (
                df.to_csv(index=False)
                .encode("utf-8")
            )

            st.download_button(
                "📥 Download CSV",
                csv,
                "attendance.csv",
                "text/csv"
            )

            # DELETE
            if st.button(
                "🗑 Clear Attendance"
            ):

                cursor.execute(
                    "DELETE FROM attendance"
                )

                conn.commit()

                st.warning(
                    "Attendance Deleted"
                )

                st.rerun()

        else:

            st.warning(
                "No Attendance Records"
            )

    # =====================================================
    # AI CHATBOT
    # =====================================================

    elif menu == "🤖 AI Chatbot":

        st.subheader(
            "🤖 AI Attendance Assistant"
        )

        st.info(
            "Ask anything about attendance"
        )

        question = st.text_input(
            "Ask AI"
        )

        if st.button("Send"):

            if question:

                with st.spinner("Thinking..."):

                    answer = ask_ai(question)

                    st.success(answer)

