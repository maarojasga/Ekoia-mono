from fastapi import APIRouter, Depends
from sqlalchemy import desc
from sqlmodel import Session, select

from ...core import get_session
from ...models import ScannerRun
from ...services.alerts import build_alerts
from ...services.wrapped import wrapped_summary
from ..deps import get_user_or_404

router = APIRouter(prefix="/users", tags=["insights"])


@router.get("/{user_id}/wrapped")
def get_wrapped(user_id: str, session: Session = Depends(get_session)):
    user = get_user_or_404(session, user_id)
    return wrapped_summary(session, user)


@router.get("/{user_id}/alerts")
def get_alerts(user_id: str, session: Session = Depends(get_session)):
    user = get_user_or_404(session, user_id)
    last = session.exec(
        select(ScannerRun)
        .where(ScannerRun.user_id == user_id)
        .order_by(desc(ScannerRun.created_at))
    ).first()
    return {"alerts": build_alerts(user, last)}
