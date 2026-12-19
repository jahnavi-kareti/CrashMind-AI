import json
import uuid

from datetime import datetime, timezone

from groq import Groq

from app.core.config import settings
from app.memory.hindsight_client import HindsightMemory
from app.database.repository import create_mobile_crash


class CrashMindAgent:

    def __init__(self):

        # Initialize Groq
        self.groq = Groq(
            api_key=settings.groq_api_key
        )

        # Initialize Hindsight memory
        self.memory = HindsightMemory()

        # AI model
        self.model = "openai/gpt-oss-120b"

    def analyze_crash(self, crash_data):

        # Step 1: Prepare crash information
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

        # Step 2: Retrieve historical incidents
        print("DEBUG 1: Starting Hindsight memory recall...", flush=True)

        historical_memories = self.memory.recall(
            query=crash_text
        )

        print("DEBUG 2: Historical memory recall completed.", flush=True)

        # Step 3: Retrieve previously reported fixes
        print("DEBUG 3: Starting successful fix retrieval...", flush=True)

        successful_fixes = self.memory.recall_successful_fixes(
            query=crash_text
        )

        print("DEBUG 4: Successful fix retrieval completed.", flush=True)

        # Step 4: Prepare AI prompt
        prompt = f"""
        You are CrashMind, an expert mobile application
        incident response AI agent.

        Analyze the current mobile crash using the
        historical information provided.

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
        5. Identify relevant historical incidents.
        6. Compare the current crash with historical fixes.
        7. Recommend a previous fix only when relevant.
        8. Explain why the previous fix may help.
        9. Never claim developer-reported fixes are independently verified.
        10. Do not invent historical incident IDs or fixes.

        Return ONLY valid JSON with these fields:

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

        Only report a historical fix when supported by
        the historical information provided.

        If no relevant historical fix exists, use:

        {{
            "historical_fix_found": false,
            "matching_incident": null,
            "previous_fix": null,
            "previous_outcome": null,
            "independently_verified": false,
            "recommendation": "No relevant historical fix found.",
            "reason": "Insufficient matching historical evidence."
        }}

        Return valid JSON only.
        """

        # Step 5: Ask Groq to analyze
        print("DEBUG 5: Starting Groq AI analysis...", flush=True)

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

        print("DEBUG 6: Groq AI analysis completed.", flush=True)

        # Step 6: Extract AI response
        ai_result = json.loads(
            response.choices[0].message.content
        )

        # Step 7: Generate unique incident ID
        incident_id = "CRASH-" + str(uuid.uuid4())

        # Step 8: Prepare response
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

        # Step 9: Save complete investigation in SQLite
        print("DEBUG 7: Saving investigation to SQLite...", flush=True)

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

        print("DEBUG 8: SQLite storage completed.", flush=True)

        # Step 10: Store investigation in Hindsight
        print("DEBUG 9: Saving investigation to Hindsight...", flush=True)

        try:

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

            print("DEBUG 10: Hindsight storage completed.", flush=True)

        except Exception as memory_error:

            print(
                "WARNING: Hindsight storage failed:",
                repr(memory_error),
                flush=True
            )

            print(
                "Investigation is already saved in SQLite.",
                flush=True
            )

        # Step 11: Return result
        return result