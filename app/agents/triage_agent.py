from app.agents.cybersecurity_agent import SECURITY_KEYWORDS
from app.agents.devops_agent import DEVOPS_KEYWORDS

def classify_category(description, requested):
    if requested != "auto":
        return requested
    text = description.lower()
    security = any(word in text for word in SECURITY_KEYWORDS)
    devops = any(word in text for word in DEVOPS_KEYWORDS)
    if security:
        return "cybersecurity"
    if devops:
        return "devops"
    return "unclassified"
