from jose import JWTError

from sqlalchemy.orm import Session

from app.models.user import User
from app.core.token import decode_access_token


def get_current_user(
    token: str,
    db: Session,
):
    """
    Decode a JWT and return the authenticated user.
    """

    try:
        payload = decode_access_token(token)
    except JWTError:
        return None

    user_id = payload.get("sub")

    if user_id is None:
        return None

    user = (
        db.query(User)
        .filter(User.id == int(user_id))
        .first()
    )

    return user