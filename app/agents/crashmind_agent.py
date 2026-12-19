import json
import uuid

from datetime import datetime, timezone

from groq import Groq

from app.core.config import settings
from app.memory.hindsight_client import HindsightMemory
from app.database.repository import create_mobile_crash


class CrashMindAgent:

    def __init__(self):

        self.groq = Groq(
            api_key=settings.groq_api_key
        )

        self.memory = HindsightMemory()

        self.model = "openai/gpt-oss-120b"

    def analyze_crash(self, crash_data):

        # STEP 1: Prepare crash information

        crash_text = f"""
        Platform: {crash_data.platform}
        App Version: {crash_data.app_version}
        OS Version: {crash_data.os_version}
        Device: {crash_data.device_model}

        Stack Trace:
        {crash_data.stack_trace}

        Logs:
        {crash_data.logs}
        """

        # STEP 2: Retrieve historical incidents

        print("DEBUG: Retrieving historical incidents...", flush=True)

        historical_memories = self.memory.recall(
            query=crash_text
        )

        print(
            "DEBUG: Historical memories:",
            len(historical_memories),
            flush=True
        )

        # STEP 3: Retrieve previous fixes

        print("DEBUG: Retrieving previous fixes...", flush=True)

        successful_fixes = self.memory.recall_successful_fixes(
            query=crash_text
        )

        print(
            "DEBUG: Previous fixes:",
            len(successful_fixes),
            flush=True
        )

        # STEP 4: Prepare AI prompt

        prompt = f"""
        You are CrashMind, an expert mobile application
        incident response AI agent.

        Analyze the current mobile crash.

        CURRENT CRASH:
        {crash_text}

        HISTORICAL INCIDENTS:
        {json.dumps(historical_memories, indent=2)}

        PREVIOUSLY REPORTED RESOLVED FIXES:
        {json.dumps(successful_fixes, indent=2)}

        Your responsibilities:

        1. Identify the probable root cause.
        2. Explain the crash in simple language.
        3. Estimate severity.
        4. Give actionable debugging recommendations.
        5. Compare with historical incidents.
        6. Recommend previous fixes only when relevant.
        7. Never claim fixes are independently verified.
        8. Never invent historical incidents or fixes.

        Return ONLY valid JSON:

        {{
            "summary": "Short explanation",
            "probable_root_cause": "Likely cause",
            "severity": "low/medium/high/critical",
            "confidence": "low/medium/high",
            "recommended_actions": [
                "Action 1",
                "Action 2"
            ],
            "historical_fix": {{
                "historical_fix_found": false,
                "matching_incident": null,
                "previous_fix": null,
                "previous_outcome": null,
                "independently_verified": false,
                "recommendation": "Recommendation",
                "reason": "Reason"
            }}
        }}

        If no relevant historical fix exists, keep
        historical_fix_found false.

        Return valid JSON only.
        """

        # STEP 5: Groq analysis

        print("DEBUG: Starting Groq AI analysis...", flush=True)

        response = self.groq.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2
        )

        print("DEBUG: Groq analysis completed.", flush=True)

        ai_result = json.loads(
            response.choices[0].message.content
        )

        # STEP 6: Generate incident ID

        incident_id = "CRASH-" + str(uuid.uuid4())

        # STEP 7: Prepare result

        result = {
            "incident_id": incident_id,
            "platform": crash_data.platform,
            "severity": ai_result["severity"],
            "summary": ai_result["summary"],
            "probable_root_cause": ai_result["probable_root_cause"],
            "confidence": ai_result["confidence"],
            "recommended_actions": ai_result["recommended_actions"],
            "historical_matches": historical_memories,
            "historical_fix": ai_result["historical_fix"],
            "status": "analyzed"
        }

        # STEP 8: Save to SQLite

        print("DEBUG: Saving investigation to SQLite...", flush=True)

        create_mobile_crash({
            "incident_id": incident_id,
            "platform": crash_data.platform,
            "app_version": crash_data.app_version,
            "os_version": crash_data.os_version,
            "device_model": crash_data.device_model,
            "stack_trace": crash_data.stack_trace,
            "logs": crash_data.logs,
            "severity": result["severity"],
            "summary": result["summary"],
            "probable_root_cause": result["probable_root_cause"],
            "confidence": result["confidence"],
            "recommended_actions": result["recommended_actions"],
            "historical_matches": result["historical_matches"],
            "historical_fix": result["historical_fix"],
            "status": result["status"],
            "created_at": datetime.now(timezone.utc).isoformat()
        })

        print("DEBUG: SQLite storage completed.", flush=True)

        # STEP 9: Store investigation in Hindsight

        print("DEBUG: Saving investigation to Hindsight...", flush=True)

        memory_content = f"""
        Incident ID: {incident_id}

        Platform: {crash_data.platform}
        App Version: {crash_data.app_version}

        Crash:
        {crash_data.stack_trace[:1000]}

        Root Cause:
        {ai_result["probable_root_cause"]}

        Summary:
        {ai_result["summary"]}

        Recommended Actions:
        {json.dumps(ai_result["recommended_actions"][:3])}

        Status: AI analysis generated.
        Fix verification: Not independently verified.
        """

        self.memory.retain(
            incident_id=incident_id,
            content=memory_content
        )

        print("DEBUG: Hindsight storage attempted.", flush=True)

        # STEP 10: Return result

        return result