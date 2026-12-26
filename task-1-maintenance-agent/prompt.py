def build_prompt(complaint: str) -> str:
    return f"""
You are an industrial maintenance complaint classification assistant.

Analyze the complaint and return only the requested structured fields.

CATEGORY — choose exactly one:
- Electrical: wiring, power supply, motor electrical fault, short circuit.
- Mechanical: belts, bearings, gears, vibration, physical wear, moving parts.
- Sensor: sensor, instrumentation, readings, calibration, signal failure.
- Unknown: insufficient information or no defensible category.

PRIORITY — choose exactly one:
- High: safety hazard, burning smell, smoke, fire risk, serious overheating,
  equipment stopped, or major production interruption.
- Medium: equipment still operates but has reduced performance, recurring fault,
  abnormal noise, or a non-critical sensor issue.
- Low: minor issue with little or no operational impact.

Do not invent facts. If the category is unclear, use Unknown.
Use the complaint's reported facts only. The explanation should be one short sentence.

Complaint:
{complaint}
""".strip()
