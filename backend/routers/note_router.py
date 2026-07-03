from fastapi import APIRouter, Depends, HTTPException
from schemas.note_schema import NoteCreate, NoteResponse, NoteUpdate
from sqlalchemy.orm import Session
from dependencies import get_db 
from services.notes_service import *
from typing import List
from models.user import UserTable
from auth.oauth import get_current_user

router = APIRouter(
    prefix="/notes",
    tags=["Notes"]
)

@router.post("/new-note", response_model=NoteResponse)
def add_note(
    note_data:NoteCreate,
    current_user:UserTable=Depends(get_current_user),
    db:Session=Depends(get_db)
    ):
    try:
        return create_note(db, current_user.id, note_data)
    except ValueError as e:
        raise HTTPException(
            status_code=409,
            detail=str(e)
        )

@router.get("/", response_model=List[NoteResponse])
def get_notes(
    current_user:UserTable=Depends(get_current_user),
    db:Session=Depends(get_db)
):
    return show_notes(db, current_user.id)

@router.put("/update/{note_id}", response_model=NoteResponse)
def update(
    note_id:int,
    note_data:NoteUpdate,
    current_user:UserTable=Depends(get_current_user),
    db:Session=Depends(get_db)
):
    try:
        return update_note(db, current_user.id, note_id, note_data)
    except Exception as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )
    
@router.delete("/delete/{note_id}", response_model=NoteResponse)
def delete(
    note_id:int,
    current_user:UserTable=Depends(get_current_user),
    db:Session=Depends(get_db)
):
    try:
        return delete_note(db, current_user.id, note_id)
    except Exception as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )