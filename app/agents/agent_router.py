from app.agents.cybersecurity_agent import recommend_security_actions
from app.agents.devops_agent import recommend_devops_actions

def route_incident(category):
    if category == "cybersecurity":
        return "Cybersecurity Agent", recommend_security_actions()
    if category == "devops":
        return "IT/DevOps Agent", recommend_devops_actions()
    return "Triage Agent", [
        "Collect additional incident details.",
        "Identify affected systems and users.",
        "Route the incident to the appropriate response team."
    ]
