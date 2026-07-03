from pydantic import BaseModel

# task Schema for craete task
class TaskCreate(BaseModel):
    title: str
    content: str
    status: str

# task schema for task response
class TaskResponse(BaseModel):
    title: str
    content: str
    status: str

# task schema for task updation
class TaskUpdate(BaseModel):
    title: str | None = None
    content: str | None = None
    status: str | None = None