from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base 

class User(Base):
__tablename__ = "users"
id = Column(Integer, primary_key=True)
email = Column(String, unique=True)
password = Column(String)
tasks = relationship("tasks", back_populates "owner")

class Task(Base):
__tablename__ : "tasks"
id = Column(Integer, primary_key=true)
title = Column(String)
owner_id = Column(Integer, ForeignKey=("users.id"))
owner = relationship("User", back_populates="tasks")