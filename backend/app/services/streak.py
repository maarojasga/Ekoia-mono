from datetime import date, timedelta

from ..models import User


def update_streak(user: User) -> None:
    today = date.today().isoformat()
    if user.last_active_date == today:
        return
    if user.last_active_date is None:
        user.streak_current = 1
    else:
        last = date.fromisoformat(user.last_active_date)
        yday = date.today() - timedelta(days=1)
        if last == yday:
            user.streak_current = (user.streak_current or 0) + 1
        elif last == date.today():
            pass
        else:
            user.streak_current = 1
    user.last_active_date = today
    if user.streak_current > user.streak_best:
        user.streak_best = user.streak_current
