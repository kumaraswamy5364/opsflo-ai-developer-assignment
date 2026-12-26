
import json
from agent import run_agent


def main():
    print("\n=== OpsFlo Structured Tool Calling Agent ===")

    print("\nChoose a test request:")
    print("1. Calculate machine downtime cost")
    print("2. Estimate repair cost")
    print("3. Generate maintenance report summary")

    choice = input("\nEnter choice (1-3): ").strip()

    requests = {
        "1": (
            "Calculate downtime cost for 5 hours "
            "at 1000 INR per hour."
        ),
        "2": (
            "Estimate repair cost with parts costing "
            "2500 INR and labor costing 1500 INR."
        ),
        "3": (
            "Summarize this maintenance report: "
            "The main motor failed due to bearing damage. "
            "Production stopped for five hours. "
            "The maintenance team replaced the bearing "
            "and restored normal operation."
        ),
    }

    if choice not in requests:
        print("Invalid choice. Please select 1, 2, or 3.")
        return

    try:
        result = run_agent(requests[choice])

        print("\nTool execution result:")
        print(json.dumps(result, indent=4))

        print("\nTool decision log saved to tool_calls.log")

    except Exception as error:
        print(f"\nUnable to process request: {error}")


if __name__ == "__main__":
    main()
