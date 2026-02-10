"""Tests for the Flask web application."""

import tempfile
from pathlib import Path

import pytest

from task_manager.web import create_app


@pytest.fixture
def temp_storage_path():
    """Provide a temporary JSON file path for storage."""
    with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as f:
        path = Path(f.name)
    yield path
    path.unlink(missing_ok=True)


@pytest.fixture
def client(temp_storage_path):
    """Provide a test client for the Flask app."""
    app = create_app(storage_path=temp_storage_path)
    app.config["TESTING"] = True
    return app.test_client()


def test_index_empty(client):
    """Index page loads and shows empty state."""
    resp = client.get("/")
    assert resp.status_code == 200
    assert b"No tasks yet" in resp.data or b"No tasks" in resp.data


def test_add_task(client):
    """POST /add creates a task and redirects."""
    resp = client.post("/add", data={"title": "Web UI task", "description": "Test"})
    assert resp.status_code == 302

    resp = client.get("/")
    assert b"Web UI task" in resp.data


def test_complete_task(client):
    """POST /complete marks task as done."""
    client.post("/add", data={"title": "To complete"})
    resp = client.get("/")
    # Extract task id from the complete form action
    data = resp.data.decode()
    import re
    match = re.search(r'/complete/([a-f0-9-]+)', data)
    assert match, "Complete form not found"
    task_id = match.group(1)

    resp = client.post(f"/complete/{task_id}")
    assert resp.status_code == 302

    resp = client.get("/?filter=completed")
    assert b"To complete" in resp.data


def test_filter_pending(client):
    """Filter=pending shows only pending tasks."""
    client.post("/add", data={"title": "Pending one"})
    resp = client.get("/?filter=pending")
    assert resp.status_code == 200
    assert b"Pending one" in resp.data
