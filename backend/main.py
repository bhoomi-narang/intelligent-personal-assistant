from fastapi import FastAPI
from routers.user_router import router as user_router
from routers.note_router import router as note_router
from routers.task_router import router as task_router
from routers.auth_router import router as auth_router
from models.user import UserTable
from models.notes import NoteTable
from models.tasks import TaskTable

from database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(user_router)
app.include_router(note_router)
app.include_router(task_router)
app.include_router(auth_router)
