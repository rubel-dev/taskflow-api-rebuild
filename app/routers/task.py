from fastapi import APIRouter, Depends, HTTPException

from app.core.dependencies import get_current_user
from app.dependency import get_db
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate
from sqlalchemy.orm import Session
router = APIRouter()

@router.post('/tasks')
def create_task(
    task: TaskCreate,
    db:Session = Depends(get_db),
    user_id:int = Depends(get_current_user)
    ):

    new_task = Task(
        title = task.title,
        description = task.description,
        user_id = user_id
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task


@router.get('/tasks')
def get_tasks(
    db:Session = Depends(get_db),
    user_id:int = Depends(get_current_user)
):
    tasks = db.query(Task).filter(Task.user_id == user_id).all()
    return tasks


@router.get('/tasks/{task_id}')
def get_task(
    task_id:int,
    db:Session = Depends(get_db),
    user_id:int = Depends(get_current_user)
):
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == user_id
        ).first()
    if not task:
        raise HTTPException(
            status_code=404,
            detail='Task not found'
        )
    return task

@router.put('/tasks/{task_id}')
def update_task(
    task_id: int,
    task :TaskUpdate,
    db:Session = Depends(get_db),
    user_id: int = Depends(get_current_user)
):
    task_db = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == user_id
        
        ).first()
    if not task_db:
        raise HTTPException(
            status_code=404,
            detail='Task not found'
        )
    task_db.title = task.title
    task_db.description = task.description
    task_db.completed = task.completed
    db.commit()
    db.refresh(task_db)
    return task_db


@router.delete('/tasks/{task_id}')
def delete_task(
    task_id: int,
    db:Session = Depends(get_db),
    user_id:int  = Depends(get_current_user)
):
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == user_id
        ).first()
    if not task:
        raise HTTPException(
            status_code=404,
            detail='Task not found'
        )
    db.delete(task)
    db.commit()
    return {"message":"task deleted successfully"}

@router.get("/me")
def me(user_id: int = Depends(get_current_user)):
    return {"user_id": user_id}