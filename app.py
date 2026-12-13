
import sqlite3
from datetime import datetime
from flask import Flask, jsonify, request, render_template
from database.db import get_logs, get_summary, insert_log

app = Flask(__name__)

# Limit incoming request size to 16 KB
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/api/status", methods=["GET"])
def server_status():
    return jsonify({
        "message": "API Health Monitor is running",
        "status": "online"
    })


@app.route("/api/logs", methods=["GET"])
def logs():
    return jsonify(get_logs())


@app.route("/api/summary", methods=["GET"])
def summary():
    return jsonify(get_summary())


@app.route("/api/logs", methods=["POST"])
def create_log():
    data = request.get_json(silent=True)

    required_fields = [
        "apiName",
        "url",
        "statusCode",
        "responseTime",
        "threshold",
        "validData",
        "health",
        "errorMessage",
        "timestamp"
    ]

    # Validate JSON
    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid JSON data"
        }), 400

    # Check required fields
    for field in required_fields:
        if field not in data:
            return jsonify({
                "error": f"Missing field: {field}"
            }), 400

    # Validate health status
    if data["health"] not in [
        "Healthy", "Degraded", "Unhealthy"
    ]:
        return jsonify({
            "error": "Invalid health status"
        }), 400

    # Validate API name
    if not isinstance(data["apiName"], str) or not data["apiName"].strip():
        return jsonify({"error": "Invalid API name"}), 400

    # Validate URL
    if not isinstance(data["url"], str) or not data["url"].startswith(
        ("http://", "https://")
    ):
        return jsonify({"error": "Invalid URL"}), 400

    # Validate HTTP status code
    if data["statusCode"] is not None:
        if type(data["statusCode"]) is not int or not (
            100 <= data["statusCode"] <= 599
        ):
            return jsonify({"error": "Invalid HTTP status code"}), 400

    # Validate response time
    if type(data["responseTime"]) is not int or not (
        0 <= data["responseTime"] <= 2**63 - 1
    ):
        return jsonify({"error": "Invalid response time"}), 400

    # Validate threshold
    if type(data["threshold"]) is not int or not (
        0 < data["threshold"] <= 2**63 - 1
    ):
        return jsonify({"error": "Invalid threshold"}), 400

    # Validate boolean value
    if not isinstance(data["validData"], bool):
        return jsonify({"error": "Invalid validData value"}), 400

    # Validate error message
    if data["errorMessage"] is not None:
        if not isinstance(data["errorMessage"], str):
            return jsonify({"error": "Invalid error message"}), 400

    # Validate timestamp
    if not isinstance(data["timestamp"], str):
        return jsonify({"error": "Invalid timestamp"}), 400

    try:
        timestamp = datetime.fromisoformat(data["timestamp"])

        if timestamp.utcoffset() is None:
            raise ValueError("Timezone required")

    except ValueError:
        return jsonify({
            "error": "Invalid timestamp format"
        }), 400

    # Insert monitoring record into SQLite
    try:
        record_id = insert_log(data)

        return jsonify({
            "message": "Monitoring record saved successfully",
            "id": record_id
        }), 201

    except sqlite3.Error:
        app.logger.exception("Database insertion failed")

        return jsonify({
            "error": "Unable to save monitoring record"
        }), 500


# Handle oversized requests
@app.errorhandler(413)
def request_too_large(error):
    return jsonify({
        "error": "Request payload is too large"
    }), 413


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
