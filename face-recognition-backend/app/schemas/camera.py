# app/schemas/camera.py

from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class CameraHeartbeat(BaseModel):
    camera_id: str
    location: Optional[str] = None
    status: Optional[str] = "online"
    last_heartbeat: Optional[datetime] = None
