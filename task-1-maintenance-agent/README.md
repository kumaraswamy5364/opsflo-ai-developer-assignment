# Task 1 — Intelligent Maintenance Agent

A command-line Python application that accepts a natural-language maintenance complaint,
classifies it with Gemini, validates the structured result with Pydantic, and stores it in SQLite.

## Requirements
- Python 3.10+
- A Gemini API key from Google AI Studio

## Setup

```bash
python -m venv .venv
```

Activate it:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file by copying `.env.example`, then add your Gemini API key:

```env
GEMINI_API_KEY=your_real_key_here
GEMINI_MODEL=gemini-2.5-flash
```

Do not commit `.env` or share your API key.

## Run

```bash
python main.py
```

Enter a complaint when prompted. The application prints a JSON result and saves it to
`database/maintenance.db`.

## Example input

```text
The motor is overheating and there is a burning smell.
```

## Example output shape

```json
{
  "complaint": "The motor is overheating and there is a burning smell.",
  "category": "Electrical",
  "priority": "High",
  "explanation": "The burning smell and overheating indicate a potentially serious equipment hazard.",
  "id": 1
}
```

The category is an AI judgement and may differ when the complaint lacks enough detail.
The priority rules are documented in `prompt.py`.

## Design
- `main.py`: command-line entry point and workflow orchestration.
- `classifier.py`: Gemini API call and local response validation.
- `prompt.py`: category and priority decision rules.
- `models.py`: strict Pydantic schema and allowed values.
- `database.py`: SQLite table creation and parameterized insert.
- `database/`: generated local database.

## Current limitations
This is an assessment prototype. It does not connect to real equipment, verify sensor telemetry,
or replace a human safety assessment. Production deployment should add authentication, audit logs,
human review for critical incidents, monitoring, and a managed database.
