from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field

IncidentCategory = Literal["auto", "cybersecurity", "devops"]

class IncidentCreate(BaseModel):
    description: str = Field(min_length=5, max_length=5000)
    category: IncidentCategory = "auto"
    source: str = Field(default="manual", max_length=100)

class IncidentResponse(BaseModel):
    id: str
    title: str
    description: str
    category: str
    severity: str
    agent: str
    status: str
    source: str
    summary: str
    recommended_actions: list[str]
    created_at: datetime
