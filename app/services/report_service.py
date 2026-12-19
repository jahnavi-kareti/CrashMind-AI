from app.services.incident_service import fetch_incident

def build_report(incident_id):
    incident = fetch_incident(incident_id)
    if incident is None:
        return None
    return {
        "report_type": "incident-analysis",
        "generated_by": "Crash Mind rule-based prototype",
        "incident": incident,
        "disclaimer": "Heuristic guidance only. Verify findings with qualified responders."
    }
