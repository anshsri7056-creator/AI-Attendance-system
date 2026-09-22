import sqlite3
import pandas as pd
import google.generativeai as genai


# API CONFIG start from here 


genai.configure(
    api_key="AIzaSyAPIoAlzMnT5Agj2ks-rZp954P90qJGExM"
)


# USE LATEST WORKING MODEL


model = genai.GenerativeModel(
    model_name="gemini-2.0-flash"
)


# DATABASE


conn = sqlite3.connect(
    "attendance.db",
    check_same_thread=False
)


# CHATBOT FUNCTION


def ask_ai(question):

    try:

        df = pd.read_sql(
            "SELECT * FROM attendance",
            conn
        )

        if df.empty:
            return "No attendance records found."

        attendance_data = df.to_string(index=False)

        prompt = f"""
        You are an AI Attendance Assistant.

        Attendance Data:
        {attendance_data}

        User Question:
        {question}

        Rules:
        - Answer shortly.
        - Use only attendance data.
        - If no data found say:
          No record found.
        """

        response = model.generate_content(
            prompt
        )

        return response.text

    except Exception as e:

        return f"Error: {e}"