from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from ...core import get_session
from ...data import MISSIONS, mission_by_id
from ...models import UserMission
from ...schemas import CompleteMissionIn, MissionOut
from ...services.badges import issue_certificate_if_eligible
from ...services.gamification import difficulty_multiplier
from ...services.streak import update_streak
from ..deps import get_user_or_404

router = APIRouter(prefix="/users", tags=["missions"])


@router.get("/{user_id}/missions", response_model=list[MissionOut])
def list_missions(user_id: str, session: Session = Depends(get_session)):
    user = get_user_or_404(session, user_id)
    done = {
        r.mission_id
        for r in session.exec(select(UserMission).where(UserMission.user_id == user_id)).all()
    }
    out: list[MissionOut] = []
    for m in MISSIONS:
        if user.profile_type not in m["profiles"]:
            continue
        out.append(
            MissionOut(
                id=m["id"],
                title=m["title"],
                description=m["description"],
                skill_code=m["skill_code"],
                skill_name=m["skill_name"],
                duration_min=m["duration_min"],
                difficulty=m["difficulty"],
                profiles=m["profiles"],
                base_points=m["base_points"],
                completed=m["id"] in done,
            )
        )
    return out


@router.post("/{user_id}/missions/{mission_id}/complete")
def complete_mission(
    user_id: str,
    mission_id: str,
    body: CompleteMissionIn,
    session: Session = Depends(get_session),
):
    user = get_user_or_404(session, user_id)
    m = mission_by_id(mission_id)
    if not m or user.profile_type not in m["profiles"]:
        raise HTTPException(404, "Misión no disponible para tu perfil")
    exists = session.exec(
        select(UserMission).where(
            UserMission.user_id == user_id,
            UserMission.mission_id == mission_id,
        )
    ).first()
    if exists:
        raise HTTPException(400, "Misión ya completada")
    mult = difficulty_multiplier(body.difficulty)
    pts = int(m["base_points"] * mult)
    update_streak(user)
    user.ekopoints += pts
    row = UserMission(
        user_id=user_id,
        mission_id=mission_id,
        difficulty=body.difficulty,
        ekopoints_earned=pts,
    )
    session.add(row)
    session.add(user)
    session.flush()
    issue_certificate_if_eligible(session, user)
    session.commit()
    return {
        "ok": True,
        "ekopoints_earned": pts,
        "ekopoints_total": user.ekopoints,
        "streak_current": user.streak_current,
        "message": "¡Misión completada! Tu huella digital baja un paso.",
    }
