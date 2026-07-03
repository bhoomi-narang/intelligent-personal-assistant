from pydantic import BaseModel
from enum import Enum

class ConvCreate(BaseModel):
    title:str

class ConvResponse(BaseModel):
    title:str

class Role(str, Enum):
    user = "user"
    assistant = "assistant"
    system = "system"

class ChatCreate(BaseModel):
    role:Role
    message:str

class ChatResponse(BaseModel):
    role:Role
    message:str