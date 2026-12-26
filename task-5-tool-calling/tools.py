
def calculate_downtime(hours: float, cost_per_hour: float) -> dict:
    """Calculate the financial loss caused by machine downtime."""
    if hours < 0 or cost_per_hour < 0:
        raise ValueError("Hours and cost per hour cannot be negative.")

    total_loss = hours * cost_per_hour

    return {
        "tool": "calculate_downtime",
        "hours": hours,
        "cost_per_hour": cost_per_hour,
        "total_downtime_cost": round(total_loss, 2),
        "currency": "INR"
    }


def estimate_repair_cost(parts_cost: float, labor_cost: float) -> dict:
    """Calculate the estimated total repair cost."""
    if parts_cost < 0 or labor_cost < 0:
        raise ValueError("Costs cannot be negative.")

    total_cost = parts_cost + labor_cost

    return {
        "tool": "estimate_repair_cost",
        "parts_cost": parts_cost,
        "labor_cost": labor_cost,
        "total_repair_cost": round(total_cost, 2),
        "currency": "INR"
    }


def generate_summary(report_text: str) -> dict:
    """Generate a concise summary from a maintenance report."""
    if not report_text.strip():
        raise ValueError("Report text cannot be empty.")

    summary = " ".join(report_text.split())

    return {
        "tool": "generate_summary",
        "summary": summary[:500],
        "original_length": len(report_text)
    }
