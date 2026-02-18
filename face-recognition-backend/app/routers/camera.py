# app/routers/camera.py
from app.deps.roles import require_role
from fastapi import APIRouter, Depends, Body
from sqlalchemy.orm import Session
from datetime import datetime, timedelta, timezone
from app.database import SessionLocal
from app.models.camera import CameraStatus, Camera
from app.schemas.camera import CameraHeartbeat
from typing import List

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ✅ Register cameras (only admin)
@router.post("/cameras/register")
def register_cameras(
    cameras: List[dict] = Body(...),
    db: Session = Depends(get_db),
    user=Depends(require_role("admin"))
):
    saved = 0
    for cam in cameras:
        exists = db.query(Camera).filter(Camera.camera_id == cam["camera_id"]).first()
        if exists:
            continue
        new_cam = Camera(camera_id=cam["camera_id"], location=cam.get("location"))
        db.add(new_cam)
        saved += 1
    db.commit()
    return {"status": "cameras_registered", "saved": saved}

# ✅ Heartbeat update (device → no role required)
@router.post("/cameras/status")
def update_camera_status(heartbeat: CameraHeartbeat, db: Session = Depends(get_db)):
    camera = db.query(CameraStatus).filter(CameraStatus.camera_id == heartbeat.camera_id).first()
    now = datetime.now(timezone.utc)

    last = heartbeat.last_heartbeat or now
    if isinstance(last, datetime) and last.tzinfo is None:
        last = last.replace(tzinfo=timezone.utc)

    if camera:
        camera.last_heartbeat = last
        if heartbeat.location:
            camera.location = heartbeat.location
    else:
        new = CameraStatus(
            camera_id=heartbeat.camera_id,
            last_heartbeat=last,
            location=heartbeat.location
        )
        db.add(new)

    db.commit()
    return {"status": "updated"}

# ✅ Get all camera statuses (admin + master)
@router.get("/cameras/statuses")
def get_camera_statuses(
    db: Session = Depends(get_db),
    user=Depends(require_role("admin", "master"))
):
    now = datetime.utcnow()
    cameras = db.query(CameraStatus).all()
    statuses = []
    for cam in cameras:
        is_online = (now - cam.last_heartbeat) < timedelta(minutes=2) if cam.last_heartbeat else False
        statuses.append({
            "camera_id": cam.camera_id,
            "last_ping": cam.last_heartbeat.replace(tzinfo=timezone.utc).isoformat() if cam.last_heartbeat else None,
            "location": cam.location,
            "status": "Online" if is_online else "Offline"
        })
    return statuses

# ✅ Online/offline summary (admin + master)
@router.get("/cameras/statuses/summary")
def get_camera_status_summary(
    db: Session = Depends(get_db),
    user=Depends(require_role("admin", "master"))
):
    now = datetime.utcnow()
    online, offline = 0, 0
    cameras = db.query(CameraStatus).all()
    for cam in cameras:
        if cam.last_heartbeat and (now - cam.last_heartbeat) < timedelta(minutes=2):
            online += 1
        else:
            offline += 1
    return {"online": online, "offline": offline}
