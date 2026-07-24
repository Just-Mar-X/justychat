from sqlalchemy.orm import Session

from app.models.chat import Chat
from app.models.chat_member import ChatMember
from app.models.user import User


def create_chat(
    db: Session,
    current_user_id: int,
    other_user_id: int,
):
    other_user = (
        db.query(User)
        .filter(User.id == other_user_id)
        .first()
    )

    if other_user is None:
        raise ValueError("User does not exist")

    chat = Chat(
        is_group=False,
    )

    db.add(chat)
    db.flush()

    db.add(
        ChatMember(
            chat_id=chat.id,
            user_id=current_user_id,
        )
    )

    db.add(
        ChatMember(
            chat_id=chat.id,
            user_id=other_user_id,
        )
    )

    db.commit()
    db.refresh(chat)

    return chat