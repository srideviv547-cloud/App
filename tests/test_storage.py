"""Tests for TaskStorage."""

import json
import tempfile
from pathlib import Path

import pytest

from task_manager.models import Task
from task_manager.storage import TaskStorage


def test_load_empty_when_file_missing():
    """load() returns empty list when file does not exist."""
    storage = TaskStorage(Path("/nonexistent/path/tasks.json"))
    assert storage.load() == []


def test_save_and_load(temp_storage):
    """Tasks are persisted and restored correctly."""
    tasks = [
        Task(id="1", title="One", completed=False),
        Task(id="2", title="Two", completed=True),
    ]
    temp_storage.save(tasks)
    loaded = temp_storage.load()
    assert len(loaded) == 2
    assert loaded[0].id == "1" and loaded[0].title == "One"
    assert loaded[1].id == "2" and loaded[1].completed is True


def test_load_returns_empty_on_invalid_json(temp_storage):
    """load() returns empty list when JSON is invalid."""
    temp_storage.file_path.write_text("{ invalid }", encoding="utf-8")
    assert temp_storage.load() == []
