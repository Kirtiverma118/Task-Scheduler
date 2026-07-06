import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from flask import Flask, request, jsonify
from scheduler import schedule_tasks

app = Flask(__name__)


@app.route("/schedule", methods=["POST"])
def schedule():
    """
    Expects JSON body:
    {
        "tasks": ["High", "Low", "Medium"]
    }

    Returns JSON:
    {
        "execution_order": ["High", "Medium", "Low"],
        "summary": {"High": 1, "Medium": 1, "Low": 1},
        "total_tasks": 3
    }
    """
    data = request.get_json()

    if data is None or "tasks" not in data:
        return jsonify({"error": "Please provide 'tasks' list in request body"}), 400

    tasks = data.get("tasks")
    result = schedule_tasks(tasks)

    if "error" in result:
        return jsonify(result), 400

    return jsonify(result), 200


@app.route("/", methods=["GET"])
def health_check():
    return jsonify({"status": "Priority-Based Task Scheduler API is running ✅"})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
