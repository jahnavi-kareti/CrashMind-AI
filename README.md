# Crash Mind Backend Starter

Runnable FastAPI foundation with SQLite persistence and rule-based incident triage.
Groq, LangGraph, and Hindsight are placeholders for later integration; they are not active in this starter.

## Run on Ubuntu
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
Open http://localhost:8000/docs

## Endpoints
- GET /health
- GET /api/agents
- POST /api/incidents/analyze
- GET /api/incidents
- GET /api/incidents/{incident_id}
- GET /api/reports/{incident_id}

Example JSON:
```json
{"description":"Multiple failed login attempts from an unknown IP","category":"auto","source":"manual"}
```
Categories: auto, cybersecurity, devops.
The analysis is heuristic demo guidance, not verified security detection. Do not use for production containment.
