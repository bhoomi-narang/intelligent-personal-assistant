from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas.user_schema import UserResponse, UserUpdate
from dependencies import get_db
from services.user_service import update_user, delete_user
from auth.oauth import get_current_user
from models.user import UserTable


router = APIRouter(
    prefix = "/profile",
    tags = ["Users"]
)

@router.get("/profile")
def profile(
    current_user: UserTable = Depends(get_current_user)
):
    return current_user

@router.get("/", response_model=UserResponse)
def user(
    current_user:UserTable=Depends(get_current_user),
):
    return current_user

# @router.get("/", response_model=List[UserResponse])
# def users(
#     db:Session=Depends(get_db)
# ):
#     return get_users(db)

@router.put("/update", response_model=UserResponse)
def update(
    user:UserUpdate,
    current_user:UserTable=Depends(get_current_user),
    db:Session=Depends(get_db)
):
    try:
        return update_user(db, current_user.id, user)
    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )

@router.delete("/delete", response_model=UserResponse)
def delete(
    current_user:UserTable=Depends(get_current_user),
    db:Session=Depends(get_db)
):
    try:
        return delete_user(db, current_user.id)
    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )
    
