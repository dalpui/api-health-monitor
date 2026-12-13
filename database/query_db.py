import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "monitoring.db"

with sqlite3.connect(DB_PATH) as conn:

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM monitoring_logs")

    records = cursor.fetchall()

    for record in records:
        print(record)

    print(f"\nTotal records: {len(records)}")
