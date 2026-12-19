from dataclasses import dataclass

@dataclass
class Incident:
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
    created_at: str
