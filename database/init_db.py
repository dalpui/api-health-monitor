import sqlite3
from pathlib import Path

# Database folder
BASE_DIR = Path(__file__).resolve().parent

# File locations
DB_PATH = BASE_DIR / "monitoring.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"

# Connect to SQLite
with sqlite3.connect(DB_PATH) as conn:

    # Read the SQL schema
    schema = SCHEMA_PATH.read_text(encoding="utf-8")

    # Execute SQL statements
    conn.executescript(schema)

    conn.commit()

print("Database initialized successfully!")
print(f"Database location: {DB_PATH}")
