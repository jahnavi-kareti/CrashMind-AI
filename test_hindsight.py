import os
import traceback

from dotenv import load_dotenv
from hindsight_client import Hindsight

# Load environment variables
load_dotenv()

# Hindsight API configuration
base_url = os.getenv(
    "HINDSIGHT_BASE_URL",
    "http://localhost:8888"
)

# Connect to Hindsight
client = Hindsight(
    base_url=base_url,
    timeout=30.0
)

BANK_ID = "crashmind-incidents"


try:
    print("\nConnecting to Hindsight...")

    # STEP 1: Create memory bank
    try:
        bank = client.create_bank(
            bank_id=BANK_ID,
            name="CrashMind Incident Memory",
            mission=(
                "Remember mobile application crashes, "
                "their root causes, and successful fixes."
            )
        )

        print("Memory bank created successfully!")

    except Exception as error:
        print("Bank creation message:", repr(error))
        print("Continuing with the existing bank...")

    # STEP 2: Store sample incident
    print("\nStoring sample incident...")

    response = client.retain(
        bank_id=BANK_ID,
        content=(
            "Android application crashed when the user "
            "opened the profile screen. Root cause was "
            "a NullPointerException because the user "
            "profile object was null. Fix: added null "
            "checking before accessing profile data."
        ),
        context="Mobile application crash investigation",
        metadata={
            "incident_id": "CRASH-001",
            "platform": "Android",
            "severity": "High"
        }
    )

    print("Incident stored successfully!")
    print(response)

    # STEP 3: Retrieve stored incident
    print("\nSearching Hindsight memory...")

    result = client.recall(
        bank_id=BANK_ID,
        query="Android profile screen NullPointerException",
        budget="mid"
    )

    print("\nRetrieved memories:")

    for memory in result.results:
        print("----------------------------")
        print("Content:", memory.text)
        print("Type:", memory.type)

    print("\nHindsight integration test completed!")

except Exception as error:

    print("\nTEST FAILED!")
    print("Error:", repr(error))

    print("\nDetailed traceback:")
    traceback.print_exc()

    print("\nError details:")
    print("Type:", type(error))
    print("Attributes:", vars(error))

finally:

    client.close()
    print("\nHindsight connection closed.")