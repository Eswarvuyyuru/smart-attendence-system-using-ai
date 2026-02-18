import requests
from datetime import datetime

payload = {
    "camera_id": "CAM-001",
    "location": "Station A",
    "status": "online",
    "last_heartbeat": datetime.utcnow().isoformat()
}

res = requests.post("http://localhost:8000/cameras/status", json=payload)
print(res.status_code, res.text)
