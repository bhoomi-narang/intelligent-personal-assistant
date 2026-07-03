from pydantic import BaseModel

# creating Note Schema for create note
class NoteCreate(BaseModel):
    title: str
    content: str

# note schema for response
class NoteResponse(BaseModel):
    title: str
    content: str

# note schema for note update
class NoteUpdate(BaseModel):
    title: str | None = None
    content: str | None = None
