from app.services.incident_service import fetch_incident
from app.database.repository import get_mobile_crash


def build_report(incident_id):

    # First, check the existing general incidents table
    incident = fetch_incident(incident_id)

    if incident is not None:
        return {
            "report_type": "incident-analysis",
            "generated_by": "Crash Mind",
            "incident": incident,
            "disclaimer": (
                "Heuristic guidance only. "
                "Verify findings with qualified responders."
            )
        }

    # If not found, check the mobile crashes table
    mobile_crash = get_mobile_crash(incident_id)

    if mobile_crash is not None:
        return {
            "report_type": "mobile-crash-analysis",
            "generated_by": "CrashMind AI",
            "incident": mobile_crash,
            "disclaimer": (
                "AI-generated analysis. "
                "Verify recommended fixes before applying them."
            )
        }

    # Not found in either table
    return None