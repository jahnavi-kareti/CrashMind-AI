from app.api.fix_feedback_routes import router as fix_feedback_router
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.agent_routes import router as agent_router
from app.api.health_routes import router as health_router
from app.api.incident_routes import router as incident_router
from app.api.report_routes import router as report_router
from app.api.mobile_crash_routes import router as mobile_crash_router

from app.core.config import settings
from app.database.connection import init_db


app = FastAPI(
    title=settings.app_name,
    description="Crash Mind incident response API",
    version="0.1.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup():
    init_db()


# Register API routes
app.include_router(health_router)
app.include_router(agent_router, prefix="/api")
app.include_router(incident_router, prefix="/api")
app.include_router(report_router, prefix="/api")
app.include_router(mobile_crash_router, prefix="/api")
app.include_router(fix_feedback_router, prefix="/api")