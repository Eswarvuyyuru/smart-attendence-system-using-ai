# app/routers/detection.py
import os
import base64
from uuid import uuid4
from fastapi import APIRouter, Depends, Body, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.detection import Detection
from app.schemas.detection import DetectionUpload
from typing import List
from sqlalchemy import func
import datetime
from fastapi.responses import StreamingResponse
import csv
from io import StringIO
from app.deps.roles import require_role   # ✅ role dependency

router = APIRouter()

# DB dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Ensure upload folder exists
UPLOAD_DIR = os.path.join(os.getcwd(), "uploaded_faces")
os.makedirs(UPLOAD_DIR, exist_ok=True)

# ---------- Upload Batch ----------
# ✅ Edge device → no role check (only secret token if you want later)
@router.post("/detections/upload_batch")
def upload_batch(
    detections: List[DetectionUpload] = Body(...),
    db: Session = Depends(get_db)
):
    saved = 0
    for det in detections:
        # Handle timestamp
        ts = det.timestamp
        if not isinstance(ts, datetime.datetime):
            try:
                ts = datetime.datetime.fromisoformat(ts)
            except Exception:
                ts = datetime.datetime.utcnow()

        # Handle photo
        photo_url = None
        if getattr(det, "photo_base64", None):
            b64 = det.photo_base64
            if b64.startswith("data:"):
                b64 = b64.split(",", 1)[1]
            try:
                img_bytes = base64.b64decode(b64)
                filename = f"{det.employee_code or 'unknown'}_{uuid4().hex}.jpg"
                filepath = os.path.join(UPLOAD_DIR, filename)
                with open(filepath, "wb") as f:
                    f.write(img_bytes)
                photo_url = f"/uploaded_faces/{filename}"
            except Exception as e:
                print(f"[ERROR] Failed to save image: {e}")

        # Create DB record
        new_detection = Detection(
            employee_code=det.employee_code,
            timestamp=ts,
            camera_id=det.camera_id,
            photo_url=photo_url,
            confidence=det.confidence
        )
        db.add(new_detection)
        saved += 1

    db.commit()
    return {"status": "detection_uploaded", "saved": saved}

# ---------- Fetch all detections ----------
@router.get("/detections")
def get_detections(
    db: Session = Depends(get_db),
    user=Depends(require_role("admin", "master"))
):
    detections = db.query(Detection).order_by(Detection.timestamp.desc()).all()
    return [
        {
            "employee_code": str(d.employee_code or ""),
            "camera_id": d.camera_id,
            "timestamp": d.timestamp.isoformat() if d.timestamp else None,
            "confidence": d.confidence,
            "photo_url": d.photo_url
        }
        for d in detections
    ]

# ---------- Summary by Employee ----------
@router.get("/detections/summary/employee")
def get_detections_summary_by_employee(
    db: Session = Depends(get_db),
    user=Depends(require_role("admin", "master"))
):
    results = (
        db.query(Detection.employee_code, func.count(Detection.id))
        .group_by(Detection.employee_code)
        .all()
    )
    return [{"employee_code": code, "count": count} for code, count in results]

# ---------- Summary by Hour ----------
@router.get("/detections/summary/hourly")
def get_hourly_detection_counts(
    db: Session = Depends(get_db),
    user=Depends(require_role("admin", "master"))
):
    result = db.query(
        func.date_trunc('hour', Detection.timestamp).label('hour'),
        func.count().label('count')
    ).group_by('hour').order_by('hour').all()
    return [{"hour": row.hour, "count": row.count} for row in result]

# ---------- Summary by Station ----------
@router.get("/detections/summary/station")
def get_detection_summary_by_station(
    db: Session = Depends(get_db),
    user=Depends(require_role("admin", "master"))
):
    results = db.query(
        Detection.camera_id.label("station"),
        func.count(Detection.id).label("count")
    ).group_by(Detection.camera_id).all()
    return [{"station": r.station, "count": r.count} for r in results]

# ---------- Export CSV ----------
# ✅ Only admin can export
@router.get("/detections/export/csv")
def export_detections_csv(
    db: Session = Depends(get_db),
    user=Depends(require_role("admin"))
):
    detections = db.query(Detection).all()
    output = StringIO()
    writer = csv.writer(output)
    writer.writerow(["Employee Code", "Camera ID", "Timestamp", "Confidence", "Photo URL"])
    for d in detections:
        writer.writerow([d.employee_code, d.camera_id, d.timestamp, d.confidence, d.photo_url])
    output.seek(0)
    return StreamingResponse(output, media_type="text/csv", headers={
        "Content-Disposition": "attachment; filename=detections.csv"
    })
