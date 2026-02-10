"""Tests for TaskService."""

import pytest

from task_manager.service import TaskService


def test_add_task(service):
    """add_task creates and persists a task."""
    task = service.add_task("Buy milk", "From the store")
    assert task.title == "Buy milk"
    assert task.description == "From the store"
    assert task.completed is False
    assert len(task.id) > 0

    tasks = service.list_tasks()
    assert len(tasks) == 1
    assert tasks[0].title == "Buy milk"


def test_list_tasks_filter_pending(service):
    """list_tasks(completed_only=False) returns only pending."""
    service.add_task("Pending 1")
    service.add_task("Pending 2")
    t3 = service.add_task("Done")
    service.complete_task(t3.id)

    pending = service.list_tasks(completed_only=False)
    assert len(pending) == 2
    assert all(not t.completed for t in pending)


def test_list_tasks_filter_completed(service):
    """list_tasks(completed_only=True) returns only completed."""
    t1 = service.add_task("Task 1")
    service.add_task("Task 2")
    service.complete_task(t1.id)

    completed = service.list_tasks(completed_only=True)
    assert len(completed) == 1
    assert completed[0].title == "Task 1"
    assert completed[0].completed is True


def test_get_task(service):
    """get_task returns task by ID."""
    added = service.add_task("Find me")
    found = service.get_task(added.id)
    assert found is not None
    assert found.id == added.id
    assert found.title == "Find me"


def test_get_task_not_found(service):
    """get_task returns None for unknown ID."""
    assert service.get_task("nonexistent-id") is None


def test_complete_task(service):
    """complete_task marks task as done."""
    task = service.add_task("Do it")
    result = service.complete_task(task.id)
    assert result is not None
    assert result.completed is True
    assert service.get_task(task.id).completed is True


def test_complete_task_not_found(service):
    """complete_task returns None for unknown ID."""
    assert service.complete_task("unknown") is None


def test_delete_task(service):
    """delete_task removes task from storage."""
    task = service.add_task("Remove me")
    assert service.delete_task(task.id) is True
    assert service.get_task(task.id) is None
    assert len(service.list_tasks()) == 0


def test_delete_task_not_found(service):
    """delete_task returns False when task does not exist."""
    assert service.delete_task("unknown-id") is False
