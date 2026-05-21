from typing import Literal

from pydantic import BaseModel, Field


class ScannerInputs(BaseModel):
    unread_emails: int = Field(ge=0, le=500_000, default=0)
    cloud_storage_gb: float = Field(ge=0, le=100_000, default=0.0)
    streaming_hours_week: float = Field(ge=0, le=168, default=0.0)
    streaming_quality: Literal["baja", "media", "alta", "4k"] = "media"
    ai_prompts_week: int = Field(ge=0, le=50_000, default=0)
    old_files_gb_estimate: float = Field(ge=0, le=50_000, default=0.0)
