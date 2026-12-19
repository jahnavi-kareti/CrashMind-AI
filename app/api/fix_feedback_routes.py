from fastapi import APIRouter, HTTPException

from app.schemas.fix_feedback_schema import (
    FixFeedbackRequest,
    FixFeedbackResponse
)

from app.memory.hindsight_client import HindsightMemory


router = APIRouter(
    prefix="/fix-feedback",
    tags=["Fix Feedback"]
)


@router.post(
    "/submit",
    response_model=FixFeedbackResponse
)
def submit_fix_feedback(request: FixFeedbackRequest):

    memory = None

    try:
        memory = HindsightMemory()

        feedback_content = f"""
        Mobile crash incident ID: {request.incident_id}

        Developer-reported fix:
        {request.fix_description}

        Reported outcome:
        {request.outcome}

        Verification notes:
        {request.verification_notes or "No verification notes provided."}

        Important:
        This outcome was reported by the developer.
        It has not been independently verified by CrashMind.
        """

        memory.retain(
            incident_id=request.incident_id,
            content=feedback_content
        )

        return {
            "incident_id": request.incident_id,
            "outcome": request.outcome,
            "memory_saved": True,
            "message": (
                "Fix feedback saved to CrashMind memory. "
                "Outcome is developer-reported, not independently verified."
            )
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Could not save fix feedback: {str(error)}"
        )

    finally:
        if memory:
            memory.close()