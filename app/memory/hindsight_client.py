import os

from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv()


class HindsightMemory:

    def __init__(self):

        base_url = os.getenv(
            "HINDSIGHT_BASE_URL",
            "http://localhost:8888"
        )

        api_key = os.getenv("HINDSIGHT_API_KEY")

        client_options = {
            "base_url": base_url,
            "timeout": 5.0
        }

        if api_key:
            client_options["api_key"] = api_key

        self.client = Hindsight(**client_options)

        self.bank_id = "crashmind-incidents"

        try:
            self.client.create_bank(
                bank_id=self.bank_id,
                name="CrashMind Incident Memory",
                mission=(
                    "You are CrashMind, a mobile application "
                    "incident response agent. Remember crash "
                    "reports, root causes, debugging decisions, "
                    "and successful fixes."
                )
            )

            print("CrashMind Hindsight memory initialized!")

        except Exception as error:
            print(
                "WARNING: Hindsight initialization failed:",
                repr(error),
                flush=True
            )

    def retain(self, incident_id: str, content: str):

        try:
            return self.client.retain(
                bank_id=self.bank_id,
                content=content,
                context=f"Mobile incident: {incident_id}",
                metadata={
                    "incident_id": incident_id,
                    "project": "CrashMind AI"
                }
            )

        except Exception as error:
            print("Hindsight retain failed:", repr(error), flush=True)
            return None

    def recall(self, query: str):

        try:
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

        except Exception as error:
            print("Hindsight recall failed:", repr(error), flush=True)
            return []

    def recall_successful_fixes(self, query: str):

        try:
            result = self.client.recall(
                bank_id=self.bank_id,
                query=f"""
                Find previous mobile crash incidents where:
                - A developer reported the issue as resolved.
                - A specific fix was described.

                Current crash:
                {query}
                """,
                budget="mid"
            )

            successful_fixes = []

            for memory in result.results:

                content = memory.text
                text = content.lower()

                if "not_resolved" in text or "not resolved" in text:
                    continue

                if "resolved" in text:
                    successful_fixes.append({
                        "content": content,
                        "type": memory.type
                    })

            return successful_fixes

        except Exception as error:
            print(
                "Hindsight successful-fix retrieval failed:",
                repr(error),
                flush=True
            )
            return []

    def reflect(self, query: str):

        try:
            result = self.client.reflect(
                bank_id=self.bank_id,
                query=query,
                budget="mid"
            )

            return result.text

        except Exception as error:
            print("Hindsight reflection failed:", repr(error), flush=True)
            return ""

    def close(self):

        try:
            self.client.close()
        except Exception:
            pass