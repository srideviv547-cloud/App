"""Pytest fixtures for task manager tests."""

import tempfile
from pathlib import Path

import pytest

from task_manager.storage import TaskStorage
from task_manager.service import TaskService


@pytest.fixture
def temp_storage():
    """Provide a TaskStorage backed by a temporary file."""
    with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as f:
        path = Path(f.name)
    try:
        yield TaskStorage(path)
    finally:
        path.unlink(missing_ok=True)


@pytest.fixture
def service(temp_storage):
    """Provide a TaskService with isolated storage."""
    return TaskService(storage=temp_storage)
