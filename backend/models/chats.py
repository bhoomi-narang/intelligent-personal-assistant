# from database import Base
# from sqlalchemy import Integer, String, Column, ForeignKey, DateTime, Text
# from sqlalchemy.orm import relationship
# from datetime import datetime, timezone

# class ChatTable(Base):
#     __tablename__="chats"
#     id=Column(Integer, primary_key=True, index=True)
#     role=Column(String, nullable=False)
#     message=Column(Text, nullable=False)
#     created_on=Column(DateTime, default=lambda: datetime.now(timezone.utc))
#     conv_id=Column(Integer, ForeignKey("conversations.id"))

#     conversation=relationship(
#         "ConversationTable",
#         back_populates="chats"
#     )