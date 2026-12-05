# AI-Attendance-system
We built a smart attendance system that automatically recognizes faces and marks attendance using AI and Computer Vision. The goal is to make attendance faster, more accurate, and more secure than the traditional manual process.  **Tech Stack:** Python, OpenCV, Face Recognition, AI.  #AI #FaceRecognition 

# 🤖 AI Attendance System

### Smart Attendance Management Using Artificial Intelligence & Face Recognition

An AI-powered Attendance Management System that automatically identifies individuals using facial recognition and records their attendance. The system uses **Python, OpenCV, and AI-based Face Recognition** to make attendance management faster, smarter, and more reliable than traditional manual methods.

The project aims to simplify attendance tracking, reduce manual effort, and maintain attendance records securely using automated technology.

---

## 🚀 Project Overview

The AI Attendance System is designed to automate the traditional attendance process using computer vision and artificial intelligence.

Instead of manually marking attendance, the system detects and recognizes registered faces through a camera and records attendance automatically.

It also includes authentication, face registration, attendance management, and a chatbot module to improve the overall user experience.

---

## ✨ Key Features

### 1. 👤 Face Recognition
- Automatically detects and recognizes registered faces.
- Uses AI-based facial recognition technology.
- Identifies individuals through a camera.
- Reduces manual attendance marking.

### 2. 📸 Face Registration
- Allows new users to register their faces.
- Creates and stores facial encodings.
- Helps identify registered users during attendance.

### 3. 📊 Automated Attendance Management
- Automatically records attendance after face recognition.
- Maintains attendance records.
- Stores attendance information in CSV format.
- Supports database-based attendance management.

### 4. 🔐 Authentication System
- Provides an authentication module.
- Helps manage authorized access.
- Supports face-based authentication functionality.

### 5. 🤖 AI Chatbot
- Includes a chatbot module.
- Provides an additional interactive component.
- Designed to support user interaction.

### 6. 💾 Database & Data Management
- Uses SQLite database for data storage.
- Maintains attendance records.
- Uses CSV files for attendance data.
- Stores facial encoding information using Pickle.

### 7. ⚡ Computer Vision Integration
- Uses OpenCV for computer vision operations.
- Processes camera input for face recognition.
- Integrates AI-based facial identification.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core Programming Language |
| OpenCV | Image Processing & Computer Vision |
| Face Recognition | Facial Identification |
| Artificial Intelligence | Smart Face Recognition |
| SQLite | Database Management |
| CSV | Attendance Record Storage |
| Pickle | Facial Encoding Storage |
| Git & GitHub | Version Control |

---

## 📁 Project Structure

```text
AI-Attendance-system/
│
├── README.md
│
├── app.py
│
├── attendance.csv
├── attendance.db
│
├── attendance.py
│
├── auth.py
│
├── chatbot.py
│
├── encodings.pkl
│
├── face_auth.py
│
├── face_system.py
│
└── register.py
```

### File Description

| File | Description |
|---|---|
| `app.py` | Main application entry point |
| `attendance.py` | Attendance management module |
| `attendance.csv` | Stores attendance records |
| `attendance.db` | SQLite database |
| `auth.py` | Authentication functionality |
| `chatbot.py` | Chatbot module |
| `encodings.pkl` | Stores facial encoding data |
| `face_auth.py` | Face-based authentication |
| `face_system.py` | Face recognition system |
| `register.py` | User registration module |

---

## ⚙️ Installation & Setup

Follow these steps to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/anshsri7056-creator/AI-Attendance-system.git
```

### Step 2: Navigate to the Project Directory

```bash
cd AI-Attendance-system
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

### Step 4: Install Required Dependencies

Install the Python packages required by the project.

```bash
pip install opencv-python
pip install face-recognition
pip install numpy
```

Install any additional dependencies required by your source code.

### Step 5: Run the Application

```bash
python app.py
```

**Note:** Make sure the required facial encoding data, database files, camera permissions, and dependencies are available before running the application.

---

## 🔄 How It Works

The system follows a simple workflow:

1. **User Registration:** Register a user and capture their facial information.
2. **Face Encoding:** Generate and store facial encodings.
3. **Face Detection:** Detect faces using the camera.
4. **Face Recognition:** Compare detected faces with registered facial data.
5. **Attendance Marking:** Record attendance for recognized users.
6. **Data Storage:** Save attendance information in the database and CSV file.

---

## 🌐 Live Demo

Explore the deployed application:

**[AI Attendance System – Live Demo](https://ai-attendance-system-beta.vercel.app/)**

---

## 🎯 Project Objectives

- Automate the traditional attendance management process.
- Implement AI and Computer Vision in a real-world application.
- Reduce manual attendance work.
- Improve attendance tracking efficiency.
- Explore practical applications of Python and facial recognition.
- Develop an integrated system with authentication and database management.

---

## 🔮 Future Enhancements

- Real-time attendance analytics and reports.
- Admin dashboard with attendance statistics.
- Improved face recognition accuracy.
- Attendance history with date-wise filtering.
- Export attendance reports to Excel and PDF.
- Enhanced security and user management.
- Improved chatbot functionality.

---

## 👨‍💻 Developer

**Developed by:** ASHISH SRIVASTAVA
LINKEDIN;-www.linkedin.com/in/ashish-srivastava-59b326347
INSTAGRAM :-https://www.instagram.com/ashish_srivastava8292?evlk=eXl6MjhiM2NhYzFj

**GitHub:** [anshsri7056-creator](https://github.com/anshsri7056-creator)

**Project:** AI Attendance System

---

## ⭐ Support

If you find this project interesting, consider giving the repository a ⭐ on GitHub.

Your support and feedback are appreciated!

---

### 💡 Built with Python, Artificial Intelligence & Computer Vision.
