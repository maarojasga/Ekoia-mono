from datetime import date

from sqlmodel import Session, select

from ..models import User, UserMission

MESES = (
    "enero",
    "febrero",
    "marzo",
    "abril",
    "mayo",
    "junio",
    "julio",
    "agosto",
    "septiembre",
    "octubre",
    "noviembre",
    "diciembre",
)


def wrapped_summary(session: Session, user: User) -> dict:
    d = date.today()
    month_start = d.replace(day=1).isoformat()
    completions = session.exec(
        select(UserMission).where(UserMission.user_id == user.id)
    ).all()
    this_month = [c for c in completions if c.completed_at.date().isoformat() >= month_start]
    points_month = sum(c.ekopoints_earned for c in this_month)
    kg_avoided_story = round(points_month * 0.02 + len(this_month) * 0.15, 2)
    return {
        "month_label": f"{MESES[d.month - 1]} {d.year}",
        "user_name": user.display_name,
        "missions_done": len(this_month),
        "ekopoints_month": points_month,
        "streak_best": user.streak_best,
        "co2_kg_avoided_story": kg_avoided_story,
        "share_line": (
            f"Este mes bajé mi peso digital con EkoIA: {len(this_month)} misiones, "
            f"~{kg_avoided_story} kg CO₂e evitados (estimación educativa)."
        ),
        "hashtags": ["#GreenDigitalSkills", "#EkoIA", "#LATAM"],
    }
