from flask import Flask, jsonify, request, render_template
from database.db import get_logs, get_summary, insert_log

app = Flask(__name__)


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

    if not isinstance(data, dict):
        return jsonify({
            "error": "Invalid JSON data"
        }), 400

    for field in required_fields:
        if field not in data:
            return jsonify({
                "error": f"Missing field: {field}"
            }), 400

    if data["health"] not in [
        "Healthy", "Degraded", "Unhealthy"
    ]:
        return jsonify({
            "error": "Invalid health status"
        }), 400

    record_id = insert_log(data)

    return jsonify({
        "message": "Monitoring record saved successfully",
        "id": record_id
    }), 201


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
