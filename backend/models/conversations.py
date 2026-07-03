# from database import Base
# from sqlalchemy import Integer, String, Column, ForeignKey, DateTime
# from sqlalchemy.orm import relationship
# from datetime import datetime, timezone

# class ConversationTable(Base):
#     __tablename__="conversations"

#     id=Column(Column, primary_key=True, index=True)
#     title=Column(String, nullable=False)
#     created_on=Column(DateTime, default=lambda: datetime.now(timezone.utc))

#     user_id=Column(Integer, ForeignKey("users.id"))
#     chats=relationship(
#         "ChatTable",
#         back_populates="conversation",
#         cascade="all, delete-orphan"
#     )
#     user=relationship(
#         "UserTable",
#         back_populates="conversation"
#     )
