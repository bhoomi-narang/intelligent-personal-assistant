from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from schemas.note_schema import NoteCreate, NoteUpdate
from models.notes import NoteTable
from services.user_service import get_user_by_id

def create_note(db:Session, user_id:int, note_data:NoteCreate):
    user = get_user_by_id(db, user_id)
    if not user:
        raise ValueError("User Not Found")
    note = NoteTable(
        **note_data.model_dump(),
        user_id=user_id
    )
    db.add(note)
    try:
        db.commit()
        db.refresh(note)
    except SQLAlchemyError:
        db.rollback()
        raise
    return note

def show_notes(db:Session, user_id:int):
    user = get_user_by_id(db, user_id)
    if not user:
        raise ValueError("User Not Found")
    return (
        db.query(NoteTable)\
        .filter(
            NoteTable.user_id==user_id
        )\
        .all()
    )

def update_note(db:Session, user_id:int, note_id:int, update_data:NoteUpdate):
    user = get_user_by_id(db, user_id)
    if not user:
        raise ValueError("User Not Found")
    note=(
        db.query(NoteTable)\
        .filter(
            NoteTable.id==note_id,
            NoteTable.user_id==user_id
        ).first()
    )
    if not note:
        raise ValueError("Note ID not found")
    for key, value in update_data.model_dump(exclude_unset=True).items():
        setattr(note, key, value)
    try:
        db.commit()
        db.refresh(note)
    except SQLAlchemyError:
        db.rollback()
        raise
    return note

def delete_note(db:Session, user_id:int, note_id:int):
    user = get_user_by_id(db, user_id)
    if not user:
        raise ValueError("User Not Found")
    note=(
        db.query(NoteTable)\
        .filter(
            NoteTable.id==note_id,
            NoteTable.user_id==user_id
        ).first()
    )
    if not note:
        raise ValueError("Note ID not found")
    db.delete(note)
    try:
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise
    return note