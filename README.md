# 🔫 Real-Time Weapon Detection System & Threat Analysis Platform

![Status](https://img.shields.io/badge/Status-Active-brightgreen)
![Python](https://img.shields.io/badge/Python-3.x-blue)
![Django](https://img.shields.io/badge/Django-Web_Server-darkgreen)
![YOLOv8](https://img.shields.io/badge/YOLOv8-AI_Model-orange)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer_Vision-red)

A comprehensive, real-time security surveillance system that uses AI to detect weapons via live camera feeds and instantly updates an advanced web dashboard with threat alerts, location data, and captured frames.

## 🌟 Key Features

- **Live AI Detection**: Analyzes real-time camera feeds to detect dangerous weapons using a custom fine-tuned **YOLOv8** model.
- **Supported Classes**: Accurately recognizes `Pistol`, `Rifle`, `Shotgun`, `Knife`, and `Grenade`.
- **Advanced Control Dashboard**: A high-tech, dark-themed responsive website for security teams to monitor threats.
- **Audio Alarm System**: Plays an immediate siren sound locally on detection.
- **Live Location Tracking**: Automatically detects the IP-based location of the camera feed or accepts manual sector inputs.
- **REST API Integration**: Edge devices securely beam threat data (images, weapon class, location, and timestamp) directly to the central server.
- **Instant UI Alerts**: The dashboard flashes a red alert bar and renders the new threat within milliseconds.

---

## 🛠️ Technology Stack

*   **Computer Vision & AI:** YOLOv8 (Ultralytics), OpenCV, PyTorch.
*   **Edge Client UI:** Python Tkinter.
*   **Backend Server:** Django, Django REST Framework, SQLite.
*   **Frontend Dashboard:** HTML5, CSS3 (Custom High-Tech UI), JavaScript, jQuery, AJAX.
*   **Audio Alerts:** Pygame.

---

## ⚙️ Installation & Setup

### 1. Prerequisites
Make sure you have **Python 3.x** installed on your system.
You will also need a functional webcam or connected IP camera.

### 2. Configure the Environment
Clone the repository and set up your virtual environment:
```powershell
# Navigate to the project directory
cd realtime-weapon-detection-main

# Create a virtual environment (if not already created)
python -m venv venv

# Activate the virtual environment (Windows)
.\venv\Scripts\Activate.ps1

# Install all required Python packages
pip install -r weapon_detection_server\needs.txt
```

---

## 🚀 Running the System

The project is split into two components: the **Central Server (Dashboard)** and the **Detection Client (Camera Edge Node)**.

### Step 1: Start the Central Dashboard Server
Open a terminal, activate the environment, and navigate to the server folder:
```powershell
# Activate venv
.\venv\Scripts\Activate.ps1

# Go to server directory
cd weapon_detection_server

# Start the Django development server
python manage.py runserver
```
🌐 **Your dashboard is now live at:** [http://127.0.0.1:8000](http://127.0.0.1:8000)

### Step 2: Start the Live Detection Node
Open a **new separate terminal tab**, activate the environment, and run the camera application:
```powershell
# Activate venv
.\venv\Scripts\Activate.ps1

# Run the GUI camera application
python guiapp.py
```
*   A Tkinter window will pop up showing your webcam feed.
*   The text box at the bottom will auto-fill your location (which you can modify to simulate specific sectors like `Sector-7, New Delhi`).
*   Click **"Start Detection"**.
*   If a weapon is shown to the camera, it will draw a bounding box, play an alarm, and send the data straight to the Django Dashboard!

---

## 📂 Project Structure

```
realtime-weapon-detection-main/
│
├── best.pt                          # Fine-tuned YOLOv8 model weights
├── guiapp.py                        # Tkinter Camera & Detection Client
├── alarm.mp3                        # Audio siren triggered on detection
│
└── weapon_detection_server/         # Central Server Folder
    ├── manage.py                    # Django administration script
    ├── db.sqlite3                   # Threat Database
    ├── needs.txt                    # Project Dependencies
    ├── app1/                        # Core Server Logic & API
    │   ├── views.py                 # API Endpoints (/upload, /image-list)
    │   └── models.py                # Database Schema for Detections
    └── template/
        └── image_list.html          # High-Tech Surveillance Dashboard UI
```

---

## ⚠️ Disclaimer
This system is created for educational and research purposes. Do not use random real weapons for testing; please use pictures from your phone or toy props. The accuracy of AI models may vary based on lighting, camera quality, and distance. Ensure responsible use of surveillance data in accordance with local privacy laws.
