from pydantic import BaseModel, Field
from typing import Optional


class MobileCrashRequest(BaseModel):

    platform: str = Field(
        description="Android or iOS"
    )

    app_version: str

    os_version: str

    device_model: Optional[str] = None

    stack_trace: str = Field(
        min_length=10,
        description="Mobile application crash stack trace"
    )

    logs: Optional[str] = None

    source: str = "mobile-sdk"


class HistoricalFixRecommendation(BaseModel):

    historical_fix_found: bool

    matching_incident: Optional[str] = None

    previous_fix: Optional[str] = None

    previous_outcome: Optional[str] = None

    independently_verified: bool = False

    recommendation: str

    reason: str


class MobileCrashResponse(BaseModel):

    incident_id: str

    platform: str

    severity: str

    summary: str

    probable_root_cause: str

    confidence: str

    recommended_actions: list[str]

    historical_matches: list[dict]

    historical_fix: HistoricalFixRecommendation

    status: str