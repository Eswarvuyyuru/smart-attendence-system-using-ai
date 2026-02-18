from fastapi import APIRouter, HTTPException, Depends
from app.models.employee import Employee
from app.database import SessionLocal
from app.schemas.employee import EmployeeUpload
from sqlalchemy.orm import Session
from typing import List
import json

# ✅ Import RBAC dependency
from app.dependencies.auth import require_admin
from app.models.user import User

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ✅ Only admins can access this endpoint
@router.post("/employees/batch_upload")
async def batch_upload(
    employees: List[EmployeeUpload],
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),  # <== ADD THIS
):
    for emp in employees:
        existing = db.query(Employee).filter(Employee.employee_code == emp.employee_id).first()
        if not existing:
            new_emp = Employee(
                employee_code=emp.employee_id,
                name=emp.name,
                designation=emp.designation,
                station=emp.station,
                department=emp.department,
                encoding=json.dumps(emp.face_encoding)
            )
            db.add(new_emp)
    db.commit()
    print("Incoming payload:", employees)
    return {"status": "uploaded"}
