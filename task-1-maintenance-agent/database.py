import sqlite3
from pathlib import Path
from models import MaintenanceResult

DB_PATH = Path(__file__).parent / "database" / "maintenance.db"

def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS maintenance_complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                complaint TEXT NOT NULL,
                category TEXT NOT NULL,
                priority TEXT NOT NULL,
                explanation TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

def save_complaint(result: MaintenanceResult) -> int:
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO maintenance_complaints
                (complaint, category, priority, explanation)
            VALUES (?, ?, ?, ?)
            """,
            (
                result.complaint,
                result.category.value,
                result.priority.value,
                result.explanation,
            ),
        )
        return int(cursor.lastrowid)

def get_all_complaints():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM maintenance_complaints ORDER BY id DESC"
        ).fetchall()
        return [dict(row) for row in rows]
