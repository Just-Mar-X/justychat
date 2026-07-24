from sqlalchemy.orm import Session

from app.models.message import Message


def send_message(
    db: Session,
    sender_id: int,
    chat_id: int,
    content: str,
):
    message = Message(
        sender_id=sender_id,
        chat_id=chat_id,
        content=content,
        message_type="text",
        is_read=False
    )

    db.add(message)
    db.commit()
    db.refresh(message)

    return message

def get_messages(
    db: Session,
    chat_id: int,
):
    return (
        db.query(Message)
        .filter(Message.chat_id == chat_id)
        .order_by(Message.created_at)
        .all()
    )