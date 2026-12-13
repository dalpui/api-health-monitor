import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "monitoring.db"


# Connect to the database
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


# Insert a monitoring record
def insert_log(data):
    with get_connection() as conn:
        cursor = conn.execute("""
            INSERT INTO monitoring_logs (
                api_name, url, status_code,
                response_time, threshold, valid_data,
                health, error_message, checked_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            data["apiName"],
            data["url"],
            data["statusCode"],
            data["responseTime"],
            data["threshold"],
            data["validData"],
            data["health"],
            data["errorMessage"],
            data["timestamp"]
        ))

        conn.commit()
        return cursor.lastrowid


# Retrieve all monitoring records
def get_logs():
    with get_connection() as conn:
        records = conn.execute("""
            SELECT * FROM monitoring_logs
            ORDER BY id DESC
        """).fetchall()

        return [dict(record) for record in records]


# Retrieve monitoring statistics
def get_summary():
    with get_connection() as conn:
        result = conn.execute("""
            SELECT
                COUNT(*) AS total_checks,
                AVG(response_time) AS average_response_time,
                COUNT(CASE WHEN health = 'Healthy' THEN 1 END) AS healthy,
                COUNT(CASE WHEN health = 'Degraded' THEN 1 END) AS degraded,
                COUNT(CASE WHEN health = 'Unhealthy' THEN 1 END) AS unhealthy
            FROM monitoring_logs
        """).fetchone()

        return dict(result)
