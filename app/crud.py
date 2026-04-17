from sqlalchemy.orm import Session
from . import models, auth

def create_user(db: Session, email: str, password: str):
    hashed = auth.hash_password(password)
    user = models.User(email=email, password=hashed)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def authenticate_user(db: Session, email: str, password: str):
    user = db.query(models.User).filter(models.User.email == email).first()
    if user and auth.verify_password(password, user.password):
        return user
    return None

def create_task(db: Session, title: str, user_id: int):
    task = models.Task(title=title, owner_id=user_id)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task