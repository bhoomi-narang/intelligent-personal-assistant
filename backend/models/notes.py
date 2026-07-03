from database import Base
from sqlalchemy import Integer, String, Column, DateTime, ForeignKey
from datetime import datetime, timezone
from sqlalchemy.orm import relationship

#  Note Table
class NoteTable(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    created_on = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    edited_on = Column(DateTime, nullable=True, onupdate=lambda: datetime.now(timezone.utc))

    user_id = Column(Integer, ForeignKey("users.id"))
    user = relationship(
        "UserTable",
        back_populates="notes"
    )


 










































# class Note:
#     def __init__(self, id, title, content, created_on, edited_on = None):
#         self.id = id
#         self.title = title
#         self.content = content
#         self.created_on = created_on
#         self.edited_on = edited_on

#     def to_dict(self):
#         return{
#             "id": self.id,
#             "title": self.title,
#             "content": self.content,
#             "created_on": self.created_on,
#             "edited_on": self.edited_on,
#         }
    
   
#     @classmethod
#     def from_dict(cls, data):
#         return cls(
#             data["id"],
#             data["title"],
#             data["content"],
#             data["created_on"],
#             data.get("edited_on")
#         )