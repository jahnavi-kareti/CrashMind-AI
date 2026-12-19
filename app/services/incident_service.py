from app.database.repository import create_incident, get_incident, list_incidents
from app.services.analysis_service import analyze_incident

def submit_incident(description, category, source):
    return create_incident(analyze_incident(description, category, source))

def fetch_incidents():
    return list_incidents()

def fetch_incident(incident_id):
    return get_incident(incident_id)
