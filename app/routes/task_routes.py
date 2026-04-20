from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, auth
from ..deps import get_db

router = APIRouter()

# CREATE TASK
@router.post("/tasks")
def create_task(task: schemas.TaskCreate,
                db: Session = Depends(get_db),
                user=Depends(auth.get_current_user)):

    db_user = db.query(models.User).filter(models.User.username == user).first()

    new_task = models.Task(
        title=task.title,
        owner_id=db_user.id
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


# GET ALL TASKS (ONLY USER'S TASKS)
@router.get("/tasks")
def get_tasks(db: Session = Depends(get_db),
              user=Depends(auth.get_current_user)):

    db_user = db.query(models.User).filter(models.User.username == user).first()

    tasks = db.query(models.Task).filter(models.Task.owner_id == db_user.id).all()

    return tasks


# GET SINGLE TASK
@router.get("/tasks/{id}")
def get_task(id: int,
             db: Session = Depends(get_db),
             user=Depends(auth.get_current_user)):

    task = db.query(models.Task).filter(models.Task.id == id).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return task


# MARK TASK COMPLETE
@router.put("/tasks/{id}")
def complete_task(id: int,
                  db: Session = Depends(get_db),
                  user=Depends(auth.get_current_user)):

    task = db.query(models.Task).filter(models.Task.id == id).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    task.completed = True
    db.commit()

    return task


# DELETE TASK
@router.delete("/tasks/{id}")
def delete_task(id: int,
                db: Session = Depends(get_db),
                user=Depends(auth.get_current_user)):

    task = db.query(models.Task).filter(models.Task.id == id).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    db.delete(task)
    db.commit()

    return {"message": "Task deleted"}

# routes/tasks.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Task
from app.schemas import TaskUpdate
from app.dependencies import get_current_user

router = APIRouter()

@router.put("/tasks/{task_id}")
def update_task(
    task_id: int,
    payload: TaskUpdate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == user.id
    ).first()

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    # 🔥 THIS IS IMPORTANT
    if payload.title is not None:
        task.title = payload.title

    if payload.completed is not None:
        task.completed = payload.completed

    db.commit()
    db.refresh(task)
    return task