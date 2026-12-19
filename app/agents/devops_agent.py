DEVOPS_KEYWORDS = [
    "server", "cpu", "memory", "disk", "latency", "timeout", "crash",
    "database", "deployment", "outage", "unavailable", "connection error", "high traffic"
]

def recommend_devops_actions():
    return [
        "Inspect application and infrastructure logs.",
        "Check CPU, memory, disk, network, and service health.",
        "Review recent deployments and configuration changes.",
        "Escalate production-impacting outages to the on-call team."
    ]
