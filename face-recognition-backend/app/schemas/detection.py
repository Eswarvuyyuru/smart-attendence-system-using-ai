from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class DetectionUpload(BaseModel):
    employee_code: Optional[str] = None
    timestamp: Optional[datetime] = None
    camera_id: str
    photo_base64: Optional[str] = None
    confidence: Optional[float] = None
