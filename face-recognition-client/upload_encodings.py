import os
import csv
import requests
import face_recognition
import cv2
import base64
import pandas as pd

BACKEND_URL = "http://localhost:8000/employees/batch_upload/"  # Replace with your actual backend URL

# Step 1: Load employee records from CSV
def load_employees(csv_path):
    df = pd.read_csv(csv_path)
    employees = df.to_dict(orient="records")
    return employees

# Step 2: Encode each face image
def encode_faces(employee_list, photos_dir):
    payload = []
    for employee in employee_list:
        emp_id = employee["employee_id"]
        photo_path = os.path.join(photos_dir, f"{emp_id}.jpg")

        if not os.path.exists(photo_path):
            print(f"❌ Photo not found for employee {emp_id}")
            continue

        # Load and encode face
        image = face_recognition.load_image_file(photo_path)
        encodings = face_recognition.face_encodings(image)

        if not encodings:
            print(f"⚠️ No face found in image {photo_path}")
            continue

        face_encoding = encodings[0]  # Take first face only

        employee_payload = {
            "employee_id": emp_id,
            "name": employee["name"],
            "designation": employee.get("designation", ""),
            "station": employee.get("station", ""),
            "department": employee.get("department", ""),
            "face_encoding": face_encoding.tolist()
        }

        payload.append(employee_payload)

    return payload

# Step 3: Upload to backend
def upload_to_backend(encoded_employees):
    response = requests.post(BACKEND_URL, json=encoded_employees)
    if response.status_code == 200:
        print("✅ Upload successful")
    else:
        print("❌ Upload failed:", response.status_code, response.text)

if __name__ == "__main__":
    csv_file = "employees_data.csv"
    photos_folder = "photos"

    employees = load_employees(csv_file)
    print(f"📄 Loaded {len(employees)} employees from CSV")

    encoded_data = encode_faces(employees, photos_folder)
    print(f"🧠 Encoded {len(encoded_data)} faces")

    upload_to_backend(encoded_data)
