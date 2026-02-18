# app/models/detection.py
from sqlalchemy import Column, Integer, String, DateTime, Float
from datetime import datetime
from app.database import Base

class Detection(Base):
    __tablename__ = "detections"

    id = Column(Integer, primary_key=True, index=True)
    employee_code = Column(String, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    camera_id = Column(String, nullable=False)
    photo_url = Column(String, nullable=True)
    confidence = Column(Float, nullable=True)
