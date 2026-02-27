"""Task Manager API - A simple Flask REST API for managing tasks."""

from flask import Flask, jsonify, request, abort
from datetime import datetime

app = Flask(__name__)

# In-memory storage for tasks
tasks = [
    {
        "id": 1,
        "title": "Set up CI/CD pipeline",
        "description": "Configure GitHub Actions for automated testing and deployment",
        "status": "in_progress",
        "priority": "high",
        "created_at": "2026-02-20T10:00:00Z",
    },
    {
        "id": 2,
        "title": "Write unit tests",
        "description": "Add test coverage for all API endpoints",
        "status": "pending",
        "priority": "high",
        "created_at": "2026-02-21T09:00:00Z",
    },
    {
        "id": 3,
        "title": "Add authentication",
        "description": "Implement JWT-based authentication for the API",
        "status": "pending",
        "priority": "medium",
        "created_at": "2026-02-22T14:30:00Z",
    },
]

next_id = 4


def find_task(task_id):
    """Find a task by its ID."""
    return next((task for task in tasks if task["id"] == task_id), None)


@app.route("/tasks", methods=["GET"])
def get_tasks():
    """Get all tasks, optionally filtered by status."""
    status = request.args.get("status")
    search = request.args.get("search")

    result = tasks

    if status:
        result = [t for t in result if t["status"] == status]

    if search:
        result = [t for t in result if search.lower() in t["title"].lower()]

    return jsonify({"tasks": result, "count": len(result)})


@app.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    """Get a single task by ID."""
    task = find_task(task_id)
    if task is None:
        abort(404, description="Task not found")
    return jsonify(task)


@app.route("/tasks", methods=["POST"])
def create_task():
    """Create a new task."""
    global next_id

    if not request.is_json:
        abort(400, description="Content-Type must be application/json")

    if not request.json or "title" not in request.json:
        abort(400, description="Title is required")

    title = request.json["title"]
    if len(title) < 3:
        abort(400, description="Title must be at least 3 characters long")

    task = {
        "id": next_id,
        "title": title,
        "description": request.json.get("description", ""),
        "status": "pending",
        "priority": request.json.get("priority", "medium"),
        "created_at": datetime.utcnow().isoformat() + "Z",
    }

    tasks.append(task)
    next_id += 1

    return jsonify(task), 201


@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    """Update an existing task."""
    task = find_task(task_id)
    if task is None:
        abort(404, description="Task not found")

    if not request.is_json:
        abort(400, description="Content-Type must be application/json")

    if not request.json:
        abort(400, description="Request body is required")

    valid_statuses = ["pending", "in_progress", "done"]

    if "status" in request.json and request.json["status"] not in valid_statuses:
        abort(400, description=f"Status must be one of: {', '.join(valid_statuses)}")

    task["title"] = request.json.get("title", task["title"])
    task["description"] = request.json.get("description", task["description"])
    task["status"] = request.json.get("status", task["status"])
    task["priority"] = request.json.get("priority", task["priority"])

    return jsonify(task)


@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    """Delete a task."""
    task = find_task(task_id)
    if task is None:
        abort(404, description="Task not found")

    tasks.remove(task)
    return jsonify({"message": "Task deleted successfully"}), 200


@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": str(error.description)}), 404


@app.errorhandler(400)
def bad_request(error):
    return jsonify({"error": str(error.description)}), 400


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
