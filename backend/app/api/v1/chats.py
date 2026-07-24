from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.deps import get_current_user
from app.db.dependencies import get_db
from app.models.user import User
from app.schemas.chat import ChatCreate, ChatResponse
from app.services.chat_service import create_chat

router = APIRouter(
    prefix="/api/v1/chats",
    tags=["Chats"],
)


@router.post("/", response_model=ChatResponse)
def new_chat(
    data: ChatCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    try:
        return create_chat(
            db=db,
            current_user_id=current_user.id,
            other_user_id=data.user_id,
        )
    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )