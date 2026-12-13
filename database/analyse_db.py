import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "monitoring.db"

with sqlite3.connect(DB_PATH) as conn:
    cursor = conn.cursor()

    # 1. Count total monitoring records
    cursor.execute("SELECT COUNT(*) FROM monitoring_logs")
    print("Total checks:", cursor.fetchone()[0])

    # 2. Calculate average response time
    cursor.execute("SELECT AVG(response_time) FROM monitoring_logs")
    print("Average response time:", cursor.fetchone()[0], "ms")

    # 3. Find degraded APIs
    cursor.execute("""
        SELECT api_name, response_time
        FROM monitoring_logs
        WHERE health = 'Degraded'
    """)

    print("\nDegraded APIs:")
    for record in cursor.fetchall():
        print(record)

    # 4. Count records by health status
    cursor.execute("""
        SELECT health, COUNT(*)
        FROM monitoring_logs
        GROUP BY health
    """)

    print("\nHealth summary:")
    for record in cursor.fetchall():
        print(record)

    # 5. Rank APIs by response time
    cursor.execute("""
        SELECT api_name, response_time
        FROM monitoring_logs
        ORDER BY response_time ASC
    """)

    print("\nAPI performance ranking:")
    for record in cursor.fetchall():
        print(record)
