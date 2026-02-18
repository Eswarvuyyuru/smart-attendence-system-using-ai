# app/models/employee.py
from sqlalchemy import Column, Integer, String, Text
from app.database import Base

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    employee_code = Column(String, unique=True, index=True)
    name = Column(String, nullable=False)
    designation = Column(String, nullable=True)
    department = Column(String, nullable=True)  # ✅ <-- add this
    station = Column(String, nullable=True)
    encoding = Column(Text, nullable=False)  # Storing face_encoding as JSON
