from pydantic import BaseModel, EmailStr, Field
from typing import Annotated, Optional

# creating user schema for signup 
class UserCreate(BaseModel):
    username:Annotated[str, Field(..., max_length=50)]
    email:EmailStr
    password:Annotated[str, Field(..., min_length=8)]


# creating user schema fro log in 
class UserLogIn(BaseModel):
    username:Annotated[str, Field(..., max_length=50)]
    email:EmailStr
    password:Annotated[str, Field(..., min_length=8)]


# craeting user schema for user response
class UserResponse(BaseModel): 
    id:int
    username:Annotated[str, Field(..., max_length=50)]
    email:EmailStr

class UserUpdate(BaseModel):
    username:Optional[str]=None
    email:Optional[EmailStr]=None
    password:Optional[str]=None