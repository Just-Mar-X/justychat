from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import SessionLocal
from app.schemas.message import MessageResponse
from app.services.message_service import get_messages

router = APIRouter(prefix="/messages", tags=["Messages"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get(
    "/chat/{chat_id}",
    response_model=list[MessageResponse],
)
def get_chat_messages(
    chat_id: int,
    db: Session = Depends(get_db),
):
    return get_messages(db, chat_id)