from sqlalchemy import Column, Integer, String
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)  # railway ID
    password_hash = Column(String, nullable=False)
    role = Column(String, default="master")  # "admin" or "master"
    station = Column(String, nullable=True)  # only for station master
