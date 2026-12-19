# 🧠 CrashMind AI
### AI-Powered Mobile Application Incident Response Agent

CrashMind AI is an intelligent mobile application incident response agent that analyzes application crashes, identifies probable root causes, recommends debugging actions, and uses long-term memory to learn from historical incidents.

Built for the **Hindsight Hackathon – AI Agents That Learn Using Hindsight**.

## 🚨 Problem Statement

Mobile application developers frequently encounter recurring crashes and spend considerable time investigating issues that may have already occurred in previous releases.

Traditional debugging workflows often lack persistent incident knowledge, making it difficult to reuse previous troubleshooting experience.

## 💡 Our Solution

CrashMind AI uses AI-powered analysis and Hindsight's long-term memory to make incident investigation more intelligent.

When a new crash is reported, CrashMind:

1. Receives mobile crash information.
2. Retrieves relevant historical incidents from Hindsight memory.
3. Uses Groq-powered AI analysis to identify the probable root cause.
4. Generates debugging recommendations and potential fixes.
5. Stores incident information for future retrieval.
6. Allows developers to report whether a suggested fix resolved the issue.

## ✨ Key Features

- **Crash Analysis:** Analyzes mobile application crash reports.
- **Root Cause Detection:** Identifies probable reasons behind crashes.
- **AI Recommendations:** Suggests possible debugging actions.
- **Long-Term Memory:** Uses Hindsight to retain and recall historical incident information.
- **Historical Fix Retrieval:** Finds potentially relevant fixes from previous incidents.
- **Incident Persistence:** Stores crash reports and analysis results using SQLite.
- **Fix Feedback:** Supports recording developer feedback about resolution outcomes.

> Historical fixes are recommendations based on previous incident information. They should be tested before being considered verified solutions.

## 🧠 Hindsight Integration

Hindsight provides the long-term memory layer for CrashMind.

CrashMind uses Hindsight to:

- Retain crash incident information.
- Recall semantically relevant historical incidents.
- Retrieve previously reported debugging solutions.
- Use past incident knowledge when analyzing new crashes.

This allows CrashMind to build on previous debugging experiences rather than treating every incident as completely new.

## 🏗️ Architecture

```text
       Mobile Crash Report
                |
                v
       FastAPI Backend
                |
                v
        CrashMind Agent
                |
        +-------+-------+
        |               |
        v               v
   Groq AI Analysis   Hindsight Memory
        |               |
        |          Historical Incidents
        |               |
        +-------+-------+
                |
                v
       Root Cause Analysis
                |
                v
      Recommended Debugging Fixes
                |
                v
          SQLite Database
                |
                v
         Developer Feedback
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| FastAPI | Backend API |
| Groq | AI-powered crash analysis |
| Hindsight | Long-term semantic memory |
| SQLite | Incident persistence |
| Pydantic | Data validation |

## 📂 Project Structure

```text
CrashMind_Backend/
│
├── app/
│   ├── agents/
│   │   └── crashmind_agent.py
│   │
│   ├── api/
│   │   ├── mobile_crash_routes.py
│   │   └── fix_feedback_routes.py
│   │
│   ├── core/
│   ├── database/
│   ├── memory/
│   │   └── hindsight_client.py
│   ├── schemas/
│   └── main.py
│
├── tests/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later
- Git
- Groq API key
- Running Hindsight API service

### 1. Clone the repository

```bash
git clone https://github.com/jahnavi-kareti/CrashMind-AI.git
cd CrashMind-AI
```

### 2. Create a virtual environment

Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env`.

Configure your own Groq API key and Hindsight API URL in `.env`.

Example:

```env
APP_NAME=Crash Mind API
DATABASE_URL=sqlite:///./crashmind.db
GROQ_API_KEY=your_groq_api_key_here
HINDSIGHT_BASE_URL=http://localhost:8888
```

Never commit your actual `.env` file or API keys.

### 5. Start the Hindsight service

Make sure your Hindsight API service is running and accessible at the configured URL.

### 6. Start CrashMind

```bash
uvicorn app.main:app --reload
```

### 7. Open API documentation

Visit:

http://127.0.0.1:8000/docs

Use the Swagger interface to test the available API endpoints.

## 🔍 Example Use Case

A developer reports an Android application crash caused by a possible `NullPointerException` in a profile screen.

CrashMind:

1. Receives the crash report.
2. Searches Hindsight for similar historical incidents.
3. Analyzes the crash using Groq.
4. Recommends checking object initialization and null handling.
5. Stores the incident and its analysis.
6. Uses future developer feedback to enrich incident knowledge.

## 🚀 Project Status

**Current version: Backend MVP**

Implemented:
- FastAPI backend
- SQLite incident persistence
- Groq-powered crash analysis
- Hindsight memory integration
- Historical incident retrieval
- Fix feedback API

A dedicated frontend is not yet included.

## 👩‍💻 Developer

**Jahnavi Kareti**

GitHub: https://github.com/jahnavi-kareti

Project Repository:
https://github.com/jahnavi-kareti/CrashMind-AI