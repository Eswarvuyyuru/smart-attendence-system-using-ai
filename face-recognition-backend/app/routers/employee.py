# app/routers/employees.py
from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from app.dependencies.db import get_db
from app.models.employee import Employee
from app.schemas.employee import EmployeeUpload
from app.deps.roles import require_role
from typing import List
import json

router = APIRouter()

# ---------- Upload employees (admin only) ----------
@router.post("/employees/upload")
def upload_employees(
    employees: List[EmployeeUpload] = Body(...),
    db: Session = Depends(get_db),
    user=Depends(require_role("admin"))  # ✅ only admin
):
    saved = 0
    for emp in employees:
        exists = db.query(Employee).filter(Employee.employee_code == emp.employee_id).first()
        if exists:
            continue
        new_emp = Employee(
            employee_code=emp.employee_id,
            name=emp.name,
            designation=emp.designation,
            department=emp.department,
            station=emp.station,
            encoding=json.dumps(emp.face_encoding) if emp.face_encoding else None
        )
        db.add(new_emp)
        saved += 1

    db.commit()
    return {"status": "employees_uploaded", "saved": saved}

# ---------- Get all employees (admin only) ----------
@router.get("/employees")
def get_employees(
    db: Session = Depends(get_db),
    user=Depends(require_role("admin"))  # ✅ only admin
):
    return db.query(Employee).all()
