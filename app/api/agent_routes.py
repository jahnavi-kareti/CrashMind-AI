from fastapi import APIRouter
router = APIRouter(tags=["Agents"])

@router.get("/agents")
def get_agents():
    return {
        "mode": "rule-based prototype",
        "agents": [
            {"name": "Cybersecurity Agent", "type": "cybersecurity", "status": "ready"},
            {"name": "IT/DevOps Agent", "type": "devops", "status": "ready"}
        ]
    }
