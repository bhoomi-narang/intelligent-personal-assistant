from database import Base
from sqlalchemy import Integer, String, Column, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone

# Task Table
class TaskTable(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    status = Column(String, nullable=False)
    created_on = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    edited_on = Column(DateTime, nullable=True, onupdate=lambda: datetime.now(timezone.utc))

    user_id = Column(Integer, ForeignKey("users.id"))
    user = relationship(
        "UserTable",
        back_populates="tasks"
    )























# class Task:
#     def __init__(self, id, title, content, status, creation, edited=None):
#         self.id = id
#         self.title = title
#         self.content = content
#         self.status = status
#         self.created_on = creation
#         self.edited_on = edited

#     def to_dict(self):
#         return{
#             "id": self.id,
#             "title": self.title,
#             "content": self.content,
#             "status": self.status,
#             "created_on": self.created_on,
#             "edited_on": self.edited_on
#         }

#     @classmethod
#     def from_dict(cls, data):
#         return cls(
#             data["id"],
#             data["title"],
#             data["content"],
#             data["status"],
#             data["created_on"],
#             data.get("edited_on")
#         )