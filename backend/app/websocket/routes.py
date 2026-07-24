from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.db.session import SessionLocal
from app.websocket.connection_manager import manager
from app.services.message_service import send_message
from app.core.auth import get_current_user
from app.services.chat_member_service import is_user_in_chat

router = APIRouter()


@router.websocket("/ws/chat/{chat_id}")
async def websocket_endpoint(
    websocket: WebSocket,
    chat_id: int,
):
    db = SessionLocal()

    token = websocket.query_params.get("token")

    if token is None:
        await websocket.close(code=1008)
        db.close()
        return

    current_user = get_current_user(
        token=token,
        db=db,
    )

    if current_user is None:
        await websocket.close(code=1008)
        db.close()
        return

    if not is_user_in_chat(
        db=db,
        user_id=current_user.id,
        chat_id=chat_id,
    ):
        await websocket.close(code=1008)
        db.close()
        return

    # Only authenticated users connect
    await manager.connect(chat_id, websocket)

    try:
        while True:
            data = await websocket.receive_text()

            message = send_message(
                db=db,
                sender_id=current_user.id,
                chat_id=chat_id,
                content=data,
            )

            await manager.broadcast(
                chat_id,
                {
                    "id": message.id,
                    "chat_id": message.chat_id,
                    "sender_id": message.sender_id,
                    "content": message.content,
                    "message_type": message.message_type,
                    "is_read": message.is_read,
                    "created_at": message.created_at.isoformat(),
                },
            )

    except WebSocketDisconnect:
        manager.disconnect(chat_id, websocket)

    finally:
        db.close()