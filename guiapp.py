import tkinter as tk
from tkinter import Entry, Button, Label
import cv2
import math
import requests
from ultralytics import YOLO
from PIL import Image, ImageTk
import io
import datetime
import pygame

# Initialize YOLO model
model = YOLO('best.pt')
pygame.mixer.init()

# Webcam setup
cap = cv2.VideoCapture(0)
cap.set(3, 640)
cap.set(4, 480)

# Define class names
classNames = ['Grenade', 'Knife', 'Pistol', 'Rifle', 'Shotgun']

# Initialize detection status
is_detecting = False

# API Endpoint
api_url = 'http://127.0.0.1:8000/upload/'

# Get location from IP address
def get_location_from_ip():
    try:
        # Using ip-api for slightly better accuracy
        response = requests.get('http://ip-api.com/json/')
        if response.status_code == 200:
            data = response.json()
            city = data.get('city', 'Unknown')
            region = data.get('regionName', 'Unknown')
            country = data.get('country', 'Unknown')
            location = f"{city}, {region}, {country}"
            print(f"Location detected from IP: {location}")
            return location
    except Exception as e:
        print(f"Error getting location from IP: {e}")
    return "Live Location Unknown"

# Get location at startup
detected_location = get_location_from_ip()

# Create a function to start or stop detection
def toggle_detection():
    global is_detecting
    is_detecting = not is_detecting
    update_button_state()

def update_button_state():
    toggle_button.config(
        text="Stop Detection" if is_detecting else "Start Detection",
        bg="#d32f2f" if is_detecting else "#4caf50",
    )

def play_audio(audio_file):
    pygame.mixer.music.load(audio_file)
    pygame.mixer.music.play()

# Create the main detection function
def detect_objects():
    if is_detecting:
        success, img = cap.read()
        if success:
            results = model(img, stream=True)

            for r in results:
                boxes = r.boxes

                for box in boxes:
                    x1, y1, x2, y2 = box.xyxy[0]
                    x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)

                    cv2.rectangle(img, (x1, y1), (x2, y2), (255, 0, 255), 3)

                    confidence = math.ceil((box.conf[0] * 100)) / 100
                    if confidence >= 0.75:
                        play_audio("alarm.mp3")
                        print("Confidence --->", confidence)
                        # Use auto-detected location (or manual override if user changed it)
                        user_location = address_entry.get() or detected_location
                        address = user_location + " " + str(datetime.datetime.now())
                        cls = int(box.cls[0])
                        weapon_name = classNames[cls]
                        print("Class name -->", weapon_name)
                        send_data_to_api(img, address, weapon_name)

                        org = [x1, y1]
                        font = cv2.FONT_HERSHEY_SIMPLEX
                        fontScale = 1
                        color = (255, 0, 0)
                        thickness = 2

                        cv2.putText(img, classNames[cls] + str(confidence), org, font, fontScale, color, thickness)

            update_image(img)
    else:
        # Just show the camera feed without YOLO processing when not detecting
        success, img = cap.read()
        if success:
            update_image(img)
            
    # Reduced delay from 100ms to 10ms for smoother video frame rate (approx 30+ FPS)
    label.after(10, detect_objects)

def update_image(img):
    cv2image = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    photo = Image.fromarray(cv2image)
    imgtk = ImageTk.PhotoImage(image=photo)
    label.imgtk = imgtk
    label.config(image=imgtk)

# Create a function to send data (image, address, and weapon class) to the API
def send_data_to_api(image, address, weapon_class):
    try:
        _, img_encoded = cv2.imencode('.jpg', image)
        response = requests.post(api_url, files={'image': ('image.jpg', img_encoded.tobytes())}, data={'address': address, 'weapon_class': weapon_class})
        if response.status_code == 201:
            print("Data sent to the API successfully.")
        else:
            print("Failed to send data to the API.")
    except Exception as e:
        print("Error:", str(e))

# Create the main application window
app = tk.Tk()
app.title("Weapon Detection")
app.geometry("600x540")  # Set initial window size
app.configure(bg="#212121")  # Set background color

# Create a label widget for displaying the video stream
label = tk.Label(app, bg="#212121")
label.pack(fill=tk.BOTH, expand=True)  # Expand label to fill available space

# Create Start/Stop button with styling
toggle_button = tk.Button(
    app,
    text="Start Detection",
    command=toggle_detection,
    bg="#4caf50",
    fg="white",
    borderwidth=0,
)
toggle_button.pack(pady=5)  # Add padding around the button

# Create an Entry widget for text input (address)
address_entry = Entry(app, bg="#424242", fg="white", borderwidth=0)
address_entry.pack(pady=5)
address_entry.insert(0, detected_location)  # Set detected location, can be overridden by user

# Start the detection loop
label.after(10, detect_objects)

# Start the application
app.mainloop()
