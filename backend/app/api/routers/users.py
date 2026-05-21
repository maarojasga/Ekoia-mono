import json
import uuid

from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from ...core import get_session
from ...models import BadgeRecord, User
from ...schemas import OnboardingIn, UserStateOut
from ...services.gamification import certificate_eligible, user_stats
from ..deps import get_user_or_404

router = APIRouter(prefix="/users", tags=["users"])


@router.post("")
def create_user(body: OnboardingIn, session: Session = Depends(get_session)):
    uid = str(uuid.uuid4())
    user = User(
        id=uid,
        display_name=body.display_name.strip(),
        profile_type=body.profile_type,
        city=body.city,
        onboarding_json=json.dumps(
            {
                "main_device": body.main_device,
                "sustainability_interest": body.sustainability_interest,
                "daily_screen_hours": body.daily_screen_hours,
            },
            ensure_ascii=False,
        ),
    )
    session.add(user)
    session.commit()
    return {"user_id": uid, "message": "Bienvenido a EkoIA"}


@router.get("/{user_id}/state", response_model=UserStateOut)
def get_state(user_id: str, session: Session = Depends(get_session)):
    user = get_user_or_404(session, user_id)
    stats = user_stats(session, user_id)
    eligible = certificate_eligible(session, user)
    badge = session.exec(select(BadgeRecord).where(BadgeRecord.user_id == user_id)).first()
    return UserStateOut(
        user_id=user.id,
        display_name=user.display_name,
        profile_type=user.profile_type,  # type: ignore[arg-type]
        ekopoints=user.ekopoints,
        streak_current=user.streak_current,
        streak_best=user.streak_best,
        missions_completed=stats["missions_completed"],
        unique_skills_touched=stats["unique_skills"],
        certificate_eligible=eligible,
        has_certificate=badge is not None,
    )
