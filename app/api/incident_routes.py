from fastapi import APIRouter, HTTPException
from app.schemas.incident_schema import IncidentCreate, IncidentResponse
from app.services.incident_service import submit_incident, fetch_incidents, fetch_incident

router = APIRouter(prefix="/incidents", tags=["Incidents"])

@router.post("/analyze", response_model=IncidentResponse, status_code=201)
def analyze(request: IncidentCreate):
    return submit_incident(request.description, request.category, request.source)

@router.get("", response_model=list[IncidentResponse])
def get_all():
    return fetch_incidents()

@router.get("/{incident_id}", response_model=IncidentResponse)
def get_one(incident_id: str):
    item = fetch_incident(incident_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Incident not found")
    return item
