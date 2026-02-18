# app/schemas/employee.py
from pydantic import BaseModel
from typing import List

class EmployeeBase(BaseModel):
    name: str
    employee_code: str
    station: str

class EmployeeCreate(EmployeeBase):
    pass

class EmployeeOut(EmployeeBase):
    id: int

    class Config:
        from_attributes = True  # for Pydantic V2 compatibility

class EmployeeUpload(BaseModel):
    employee_id: str
    name: str
    designation: str
    station: str
    department: str
    face_encoding: List[float]
    class Config:
        from_attributes = True  # for Pydantic v2 compatibility
