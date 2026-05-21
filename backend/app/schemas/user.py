from typing import Optional

from pydantic import BaseModel, Field

from .common import ProfileType


class OnboardingIn(BaseModel):
    display_name: str = Field(min_length=1, max_length=80)
    profile_type: ProfileType = "person"
    city: Optional[str] = Field(default=None, max_length=80)
    main_device: Optional[str] = None
    sustainability_interest: Optional[int] = Field(default=None, ge=1, le=5)
    daily_screen_hours: Optional[str] = None


class UserStateOut(BaseModel):
    user_id: str
    display_name: str
    profile_type: ProfileType
    ekopoints: int
    streak_current: int
    streak_best: int
    missions_completed: int
    unique_skills_touched: int
    certificate_eligible: bool
    has_certificate: bool
