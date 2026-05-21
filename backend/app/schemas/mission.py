from pydantic import BaseModel, Field

from .common import ProfileType


class MissionOut(BaseModel):
    id: str
    title: str
    description: str
    skill_code: str
    skill_name: str
    duration_min: int
    difficulty: int
    profiles: list[ProfileType]
    base_points: int
    completed: bool = False


class CompleteMissionIn(BaseModel):
    difficulty: int = Field(ge=1, le=3, default=1)
