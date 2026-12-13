from db import insert_log, get_logs, get_summary
from datetime import datetime, timezone

# Simulate data received from n8n
sample_log = {
    "apiName": "GitHub",
    "url": "https://api.github.com/repos/octocat/Hello-World",
    "statusCode": 200,
    "responseTime": 450,
    "threshold": 1000,
    "validData": True,
    "health": "Healthy",
    "errorMessage": None,
    "timestamp": datetime.now(timezone.utc).isoformat()
}

# Insert the record
record_id = insert_log(sample_log)

print("Record inserted successfully!")
print("Record ID:", record_id)

# Retrieve the latest record
print("\nLatest record:")
print(get_logs()[0])

# Display statistics
print("\nDatabase summary:")
print(get_summary())
