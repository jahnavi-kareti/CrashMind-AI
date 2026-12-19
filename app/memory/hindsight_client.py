import os

from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv()


class HindsightMemory:

    def __init__(self):

        # Hindsight API configuration
        base_url = os.getenv(
            "HINDSIGHT_BASE_URL",
            "http://localhost:8888"
        )

        api_key = os.getenv("HINDSIGHT_API_KEY")

        client_options = {
            "base_url": base_url,
            "timeout": 30.0
        }

        if api_key:
            client_options["api_key"] = api_key

        # Initialize Hindsight client
        self.client = Hindsight(**client_options)

        # CrashMind memory bank
        self.bank_id = "crashmind-incidents"

        # Create or initialize memory bank
        self.client.create_bank(
            bank_id=self.bank_id,
            name="CrashMind Incident Memory",
            mission=(
                "You are CrashMind, a mobile application "
                "incident response agent. Remember crash "
                "reports, root causes, debugging decisions, "
                "and successful fixes. Use historical "
                "incidents to help investigate new crashes."
            )
        )

        print("CrashMind memory initialized!")

    # Store an incident
    def retain(self, incident_id: str, content: str):

        return self.client.retain(
            bank_id=self.bank_id,
            content=content,
            context=f"Mobile incident: {incident_id}",
            metadata={
                "incident_id": incident_id,
                "project": "CrashMind AI"
            }
        )

    # Retrieve similar incidents
    def recall(self, query: str):

        result = self.client.recall(
            bank_id=self.bank_id,
            query=query,
            budget="mid"
        )

        return [
            {
                "content": memory.text,
                "type": memory.type
            }
            for memory in result.results
        ]

    # Retrieve previously reported successful fixes
    def recall_successful_fixes(self, query: str):

        result = self.client.recall(
            bank_id=self.bank_id,
            query=f"""
            Find previous mobile crash incidents where:
            - A developer reported the issue as resolved.
            - A specific fix was described.
            - Verification notes or testing evidence may be available.

            Current crash:
            {query}
            """,
            budget="mid"
        )

        successful_fixes = []

        for memory in result.results:

            content = memory.text
            text = content.lower()

            # Exclude explicitly unresolved incidents
            if "not_resolved" in text or "not resolved" in text:
                continue

            # Include only memories mentioning resolution
            if "resolved" in text:

                successful_fixes.append({
                    "content": content,
                    "type": memory.type
                })

        return successful_fixes

    # Generate insights from historical incidents
    def reflect(self, query: str):

        result = self.client.reflect(
            bank_id=self.bank_id,
            query=query,
            budget="mid"
        )

        return result.text

    # Close connection
    def close(self):

        self.client.close()