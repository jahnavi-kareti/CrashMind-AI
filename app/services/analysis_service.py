from datetime import datetime, timezone
from uuid import uuid4
from app.agents.agent_router import route_incident
from app.agents.triage_agent import classify_category

def classify_severity(description):
    text = description.lower()
    if any(x in text for x in ["ransomware", "data exfiltration", "production down", "complete outage", "data breach"]):
        return "critical"
    if any(x in text for x in ["multiple", "repeated", "failed", "suspicious", "unauthorized", "brute force"]):
        return "high"
    if any(x in text for x in ["slow", "warning", "delay", "error", "latency", "timeout"]):
        return "medium"
    return "low"

def analyze_incident(description, requested_category, source):
    category = classify_category(description, requested_category)
    agent, actions = route_incident(category)
    severity = classify_severity(description)
    return {
        "id": str(uuid4()),
        "title": description.strip().splitlines()[0][:100],
        "description": description,
        "category": category,
        "severity": severity,
        "agent": agent,
        "status": "analyzed",
        "source": source,
        "summary": f"{agent} assigned {severity} severity using the rule-based prototype.",
        "recommended_actions": actions,
        "created_at": datetime.now(timezone.utc).isoformat()
    }
