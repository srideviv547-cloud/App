"""Tests for CLI commands."""

import tempfile
from pathlib import Path

import pytest

from task_manager.cli import main, resolve_task_id
from task_manager.service import TaskService
from task_manager.storage import TaskStorage


@pytest.fixture
def temp_json_path():
    """Provide a temporary JSON file path."""
    with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as f:
        path = Path(f.name)
    yield path
    path.unlink(missing_ok=True)


def _cli_args(file_path: Path, *args: str) -> list:
    """Build CLI args with -f pointing to temp file."""
    return ["-f", str(file_path)] + list(args)


def test_cli_add(temp_json_path, capsys):
    """CLI add command adds a task and prints confirmation."""
    args = _cli_args(temp_json_path, "add", "CLI test task", "-d", "description")
    exit_code = main(args)
    assert exit_code == 0
    out, _ = capsys.readouterr()
    assert "CLI test task" in out
    assert "Added task" in out


def test_cli_list_empty(temp_json_path, capsys):
    """CLI list shows 'No tasks' when empty."""
    args = _cli_args(temp_json_path, "list")
    exit_code = main(args)
    assert exit_code == 0
    out, _ = capsys.readouterr()
    assert "No tasks" in out


def test_cli_add_then_list(temp_json_path, capsys):
    """Add task via CLI then list shows it."""
    main(_cli_args(temp_json_path, "add", "Task A"))
    exit_code = main(_cli_args(temp_json_path, "list"))
    assert exit_code == 0
    out, _ = capsys.readouterr()
    assert "Task A" in out
    assert "Tasks (1):" in out


def test_resolve_task_id_partial(temp_json_path):
    """resolve_task_id finds task by partial ID."""
    service = TaskService(storage=TaskStorage(temp_json_path))
    task = service.add_task("Partial lookup")
    prefix = task.id[:8]
    full_id = resolve_task_id(service, prefix)
    assert full_id == task.id
