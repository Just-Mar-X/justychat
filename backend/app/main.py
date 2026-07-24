from fastapi import FastAPI

from app.core.config import settings

from app.api.v1.auth import router as auth_router
from app.api.v1.users import router as users_router
from app.api.v1.chats import router as chats_router
from app.api.v1.messages import router as messages_router
from app.websocket.routes import router as websocket_router
from app.api.routes import messages

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(chats_router)
app.include_router(messages_router)
app.include_router(websocket_router)
app.include_router(messages.router)

@app.get("/")
def root():
    return {"message": "Welcome to JustyChat API"}cd..