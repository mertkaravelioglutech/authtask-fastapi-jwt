from fastapi import FastAPI, depends
from sqlalchemy.orm import Session
from .database import engine, SessionLocal

model.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
db = SessionLocal
try:
yield db 
finally:
db.close()

@app.post("/register")
def register(email: str, password: str, db: Session = Depends(get_db))
return crud.create_user(db, email, password)

@app.post("/login")
def login(email: str, password: str, db: Session = Depends(get_db))

if not user:
return {"error": "invalid credentials"}
token = auth.create_token({"user_id": user.id})

return {"access_token": token}

@app.post("/tasks")
def create_task(title: str, user_id: int, db: Session = Depends(get_db))
return crud.create_task(db, title, user_id)
