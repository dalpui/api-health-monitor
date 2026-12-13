import sqlite3
from pathlib import Path
from datetime import datetime, timezone

DB_PATH = Path(__file__).resolve().parent / "monitoring.db"

timestamp = datetime.now(timezone.utc).isoformat()

sample_data = [
    (
        "JSONPlaceholder",
        "https://jsonplaceholder.typicode.com/posts/1",
        200, 819, 1000, True,
        "Healthy", None, timestamp
    ),
    (
        "Open-Meteo",
        "https://api.open-meteo.com/v1/forecast?latitude=3.1390&longitude=101.6869&current=temperature_2m",
        200, 1070, 1000, True,
        "Degraded", None, timestamp
    ),
    (
        "GitHub",
        "https://api.github.com/repos/octocat/Hello-World",
        200, 1201, 1000, True,
        "Degraded", None, timestamp
    )
]

with sqlite3.connect(DB_PATH) as conn:

    conn.executemany("""
        INSERT INTO monitoring_logs (
            api_name, url, status_code,
            response_time, threshold, valid_data,
            health, error_message, checked_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, sample_data)

    conn.commit()

print("3 sample monitoring records inserted successfully!")