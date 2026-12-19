from pydantic import BaseModel, Field
from typing import Literal, Optional


class FixFeedbackRequest(BaseModel):

    incident_id: str

    fix_description: str = Field(
        min_length=10,
        max_length=3000
    )

    outcome: Literal[
        "resolved",
        "not_resolved"
    ]

    verification_notes: Optional[str] = None


class FixFeedbackResponse(BaseModel):

    incident_id: str

    outcome: str
