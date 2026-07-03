from database import Base
from sqlalchemy import Integer, Column, String
from sqlalchemy.orm import relationship

# User table

class UserTable(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, nullable=False)
    email = Column(String, nullable=False)
    hashed_pwd = Column(String, nullable=False)
    notes = relationship(
        "NoteTable",
        back_populates="user",
        cascade="all, delete-orphan"
    )
    tasks = relationship(
        "TaskTable",
        back_populates="user",
        cascade="all, delete-orphan"
    )
    # conversation=relationship(
    #     "ConversationTable",
    #     back_populates="user",
    #     cascade="all, delete-orphan"
    # )
