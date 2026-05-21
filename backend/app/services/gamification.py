from sqlmodel import Session, select

from ..config import CERT_MIN_MISSIONS, CERT_MIN_POINTS, CERT_MIN_SKILLS
from ..data import mission_by_id
from ..models import User, UserMission


def difficulty_multiplier(d: int) -> float:
    return {1: 1.0, 2: 1.25, 3: 1.6}.get(d, 1.0)


def user_stats(session: Session, user_id: str) -> dict:
    completions = session.exec(
        select(UserMission).where(UserMission.user_id == user_id)
    ).all()
    skills = {
        mission_by_id(c.mission_id)["skill_code"]
        for c in completions
        if mission_by_id(c.mission_id)
    }
    return {
        "missions_completed": len(completions),
        "unique_skills": len(skills),
    }


def certificate_eligible(session: Session, user: User) -> bool:
    s = user_stats(session, user.id)
    if s["missions_completed"] >= CERT_MIN_MISSIONS and s["unique_skills"] >= CERT_MIN_SKILLS:
        return True
    if user.ekopoints >= CERT_MIN_POINTS:
        return True
    return False
