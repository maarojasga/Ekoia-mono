from datetime import datetime
from typing import Optional

from sqlmodel import Field, SQLModel


class User(SQLModel, table=True):
    id: str = Field(primary_key=True)
    display_name: str = Field(default="Explorador")
    profile_type: str = Field(default="person")  # person | company
    city: Optional[str] = None
    onboarding_json: str = Field(default="{}")
    ekopoints: int = Field(default=0)
    streak_current: int = Field(default=0)
    streak_best: int = Field(default=0)
    last_active_date: Optional[str] = None  # YYYY-MM-DD
    created_at: datetime = Field(default_factory=datetime.utcnow)


class UserMission(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(foreign_key="user.id", index=True)
    mission_id: str = Field(index=True)
    difficulty: int = Field(default=1)
    ekopoints_earned: int = Field(default=0)
    completed_at: datetime = Field(default_factory=datetime.utcnow)


class ScannerRun(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(foreign_key="user.id", index=True)
    inputs_json: str = Field(default="{}")
    outputs_json: str = Field(default="{}")
    created_at: datetime = Field(default_factory=datetime.utcnow)


class BadgeRecord(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(foreign_key="user.id", index=True, unique=True)
    assertion_json: str = Field(default="{}")
    issued_at: datetime = Field(default_factory=datetime.utcnow)
