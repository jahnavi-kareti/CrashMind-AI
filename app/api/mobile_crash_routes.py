import traceback

from fastapi import APIRouter, HTTPException

from app.agents.crashmind_agent import CrashMindAgent
from app.schemas.mobile_crash_schema import (
    MobileCrashRequest,
    MobileCrashResponse
)

router = APIRouter(
    prefix="/mobile-crashes",
    tags=["Mobile Crash Analysis"]
)


@router.post(
    "/analyze",
    response_model=MobileCrashResponse
)
def analyze_mobile_crash(request: MobileCrashRequest):

    agent = None

    try:
        print("ROUTE 1: Request received.", flush=True)

        print("ROUTE 2: Initializing CrashMindAgent...", flush=True)
        agent = CrashMindAgent()
        print("ROUTE 3: CrashMindAgent initialized.", flush=True)

        print("ROUTE 4: Starting crash analysis...", flush=True)
        result = agent.analyze_crash(request)
        print("ROUTE 5: Crash analysis completed.", flush=True)

        return result

    except Exception as error:
        print("\n========== CRASHMIND ERROR ==========",
              flush=True)
        traceback.print_exc()
        print("Exception type:", type(error).__name__, flush=True)
        print("Exception details:", repr(error), flush=True)
        print("=====================================\n", flush=True)

        raise HTTPException(
            status_code=500,
            detail=f"Crash analysis failed: {repr(error)}"
        )

    finally:
        if agent:
            try:
                agent.memory.close()
            except Exception as close_error:
                print(
                    "Hindsight close failed:",
                    repr(close_error),
                    flush=True
                )