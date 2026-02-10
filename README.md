# Task Manager

A task manager with **CLI** and **Web UI**, JSON persistence, and tests. Built with Python, Flask, and pytest.

## Features

- **Add tasks** with optional descriptions
- **List tasks** (all, pending only, or completed only)
- **Complete tasks** by ID (supports partial ID match) or via UI
- **Delete tasks** by ID or via UI
- **Persistent storage** to a JSON file (default: `tasks.json`)
- **Web UI** – dark-themed interface for managing tasks in the browser

## Installation

```bash
pip install -e .
```

Or install dependencies only:

```bash
pip install -r requirements.txt
```

## Usage

```bash
# Add a task
task-manager add "Buy groceries" -d "Milk, eggs, bread"

# List all tasks
task-manager list

# List only pending tasks
task-manager list -p

# List only completed tasks
task-manager list -c

# Mark a task complete (use full or partial ID from list output)
task-manager complete abc12345

# Delete a task
task-manager delete abc12345

# Use a custom data file
task-manager -f my-tasks.json add "Custom file task"
```

Or run as a module:

```bash
python -m task_manager.cli add "My task"
```

## Web UI

Start the web server:

```bash
task-manager-web
# Or: python -c "from task_manager.web import run_server; run_server()"
```

Then open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.

Use a custom data file:

```bash
set TASK_MANAGER_DB=my-tasks.json
task-manager-web
```

## Project Structure

```
App/
├── src/
│   └── task_manager/
│       ├── __init__.py
│       ├── models.py      # Task dataclass
│       ├── storage.py     # JSON persistence
│       ├── service.py     # Business logic
│       ├── cli.py         # CLI interface
│       ├── web.py         # Flask web application
│       └── templates/     # HTML templates
├── tests/
│   ├── conftest.py        # Pytest fixtures
│   ├── test_models.py
│   ├── test_storage.py
│   ├── test_service.py
│   └── test_cli.py
├── requirements.txt
├── pyproject.toml
└── README.md
```

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=task_manager --cov-report=term-missing

# Run specific test file
pytest tests/test_service.py -v
```

## Engineering Practices

- **Separation of concerns**: Models, storage, service, and CLI are in separate modules
- **Dependency injection**: `TaskService` accepts optional `TaskStorage` for testability
- **Type hints**: Used throughout for clarity and tooling support
- **Testing**: Pytest with fixtures for isolated, repeatable tests
- **Documentation**: Docstrings and README for usage and structure
