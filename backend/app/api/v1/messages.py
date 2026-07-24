from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.deps import get_current_user
from app.db.dependencies import get_db
from app.models.user import User
from app.schemas.message import MessageResponse
from app.services.message_service import get_messages
from app.services.chat_member_service import is_user_in_chat

router = APIRouter(
    prefix="/api/v1/messages",
    tags=["Messages"],
)


@router.get(
    "/chat/{chat_id}",
    response_model=list[MessageResponse],
)
def get_chat_messages(
    chat_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if not is_user_in_chat(
        db=db,
        user_id=current_user.id,
        chat_id=chat_id,
    ):
        raise HTTPException(
            status_code=403,
            detail="You are not a member of this chat.",
        )

    return get_messages(
        db=db,
        chat_id=chat_id,
    )