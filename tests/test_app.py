"""Tests for the Task Manager API."""

import pytest
from app import app


@pytest.fixture
def client():
    """Create a test client."""
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_get_all_tasks(client):
    """Test retrieving all tasks."""
    response = client.get("/tasks")
    assert response.status_code == 200
    data = response.get_json()
    assert "tasks" in data
    assert "count" in data
    assert data["count"] >= 1


def test_get_task_by_id(client):
    """Test retrieving a single task."""
    response = client.get("/tasks/1")
    assert response.status_code == 200
    data = response.get_json()
    assert data["id"] == 1
    assert "title" in data


def test_get_task_not_found(client):
    """Test 404 for non-existent task."""
    response = client.get("/tasks/9999")
    assert response.status_code == 404


def test_create_task(client):
    """Test creating a new task."""
    new_task = {
        "title": "New test task",
        "description": "This is a test task",
        "priority": "low",
    }
    response = client.post("/tasks", json=new_task)
    assert response.status_code == 201
    data = response.get_json()
    assert data["title"] == "New test task"
    assert data["status"] == "pending"


def test_create_task_without_title(client):
    """Test validation - title is required."""
    response = client.post("/tasks", json={"description": "No title"})
    assert response.status_code == 400


def test_create_task_short_title(client):
    """Test validation - title minimum length."""
    response = client.post("/tasks", json={"title": "ab"})
    assert response.status_code == 400


def test_update_task(client):
    """Test updating a task."""
    update = {"status": "done"}
    response = client.put("/tasks/1", json=update)
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "done"


def test_update_task_invalid_status(client):
    """Test validation - invalid status."""
    response = client.put("/tasks/1", json={"status": "invalid"})
    assert response.status_code == 400


def test_delete_task(client):
    """Test deleting a task."""
    response = client.delete("/tasks/1")
    assert response.status_code == 200


def test_filter_tasks_by_status(client):
    """Test filtering tasks by status."""
    response = client.get("/tasks?status=pending")
    assert response.status_code == 200
    data = response.get_json()
    for task in data["tasks"]:
        assert task["status"] == "pending"


def test_search_tasks(client):
    """Test searching tasks by title."""
    response = client.get("/tasks?search=CI")
    assert response.status_code == 200


def test_create_task_non_json(client):
    """Test that non-JSON requests return 400."""
    response = client.post("/tasks", data="not json", content_type="text/plain")
    assert response.status_code == 400
    data = response.get_json()
    assert "application/json" in data["error"]


def test_update_task_non_json(client):
    """Test that non-JSON PUT requests return 400."""
    response = client.put("/tasks/1", data="not json", content_type="text/plain")
    assert response.status_code == 400
