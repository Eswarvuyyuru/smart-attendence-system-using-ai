import os
import requests
from datetime import datetime

FOLDER = "photos"

if not os.path.exists(FOLDER):
    print(f"❌ Folder not found: {FOLDER}")
    exit(1)

detections = []

for file in os.listdir(FOLDER):
    if file.endswith(".jpg") or file.endswith(".png"):
        try:
            emp_code = os.path.splitext(file)[0]  # Take EMP0001 from EMP0001.jpg
            detection = {
                "employee_code": emp_code,
                "camera_id": "CAM01",  # fixed dummy camera
                "timestamp": datetime.now().isoformat(),
                "photo_url": f"https://dummyimage.com/100x100?text={emp_code}",
                "confidence": 0.95
            }
            detections.append(detection)
        except Exception as e:
            print(f"❌ Error processing file {file}: {e}")

response = requests.post("http://localhost:8000/detections/upload_batch", json=detections)

print("✅ Upload status:", response.status_code)
print("✅ Response:", response.text)
