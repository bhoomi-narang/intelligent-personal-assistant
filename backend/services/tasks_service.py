from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from schemas.task_schema import TaskCreate, TaskUpdate
from models.tasks import TaskTable
from services.user_service import get_user_by_id

def create_task(db:Session, user_id:int, task_data:TaskCreate):
    user = get_user_by_id(db, user_id)
    if not user:
        raise ValueError("User Not Found")
    task = TaskTable(
        **task_data.model_dump(),
        user_id=user_id
    )
    db.add(task)
    try:
        db.commit()
        db.refresh(task)
    except SQLAlchemyError:
        db.rollback()
        raise
    return task

def show_tasks(db:Session, user_id:int):
    user = get_user_by_id(db, user_id)
    if not user:
        raise ValueError("User Not Found")
    return (
        db.query(TaskTable)\
        .filter(
            TaskTable.user_id==user_id
        )\
        .all()
    )

def update_task(db:Session, user_id:int, task_id:int, update_data:TaskUpdate):
    user = get_user_by_id(db, user_id)
    if not user:
        raise ValueError("User Not Found")
    task=(
        db.query(TaskTable)\
        .filter(
            TaskTable.id==task_id,
            TaskTable.user_id==user_id
        ).first()
    )
    if not task:
        raise ValueError("Task ID not found")
    for key, value in update_data.model_dump(exclude_unset=True).items():
        setattr(task, key, value)
    try:
        db.commit()
        db.refresh(task)
    except SQLAlchemyError:
        db.rollback()
        raise
    return task

def delete_task(db:Session, user_id:int, task_id:int):
    user = get_user_by_id(db, user_id)
    if not user:
        raise ValueError("User Not Found")
    task=(
        db.query(TaskTable)\
        .filter(
            TaskTable.id==task_id,
            TaskTable.user_id==user_id
        ).first()
    )
    if not task:
        raise ValueError("Task ID not found")
    db.delete(task)
    try:
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise
    return task

def task_complete(db:Session, user_id:int, task_id:int):
    user = get_user_by_id(db, user_id)
    if not user:
        raise ValueError("User Not Found")
    task=(
        db.query(TaskTable)\
        .filter(
            TaskTable.id==task_id,
            TaskTable.user_id==user_id
        ).first()
    )
    if not task:
        raise ValueError("Task ID not found")
    task.status="Completed"
    try:
        db.commit()
        db.refresh(task)
    except SQLAlchemyError:
        db.rollback()
        raise
    return task
    
