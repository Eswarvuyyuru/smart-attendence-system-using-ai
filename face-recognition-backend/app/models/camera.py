# app/models/camera.py
from sqlalchemy import Column, String, DateTime
from app.database import Base
from datetime import datetime

class CameraStatus(Base):
    __tablename__ = "camera_status"
    
    camera_id = Column(String, primary_key=True, index=True)
    last_heartbeat = Column(DateTime, default=datetime.utcnow)
    location = Column(String, nullable=True)
    status = Column(String, default="online")
