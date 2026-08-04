from sqlalchemy.orm import Session
from schemas.user_schema import UserCreate, UserLogIn, UserUpdate
from models.user import UserTable
from auth.password import hash_pwd, pwd_verify
from auth.jwt_handler import create_access_token


def get_user_by_email(db:Session, email:str):
    return ( db.query(UserTable)\
    .filter(UserTable.email == email)\
    .first())
    

def create_user(db:Session, user_data:UserCreate):
    existing_user_email = get_user_by_email(db, user_data.email)
    existing_user_name = db.query(UserTable)\
    .filter(UserTable.username == user_data.username)\
    .first()

    if existing_user_email :
        raise ValueError("Email Already Exists")
    if existing_user_name:
        raise ValueError("Username Already Exists")
    user_dict = user_data.model_dump()
    user_dict["hashed_pwd"] = hash_pwd(user_dict.pop("password"))
    
    user = UserTable(**user_dict)

    db.add(user)
    try:
        db.commit()
        db.refresh(user)
    except:
        db.rollback()
        raise
    return user

def login(db:Session, login_user_data: UserLogIn):
    user = get_user_by_email(db, login_user_data.email)

    if not user:
        raise ValueError("Invalid Email.")
    if not pwd_verify(login_user_data.password, user.hashed_pwd):
        raise ValueError("Invalid Password.")
    
    access_token = create_access_token(
        data ={
            "sub":str(user.id)
        }
    )
        
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
        "id": user.id,
        "username": user.username,
        "email": user.email
        }
    }

def get_user_by_id(db:Session, user_id:int):
    user = (
        db.query(UserTable)\
        .filter(UserTable.id==user_id)\
        .first()
    )
    if not user:
        raise ValueError("User Not Found")
    return user

def get_users(db:Session):
    return db.query(UserTable).all()

def update_user(db:Session, user_id:int, user_data:UserUpdate):
    user = (
        db.query(UserTable)\
        .filter(UserTable.id==user_id)\
        .first()
    )
    if not user:
        raise ValueError("User not Found.")
    for key, value in user_data.model_dump(exclude_unset=True).items():
        setattr(user, key, value)
    if user_data.email:
        existing=get_user_by_email(db, user_data.email)
        if existing and existing.id!=user_id:
            raise ValueError("Email Already Exists")
    try:
        db.commit()
        db.refresh(user)
    except:
        db.rollback()
        raise
    return user

def delete_user(db:Session, user_id):
    user = (
        db.query(UserTable)\
        .filter(UserTable.id==user_id)\
        .first()
    )
    if not user:
        raise ValueError("User not Found.")
    db.delete(user)
    try:
        db.commit()
    except:
        db.rollback()
        raise
    return user
