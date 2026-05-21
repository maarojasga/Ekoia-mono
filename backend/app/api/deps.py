from fastapi import HTTPException
from sqlmodel import Session

from ..models import User


def get_user_or_404(session: Session, user_id: str) -> User:
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(404, "Usuario no encontrado")
    return user
