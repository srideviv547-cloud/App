"""JSON file storage for tasks."""

import json
from pathlib import Path
from typing import List

from .models import Task


class TaskStorage:
    """Handles persistence of tasks to a JSON file."""

    def __init__(self, file_path: str | Path = "tasks.json"):
        self.file_path = Path(file_path)

    def load(self) -> List[Task]:
        """Load all tasks from storage."""
        if not self.file_path.exists():
            return []
        try:
            with open(self.file_path, encoding="utf-8") as f:
                data = json.load(f)
            return [Task.from_dict(item) for item in data.get("tasks", [])]
        except (json.JSONDecodeError, KeyError):
            return []

    def save(self, tasks: List[Task]) -> None:
        """Save all tasks to storage."""
        data = {"tasks": [t.to_dict() for t in tasks]}
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
