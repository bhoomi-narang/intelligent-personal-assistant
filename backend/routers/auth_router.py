from fastapi import APIRouter, Depends, HTTPException
from schemas.user_schema import UserCreate, UserResponse, UserLogIn
from sqlalchemy.orm import Session
from dependencies import get_db
from services.user_service import create_user
from services.user_service import login as login_user
from schemas.token_schema import Token

router = APIRouter(
    prefix = "/auth",
    tags = ["Authentication"] 
)

@router.post("/signup", response_model=UserResponse)
def signup(
    user_data:UserCreate,
    db:Session=Depends(get_db)
    ):
    try:
        return create_user(db, user_data)
    except ValueError as e:
        raise HTTPException(
            status_code=409,
            detail=str(e)
        )

@router.post("/login", response_model=Token)
def login(
    user_data:UserLogIn,
    db:Session=Depends(get_db)
    ):
    try:
        return login_user(db, user_data)
    except ValueError as e:
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )