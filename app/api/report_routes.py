from fastapi import APIRouter, HTTPException
from app.services.report_service import build_report
router = APIRouter(prefix="/reports", tags=["Reports"])

@router.get("/{incident_id}")
def get_report(incident_id: str):
    report = build_report(incident_id)
    if report is None:
        raise HTTPException(status_code=404, detail="Incident not found")
    return report
