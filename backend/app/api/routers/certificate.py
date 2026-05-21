import json

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from ...core import get_session
from ...models import BadgeRecord
from ..deps import get_user_or_404

router = APIRouter(prefix="/users", tags=["certificate"])


@router.get("/{user_id}/certificate")
def get_certificate(user_id: str, session: Session = Depends(get_session)):
    get_user_or_404(session, user_id)
    badge = session.exec(select(BadgeRecord).where(BadgeRecord.user_id == user_id)).first()
    if not badge:
        raise HTTPException(
            404,
            "Aún no tienes certificado. Completa más misiones o suma EkoPuntos.",
        )
    return json.loads(badge.assertion_json)
