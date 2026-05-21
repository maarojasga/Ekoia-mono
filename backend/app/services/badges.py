import hashlib
import json
from datetime import datetime

from sqlmodel import Session, select

from ..config import BADGE_BASE_URL, BADGE_SALT
from ..data import mission_by_id
from ..models import BadgeRecord, User, UserMission
from .gamification import certificate_eligible


def build_open_badge_assertion(user: User, session: Session) -> dict:
    assertion_id = f"{BADGE_BASE_URL}/assertions/{user.id}"
    hashed = hashlib.sha256(f"{BADGE_SALT}{user.id}".encode()).hexdigest()
    skills = set()
    for row in session.exec(select(UserMission).where(UserMission.user_id == user.id)).all():
        mdef = mission_by_id(row.mission_id)
        if mdef:
            skills.add(mdef["skill_name"])
    badge_class = {
        "@context": "https://w3id.org/openbadges/v2",
        "id": f"{BADGE_BASE_URL}/badges/gds-fundamentos",
        "type": "BadgeClass",
        "name": "EkoIA · Green Digital Skills (Fundamentos)",
        "description": "Certificación verificable nivel MVP: hábitos digitales sostenibles y misiones en EkoIA.",
        "image": f"{BADGE_BASE_URL}/static/badge-gds.png",
        "criteria": {
            "narrative": "Completó misiones GDS y demostró compromiso con huella digital.",
        },
        "issuer": {
            "id": f"{BADGE_BASE_URL}/issuer",
            "type": "Profile",
            "name": "EkoIA",
            "url": BADGE_BASE_URL,
            "description": "Green Digital Skills — LATAM.",
        },
    }
    return {
        "@context": "https://w3id.org/openbadges/v2",
        "type": "Assertion",
        "id": assertion_id,
        "badge": badge_class,
        "issuedOn": datetime.utcnow().replace(microsecond=0).isoformat() + "Z",
        "recipient": {
            "type": "email",
            "hashed": True,
            "salt": BADGE_SALT,
            "identity": f"sha256${hashed}",
        },
        "evidence": [
            {
                "narrative": f"Usuario {user.display_name} — áreas: {', '.join(sorted(skills)) if skills else 'en progreso'}.",
            }
        ],
    }


def issue_certificate_if_eligible(session: Session, user: User) -> None:
    """Crea BadgeRecord si el usuario es elegible y aún no tiene certificado."""
    if not certificate_eligible(session, user):
        return
    existing = session.exec(
        select(BadgeRecord).where(BadgeRecord.user_id == user.id)
    ).first()
    if existing:
        return
    assertion = build_open_badge_assertion(user, session)
    session.add(
        BadgeRecord(
            user_id=user.id,
            assertion_json=json.dumps(assertion, ensure_ascii=False),
        )
    )
