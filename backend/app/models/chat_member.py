from sqlalchemy import ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class ChatMember(Base):
    __tablename__ = "chat_members"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    chat_id: Mapped[int] = mapped_column(
        ForeignKey("chats.id")
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id")
    )

    chat = relationship("Chat", back_populates="members")
    user = relationship("User")
    user = relationship("User", back_populates="memberships")