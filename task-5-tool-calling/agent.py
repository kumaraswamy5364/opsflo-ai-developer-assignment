
import os
import json
import logging

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, ConfigDict, Field, field_validator, ValidationError

from tools import (
    calculate_downtime,
    estimate_repair_cost,
    generate_summary,
)

load_dotenv()

# Configure logging
logging.basicConfig(
    filename="tool_calls.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

# --------------------------------------------------
# 1. Argument validation schemas
# --------------------------------------------------

class DowntimeArguments(BaseModel):
    model_config = ConfigDict(extra="forbid")

    hours: float = Field(ge=0, allow_inf_nan=False)
    cost_per_hour: float = Field(ge=0, allow_inf_nan=False)


class RepairCostArguments(BaseModel):
    model_config = ConfigDict(extra="forbid")

    parts_cost: float = Field(ge=0, allow_inf_nan=False)
    labor_cost: float = Field(ge=0, allow_inf_nan=False)


class SummaryArguments(BaseModel):
    model_config = ConfigDict(extra="forbid")

    report_text: str = Field(min_length=1, max_length=10000)

    @field_validator("report_text")
    @classmethod
    def report_must_not_be_blank(cls, value):
        if not value.strip():
            raise ValueError("Report text cannot be blank.")
        return value


# --------------------------------------------------
# 2. Register Python tools and validation schemas
# --------------------------------------------------

TOOL_CONFIG = {
    "calculate_downtime": {
        "function": calculate_downtime,
        "schema": DowntimeArguments,
    },
    "estimate_repair_cost": {
        "function": estimate_repair_cost,
        "schema": RepairCostArguments,
    },
    "generate_summary": {
        "function": generate_summary,
        "schema": SummaryArguments,
    },
}


# --------------------------------------------------
# 3. Gemini function declarations
# --------------------------------------------------

TOOL_DECLARATIONS = [
    types.FunctionDeclaration(
        name="calculate_downtime",
        description="Calculate financial loss from machine downtime.",
        parameters={
            "type": "OBJECT",
            "properties": {
                "hours": {"type": "NUMBER"},
                "cost_per_hour": {"type": "NUMBER"},
            },
            "required": ["hours", "cost_per_hour"],
        },
    ),
    types.FunctionDeclaration(
        name="estimate_repair_cost",
        description="Estimate the total repair cost.",
        parameters={
            "type": "OBJECT",
            "properties": {
                "parts_cost": {"type": "NUMBER"},
                "labor_cost": {"type": "NUMBER"},
            },
            "required": ["parts_cost", "labor_cost"],
        },
    ),
    types.FunctionDeclaration(
        name="generate_summary",
        description="Create a concise summary of a maintenance report.",
        parameters={
            "type": "OBJECT",
            "properties": {
                "report_text": {"type": "STRING"},
            },
            "required": ["report_text"],
        },
    ),
]


# --------------------------------------------------
# 4. Main agent function
# --------------------------------------------------

def run_agent(user_request: str) -> dict:
    """Select a tool, validate arguments, execute it, and return a final response."""

    if not user_request.strip():
        raise ValueError("The request cannot be empty.")

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing.")

    model_name = os.getenv(
        "GEMINI_MODEL",
        "gemini-3.5-flash-lite",
    )

    client = genai.Client(api_key=api_key)

    # First Gemini call: select a tool and generate arguments.
    response = client.models.generate_content(
        model=model_name,
        contents=user_request,
        config=types.GenerateContentConfig(
            tools=[
                types.Tool(
                    function_declarations=TOOL_DECLARATIONS
                )
            ],
            tool_config=types.ToolConfig(
                function_calling_config=types.FunctionCallingConfig(
                    mode="ANY"
                )
            ),
        ),
    )

    if not response.candidates:
        raise ValueError("Gemini returned no response candidates.")

    model_content = response.candidates[0].content

    if not model_content or not model_content.parts:
        raise ValueError("Gemini returned an empty response.")

    results = []
    function_response_parts = []

    # --------------------------------------------------
    # 5. Validate and execute selected tools
    # --------------------------------------------------

    for part in model_content.parts:

        if not part.function_call:
            continue

        function_call = part.function_call
        tool_name = function_call.name
        arguments = dict(function_call.args or {})

        logging.info(
            "Model decision: %s | Arguments: %s",
            tool_name,
            json.dumps(arguments, default=str),
        )

        if tool_name not in TOOL_CONFIG:
            raise ValueError(
                f"Unknown tool requested by Gemini: {tool_name}"
            )

        tool_details = TOOL_CONFIG[tool_name]

        try:
            validated_arguments = tool_details["schema"].model_validate(
                arguments
            )

        except ValidationError as error:
            logging.exception("Tool argument validation failed.")

            raise ValueError(
                f"Invalid arguments for {tool_name}: {error}"
            ) from error

        clean_arguments = validated_arguments.model_dump()

        logging.info(
            "Validated arguments for %s: %s",
            tool_name,
            json.dumps(clean_arguments, default=str),
        )

        # Execute the selected Python function.
        tool_result = tool_details["function"](
            **clean_arguments
        )

        logging.info(
            "Tool result for %s: %s",
            tool_name,
            json.dumps(tool_result, default=str),
        )

        results.append({
            "tool": tool_name,
            "arguments": clean_arguments,
            "result": tool_result,
        })

        # Prepare the function response for Gemini.
        function_response_parts.append(
            types.Part.from_function_response(
                name=tool_name,
                response={"result": tool_result},
            )
        )

    if not results:
        raise ValueError("Gemini did not select a tool.")

    # --------------------------------------------------
    # 6. Send executed tool results back to Gemini
    # --------------------------------------------------

    final_contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text=user_request)
            ],
        ),
        model_content,
        types.Content(
            role="user",
            parts=function_response_parts,
        ),
    ]

    final_response = client.models.generate_content(
        model=model_name,
        contents=final_contents,
        config=types.GenerateContentConfig(
            system_instruction=(
                "Explain the tool result clearly and concisely. "
                "Use the returned tool data as the source of truth. "
                "Do not invent calculations or values."
            ),
        ),
    )

    final_text = (final_response.text or "").strip()

    if not final_text:
        final_text = (
            "The tool executed successfully. "
            "See tool_results for the exact result."
        )

    # --------------------------------------------------
    # 7. Log final response and return structured output
    # --------------------------------------------------

    logging.info(
        "Final model response: %s",
        final_text,
    )

    return {
        "status": "success",
        "tool_results": results,
        "final_response": final_text,
    }
