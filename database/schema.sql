CREATE TABLE IF NOT EXISTS monitoring_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    api_name TEXT NOT NULL,
    url TEXT NOT NULL,
    status_code INTEGER,
    response_time INTEGER NOT NULL,
    threshold INTEGER NOT NULL DEFAULT 1000,
    valid_data BOOLEAN NOT NULL,
    health TEXT NOT NULL CHECK (
        health IN ('Healthy', 'Degraded', 'Unhealthy')
    ),
    error_message TEXT,
    checked_at TEXT NOT NULL
);