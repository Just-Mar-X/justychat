from sqlalchemy.orm import Session

from app.models.chat_member import ChatMember


def is_user_in_chat(
    db: Session,
    user_id: int,
    chat_id: int,
) -> bool:
    membership = (
        db.query(ChatMember)
        .filter(
            ChatMember.user_id == user_id,
            ChatMember.chat_id == chat_id,
        )
        .first()
    )

    return membership is not None