import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
from models import MaintenanceResult
from prompt import build_prompt

load_dotenv()

def classify_complaint(complaint: str) -> MaintenanceResult:
    """Use Gemini to classify a maintenance complaint and validate the result."""
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY is missing. Add it to your .env file. "
            "See README.md for setup instructions."
        )

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
        contents=build_prompt(complaint),
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=MaintenanceResult,
            temperature=0.1,
        ),
    )

    if not response.text:
        raise ValueError("The AI returned an empty response.")

    # Re-validate model output locally before it reaches the database.
    return MaintenanceResult.model_validate_json(response.text)
