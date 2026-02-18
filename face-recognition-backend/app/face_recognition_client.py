import cv2
import face_recognition
import numpy as np
import os
import requests
import base64
import time
from datetime import datetime, timezone

# =========================
# CONFIG
# =========================
API_URL = "http://localhost:8000/detections/upload_batch"
HEARTBEAT_URL = "http://localhost:8000/cameras/status"
JWT_TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJhZG1pbjIiLCJyb2xlIjoiYWRtaW4iLCJleHAiOjE3NTQ2NjU3MzF9.BXhxpUAzdC7sXVtPqRjMYcCjglIS-6xlNRq6npFEMZI"  # Get from /login
CAMERA_ID = "CAM001"
KNOWN_FACES_DIR = r"C:\Users\eswar\face-recognition-client\photos"

BATCH_SIZE = 8
BATCH_INTERVAL = 5.0  # seconds
HEARTBEAT_INTERVAL = 30  # seconds
FACE_MATCH_THRESHOLD = 0.6  # lower = stricter match

# =========================
# Load Known Faces
# =========================
known_face_encodings = []
known_face_names = []

if os.path.isdir(KNOWN_FACES_DIR):
    for filename in os.listdir(KNOWN_FACES_DIR):
        if filename.lower().endswith((".jpg", ".png", ".jpeg")):
            path = os.path.join(KNOWN_FACES_DIR, filename)
            img = face_recognition.load_image_file(path)
            encs = face_recognition.face_encodings(img)
            if encs:
                known_face_encodings.append(encs[0])
                known_face_names.append(os.path.splitext(filename)[0])
else:
    print(f"[!] KNOWN_FACES_DIR not found: {KNOWN_FACES_DIR}")

headers = {}
if JWT_TOKEN:
    headers["Authorization"] = f"Bearer {JWT_TOKEN}"

# =========================
# Helper Functions
# =========================
seen_today = set()
today_date = datetime.now().date()

def already_detected_today(emp_code, camera_id):
    """
    Returns True if the employee has already been detected
    today on the same camera.
    """
    global today_date, seen_today
    current_date = datetime.now().date()

    if current_date != today_date:
        seen_today.clear()
        today_date = current_date

    key = (emp_code, camera_id)
    if key in seen_today:
        return True
    seen_today.add(key)
    return False

def encode_image_to_base64(img_bgr):
    _, buffer = cv2.imencode('.jpg', img_bgr, [int(cv2.IMWRITE_JPEG_QUALITY), 80])
    return "data:image/jpeg;base64," + base64.b64encode(buffer).decode('utf-8')

def send_batch(detections):
    if not detections:
        return
    try:
        res = requests.post(API_URL, json=detections, headers=headers, timeout=10)
        if res.status_code == 200:
            print(f"[+] Batch uploaded: {res.json()}")
        else:
            print(f"[!] Failed to send batch: {res.status_code} {res.text}")
    except Exception as e:
        print(f"[!] Exception sending batch: {e}")

def send_heartbeat():
    try:
        payload = {
            "camera_id": CAMERA_ID,
            "location": "Station A"
        }
        requests.post(HEARTBEAT_URL, json=payload, headers=headers, timeout=5)
        print("[HB] Heartbeat sent")
    except Exception as e:
        print(f"[Heartbeat ERROR] {e}")

# =========================
# Video Capture
# =========================
cap = cv2.VideoCapture(0)
batch = []
last_send = time.time()
last_heartbeat = 0

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        now_time = time.time()
        # Send heartbeat every interval
        if now_time - last_heartbeat >= HEARTBEAT_INTERVAL:
            send_heartbeat()
            last_heartbeat = now_time

        # Resize for faster processing but keep quality
        small_frame = cv2.resize(frame, (0, 0), fx=0.5, fy=0.5)
        rgb_small = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

        # Detect faces with multi-scale model (better accuracy)
        face_locs = face_recognition.face_locations(rgb_small, model="cnn")
        face_encs = face_recognition.face_encodings(rgb_small, face_locs)

        for (top, right, bottom, left), face_enc in zip(face_locs, face_encs):
            top *= 2; right *= 2; bottom *= 2; left *= 2

            name = "Unknown"
            similarity = 0.0

            if known_face_encodings:
                distances = face_recognition.face_distance(known_face_encodings, face_enc)
                best_idx = np.argmin(distances)
                best_distance = float(distances[best_idx])
                similarity = max(0.0, 1.0 - best_distance)
                if best_distance < FACE_MATCH_THRESHOLD:
                    name = known_face_names[best_idx]

            # Skip if already detected today on this camera
            if name != "Unknown" and already_detected_today(name, CAMERA_ID):
                continue

            # Crop face
            h, w = frame.shape[:2]
            top, left, bottom, right = max(0, top), max(0, left), min(h, bottom), min(w, right)
            face_crop = frame[top:bottom, left:right]
            photo_b64 = encode_image_to_base64(face_crop) if face_crop.size != 0 else None

            # Prepare detection object
            det_obj = {
                "employee_code": name,
                "camera_id": CAMERA_ID,
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "photo_base64": photo_b64,
                "confidence": float(similarity)
            }
            batch.append(det_obj)

            # Draw box + label
            cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
            cv2.putText(frame, f"{name} {similarity:.2f}", (left, top - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

        # Show window
        cv2.imshow("Face Recognition Attendance", frame)

        # Send batch if size reached or interval exceeded
        if len(batch) >= BATCH_SIZE or (now_time - last_send) >= BATCH_INTERVAL:
            if batch:
                send_batch(batch.copy())
                batch.clear()
                last_send = now_time

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

finally:
    if batch:
        send_batch(batch)
    cap.release()
    cv2.destroyAllWindows()
