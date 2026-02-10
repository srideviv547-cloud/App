"""Flask web application for the task manager."""

import os
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for

from .service import TaskService
from .storage import TaskStorage


def create_app(storage_path: str | Path | None = None) -> Flask:
    """Create and configure the Flask application."""
    app = Flask(
        __name__,
        template_folder="templates",
        static_folder="static",
    )

    path = storage_path or os.environ.get("TASK_MANAGER_DB", "tasks.json")
    storage = TaskStorage(path)
    service = TaskService(storage)

    @app.route("/")
    def index():
        """Render the main task list page."""
        filter_val = request.args.get("filter", "all")
        if filter_val == "pending":
            tasks = service.list_tasks(completed_only=False)
        elif filter_val == "completed":
            tasks = service.list_tasks(completed_only=True)
        else:
            tasks = service.list_tasks()
        return render_template("index.html", tasks=tasks, filter=filter_val)

    @app.route("/add", methods=["POST"])
    def add_task():
        """Add a new task."""
        title = request.form.get("title", "").strip()
        if title:
            service.add_task(title, request.form.get("description", "").strip())
        return redirect(url_for("index"))

    @app.route("/complete/<task_id>", methods=["POST"])
    def complete_task(task_id: str):
        """Mark a task as completed."""
        service.complete_task(task_id)
        return redirect(request.referrer or url_for("index"))

    @app.route("/delete/<task_id>", methods=["POST"])
    def delete_task(task_id: str):
        """Delete a task."""
        service.delete_task(task_id)
        return redirect(request.referrer or url_for("index"))

    return app


def run_server(host: str = "127.0.0.1", port: int = 5000, debug: bool = True) -> None:
    """Run the Flask development server."""
    app = create_app()
    app.run(host=host, port=port, debug=debug)


if __name__ == "__main__":
    run_server()
