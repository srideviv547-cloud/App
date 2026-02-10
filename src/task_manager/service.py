"""Business logic for the task manager."""

import uuid
from typing import List, Optional

from .models import Task
from .storage import TaskStorage


class TaskService:
    """Orchestrates task operations with persistence."""

    def __init__(self, storage: Optional[TaskStorage] = None):
        self.storage = storage or TaskStorage()

    def add_task(self, title: str, description: str = "") -> Task:
        """Create and persist a new task."""
        tasks = self.storage.load()
        task = Task(
            id=str(uuid.uuid4()),
            title=title.strip(),
            description=description.strip(),
        )
        tasks.append(task)
        self.storage.save(tasks)
        return task

    def list_tasks(self, completed_only: Optional[bool] = None) -> List[Task]:
        """List tasks, optionally filtered by completion status."""
        tasks = self.storage.load()
        if completed_only is None:
            return tasks
        return [t for t in tasks if t.completed == completed_only]

    def get_task(self, task_id: str) -> Optional[Task]:
        """Retrieve a single task by ID."""
        tasks = self.storage.load()
        return next((t for t in tasks if t.id == task_id), None)

    def complete_task(self, task_id: str) -> Optional[Task]:
        """Mark a task as completed."""
        tasks = self.storage.load()
        for task in tasks:
            if task.id == task_id:
                task.completed = True
                self.storage.save(tasks)
                return task
        return None

    def delete_task(self, task_id: str) -> bool:
        """Remove a task by ID. Returns True if deleted."""
        tasks = self.storage.load()
        original_count = len(tasks)
        tasks = [t for t in tasks if t.id != task_id]
        if len(tasks) < original_count:
            self.storage.save(tasks)
            return True
        return False
