from app.memory.hindsight_client import HindsightMemory


memory = HindsightMemory()

try:
    # Test 1: Store an incident
    print("\nTEST 1: Storing incident...")

    memory.retain(
        incident_id="CRASH-002",
        content=(
            "An Android application crashed when opening "
            "the payment screen. The root cause was a "
            "network timeout. The fix was to implement "
            "a retry mechanism and proper timeout handling."
        )
    )

    print("Incident stored successfully!")

    # Test 2: Retrieve historical incidents
    print("\nTEST 2: Retrieving incidents...")

    results = memory.recall(
        "Android application payment screen network timeout"
    )

    for item in results:
        print("\n--------------------------")
        print("Content:", item["content"])
        print("Type:", item["type"])

    print("\nMemory wrapper test completed!")

except Exception as error:
    print("\nTEST FAILED:", repr(error))

finally:
    memory.close()