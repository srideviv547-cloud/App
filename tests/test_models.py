"""Tests for Task model."""

from task_manager.models import Task


def test_task_to_dict():
    """Task serializes to dict with all fields."""
    task = Task(
        id="abc123",
        title="Test task",
        completed=True,
        description="A description",
        created_at="2024-01-01T00:00:00",
    )
    d = task.to_dict()
    assert d["id"] == "abc123"
    assert d["title"] == "Test task"
    assert d["completed"] is True
    assert d["description"] == "A description"
    assert d["created_at"] == "2024-01-01T00:00:00"


def test_task_from_dict():
    """Task deserializes from dict."""
    d = {
        "id": "xyz789",
        "title": "From dict",
        "completed": False,
        "description": "",
        "created_at": "2024-02-01T12:00:00",
    }
    task = Task.from_dict(d)
    assert task.id == "xyz789"
    assert task.title == "From dict"
    assert task.completed is False
    assert task.description == ""


def test_task_from_dict_with_defaults():
    """Task.from_dict handles missing optional fields."""
    d = {"id": "id1", "title": "Minimal"}
    task = Task.from_dict(d)
    assert task.completed is False
    assert task.description == ""
    assert "created_at" in dir(task)
