from typing import TypedDict

class IncidentState(TypedDict, total=False):
    description: str
    category: str
    severity: str
    agent: str
    recommendations: list[str]
