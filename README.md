
# OpsFlo AI Developer Intern – Technical Assessment

This repository contains my solutions for **Task 1: Intelligent Maintenance Agent** and **Task 5: Structured Tool Calling & Function Execution**.

The projects demonstrate Python, Google Gemini API, structured AI outputs, SQL database integration, function calling, and input validation.

## Selected Tasks

### Task 1 – Intelligent Maintenance Agent (Agentic AI + SQL)

An AI-powered maintenance complaint classification system that:

- Accepts maintenance complaints in natural language.
- Classifies complaints into Electrical, Mechanical, Sensor, or Unknown.
- Assigns priority levels: Low, Medium, or High.
- Generates structured JSON responses.
- Stores classification results in an SQLite database.

**Technologies:** Python, Google Gemini API, Pydantic, SQLite.

**Project folder:** `task-1-maintenance-agent/`

### Task 5 – Structured Tool Calling & Function Execution

An AI-powered tool-calling system where Gemini selects the appropriate Python function based on a user's request.

Implemented functions:

1. `calculate_downtime` – Calculates financial loss due to machine downtime.
2. `estimate_repair_cost` – Calculates total repair cost.
3. `generate_summary` – Generates a concise maintenance report summary.

Additional features:

- Structured function declarations.
- Pydantic argument validation.
- Python-based function execution.
- Structured tool results.
- Logging of model decisions, tool arguments, results, and final responses.

**Technologies:** Python, Google Gemini API, Pydantic.

**Project folder:** `task-5-tool-calling/`

## Repository Structure

```text
opsflo-ai-developer-assignment/
│
├── task-1-maintenance-agent/
│   ├── main.py
│   ├── classifier.py
│   ├── database.py
│   ├── models.py
│   ├── prompt.py
│   ├── requirements.txt
│   ├── .env.example
│   ├── sample_inputs/
│   └── sample_outputs/
│
├── task-5-tool-calling/
│   ├── main.py
│   ├── agent.py
│   ├── tools.py
│   ├── requirements.txt
│   └── .env.example
│
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10 or later
- Google Gemini API key
- Internet connection for Gemini API access

## Setup and Installation

Clone the repository:

```bash
git clone https://github.com/kumaraswamy5364/opsflo-ai-developer-assignment.git
cd opsflo-ai-developer-assignment
```

### Run Task 1

```bash
cd task-1-maintenance-agent
pip install -r requirements.txt
copy .env.example .env
```

Add your Gemini API key to the `.env` file:

```env
GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Run the application:

```bash
python main.py
```

### Run Task 5

Open another terminal in the repository root:

```bash
cd task-5-tool-calling
pip install -r requirements.txt
copy .env.example .env
```

Add your Gemini API key to the `.env` file:

```env
GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Run the application:

```bash
python main.py
```

## Sample Capabilities

| Task | Example Input | Expected Result |
|---|---|---|
| Task 1 | Motor producing grinding noise and vibration | Mechanical classification with priority |
| Task 1 | Sparks and burning smell from control panel | Electrical classification with high priority |
| Task 1 | Inconsistent temperature sensor readings | Sensor classification |
| Task 5 | Calculate downtime for 5 hours at ₹1,000/hour | ₹5,000 downtime cost |
| Task 5 | Estimate repair cost with ₹2,500 parts and ₹1,500 labor | ₹4,000 repair cost |
| Task 5 | Summarize a motor maintenance report | Concise maintenance summary |

## Assumptions and Trade-offs

- Gemini is used for natural-language understanding and tool selection.
- Python functions perform calculations and tool execution.
- Pydantic validates structured data and function arguments.
- Task 1 uses SQLite for local data persistence.
- Task 5 uses INR for cost calculations.
- Only predefined functions are permitted to execute.

## Future Improvements

- Add automated unit and integration tests.
- Improve API error handling and retry mechanisms.
- Add authentication and role-based access control.
- Add monitoring and production-grade logging.
- Extend the maintenance agent with additional tools and database capabilities.

## Author

**K Kumaraswamy**

GitHub: [kumaraswamy5364](https://github.com/kumaraswamy5364)

---

**OpsFlo AI Developer Intern Technical Assessment – Task 1 and Task 5**
