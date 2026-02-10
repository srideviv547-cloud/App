"""CLI interface for the task manager."""

import argparse
import sys
from typing import Optional

from .service import TaskService
from .storage import TaskStorage


def format_task(task) -> str:
    """Format a task for display."""
    status = "[x]" if task.completed else "[ ]"
    desc = f" - {task.description}" if task.description else ""
    return f"  {status} {task.id[:8]}... {task.title}{desc}"


def cmd_add(service: TaskService, title: str, description: str = "") -> int:
    """Add a new task."""
    task = service.add_task(title, description)
    print(f"Added task: {task.title} (id: {task.id[:8]}...)")
    return 0


def cmd_list(
    service: TaskService,
    all_tasks: bool = True,
    pending: bool = False,
    completed: bool = False,
) -> int:
    """List tasks."""
    if pending:
        tasks = service.list_tasks(completed_only=False)
    elif completed:
        tasks = service.list_tasks(completed_only=True)
    else:
        tasks = service.list_tasks()

    if not tasks:
        print("No tasks found.")
        return 0

    print(f"Tasks ({len(tasks)}):")
    for task in tasks:
        print(format_task(task))
    return 0


def cmd_complete(service: TaskService, task_id: str) -> int:
    """Mark a task as completed."""
    task = service.complete_task(task_id)
    if task:
        print(f"Completed: {task.title}")
        return 0
    print(f"Task not found: {task_id}", file=sys.stderr)
    return 1


def cmd_delete(service: TaskService, task_id: str) -> int:
    """Delete a task."""
    if service.delete_task(task_id):
        print("Task deleted.")
        return 0
    print(f"Task not found: {task_id}", file=sys.stderr)
    return 1


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        prog="task-manager",
        description="Manage your tasks from the command line.",
    )
    parser.add_argument(
        "-f", "--file",
        default="tasks.json",
        help="Path to tasks JSON file (default: tasks.json)",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # add
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Task title")
    add_parser.add_argument("-d", "--description", default="", help="Task description")

    # list
    list_parser = subparsers.add_parser("list", help="List tasks")
    list_parser.add_argument("-p", "--pending", action="store_true", help="Show only pending")
    list_parser.add_argument("-c", "--completed", action="store_true", help="Show only completed")

    # complete
    complete_parser = subparsers.add_parser("complete", help="Mark task as completed")
    complete_parser.add_argument("task_id", help="Task ID (full or partial)")

    # delete
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("task_id", help="Task ID (full or partial)")

    return parser


def resolve_task_id(service: TaskService, task_id: str) -> Optional[str]:
    """Resolve partial task ID to full ID."""
    tasks = service.list_tasks()
    if len(task_id) >= 8:
        for t in tasks:
            if t.id.startswith(task_id) or t.id == task_id:
                return t.id
    return None


def main(args: Optional[list] = None) -> int:
    """Entry point for the CLI."""
    parser = create_parser()
    parsed = parser.parse_args(args)

    storage = TaskStorage(parsed.file)
    service = TaskService(storage)

    if parsed.command == "add":
        return cmd_add(service, parsed.title, parsed.description)

    if parsed.command == "list":
        return cmd_list(
            service,
            pending=parsed.pending,
            completed=parsed.completed,
        )

    if parsed.command == "complete":
        full_id = resolve_task_id(service, parsed.task_id)
        if not full_id:
            print(f"Task not found: {parsed.task_id}", file=sys.stderr)
            return 1
        return cmd_complete(service, full_id)

    if parsed.command == "delete":
        full_id = resolve_task_id(service, parsed.task_id)
        if not full_id:
            print(f"Task not found: {parsed.task_id}", file=sys.stderr)
            return 1
        return cmd_delete(service, full_id)

    return 0


if __name__ == "__main__":
    sys.exit(main())
