from fastapi import APIRouter, Depends, HTTPException
from schemas.task_schema import TaskCreate, TaskResponse, TaskUpdate
from sqlalchemy.orm import Session
from dependencies import get_db 
from services.tasks_service import *
from typing import List
from models.user import UserTable
from auth.oauth import get_current_user

router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

@router.post("/new-task", response_model=TaskResponse)
def add_task(
    task_data:TaskCreate,
    current_user:UserTable=Depends(get_current_user),
    db:Session=Depends(get_db)
    ):
    try:
        return create_task(db, current_user.id, task_data)
    except ValueError as e:
        raise HTTPException(
            status_code=409,
            detail=str(e)
        )

@router.get("/", response_model=List[TaskResponse])
def get_tasks(
    current_user:UserTable=Depends(get_current_user),
    db:Session=Depends(get_db)
):
    return show_tasks(db, current_user.id)

@router.put("/update/{task_id}", response_model=TaskResponse)
def update(
    task_id:int,
    task_data:TaskUpdate,
    current_user:UserTable=Depends(get_current_user),
    db:Session=Depends(get_db)
):
    try:
        return update_task(db, current_user.id, task_id, task_data)
    except Exception as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )
    
@router.delete("/delete/{task_id}", response_model=TaskResponse)
def delete(
    task_id:int,
    current_user:UserTable=Depends(get_current_user),
    db:Session=Depends(get_db)
):
    try:
        return delete_task(db, current_user.id, task_id)
    except Exception as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )
    
@router.put("/mark-complete/{task_id}", response_model=TaskResponse)
def complete(
    task_id:int,
    current_user:UserTable=Depends(get_current_user),
    db:Session=Depends(get_db)
):
    try:
        return task_complete(db, current_user.id, task_id)
    except Exception as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )