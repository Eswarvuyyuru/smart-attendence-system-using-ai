from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import employee
from app.routers import batch_upload
from app.routers import detection
from app.routers import camera  
from app.routers import auth
from app.dependencies.db import Base, engine
from app.models import user
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # You can restrict this later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(employee.router)
app.include_router(batch_upload.router)
app.include_router(detection.router)
app.include_router(camera.router)
app.include_router(auth.auth_router, tags=["Auth"])
app.mount("/uploaded_faces", StaticFiles(directory="uploaded_faces"), name="uploaded_faces")
