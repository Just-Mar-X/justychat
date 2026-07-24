from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


# Register models
import app.models.user
import app.models.chat
import app.models.chat_member
import app.models.message