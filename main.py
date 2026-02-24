from fastapi import FastAPI, Response
from database import Base, engine
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal
import models, schemas, crud
from typing import List
from authx import AuthX, AuthXConfig

Base.metadata.create_all(bind=engine)

app = FastAPI()

config = AuthXConfig()
config.JWT_SECRET_KEY = "SECRET_KEY"
config.JWT_ACCESS_COOKIE_NAME = "my_acces_token"
config.JWT_TOKEN_LOCATION = ["headers", "cookies"]
config.JWT_COOKIE_CSRF_PROTECT = False

security = AuthX(config=config)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@security.set_subject_getter
def get_user(uid: str, db: Session = Depends(get_db)):
    return schemas.TokenUser(id=int(uid))

@app.post("/register", response_model=schemas.User)
def register_new_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_username(db, username=user.username)
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")

    new_user = crud.create_user(db=db, user=user)
    return new_user

@app.post("/login")
def login(creds: schemas.UserLoginSchema, 
          response: Response, 
          db: Session = Depends(get_db)):
    user = crud.get_user_by_username(db, username=creds.username)
    if not user or user.password != creds.password:
        raise HTTPException(status_code=401, detail="Incorrect username or password")

    token = security.create_access_token(uid=str(user.id))
    response.set_cookie(config.JWT_ACCESS_COOKIE_NAME, token)

    return {"access_token": token}

@app.post("/tasks/", response_model=schemas.Task, dependencies=[Depends(security.access_token_required)])
def create_task(task: schemas.TaskCreate,
                db: Session = Depends(get_db),
                user: schemas.TokenUser = Depends(security.get_current_subject)):
    return crud.create_task(db=db, task=task, user_id=user.id)

@app.get("/tasks/", response_model=List[schemas.Task], dependencies=[Depends(security.access_token_required)])
def get_all_tasks(db: Session = Depends(get_db),
                  user: schemas.TokenUser = Depends(security.get_current_subject)):
    return crud.get_tasks(db, user_id=user.id)

@app.patch("/tasks/{task_id}", response_model=schemas.Task, dependencies=[Depends(security.access_token_required)])
def edit_task(task_id: int, task: schemas.TaskUpdate, db: Session = Depends(get_db), user: schemas.TokenUser = Depends(security.get_current_subject)):
    current_task_uid = crud.get_uid_by_id(db, task_id)

    if current_task_uid is None:
        raise HTTPException(status_code=404, detail="Task not found")
    if current_task_uid != user.id:
        raise HTTPException(status_code=403, detail="Not your task")
    
    updated_task = crud.update_task(db, task_id=task_id, task_update=task)
    return updated_task
