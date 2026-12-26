import json
from classifier import classify_complaint
from database import initialize_database, save_complaint

def main():
    initialize_database()
    print("\n=== OpsFlo Intelligent Maintenance Agent ===")
    complaint = input("Enter maintenance complaint: ").strip()

    if not complaint:
        print("Please enter a non-empty complaint.")
        return

    try:
        result = classify_complaint(complaint)
        record_id = save_complaint(result)

        output = result.model_dump()
        output["id"] = record_id
        print("\nClassification result:")
        print(json.dumps(output, indent=4))
        print(f"\nSaved successfully to SQLite (record ID: {record_id}).")
    except Exception as exc:
        print(f"\nUnable to process complaint: {exc}")

if __name__ == "__main__":
    main()
