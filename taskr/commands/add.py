import typer
from typing import Annotated
from taskr.db import insert_task
from taskr.utils.dates import resolve_due_filter

def add(
    title: Annotated[str, typer.Argument(help="task description")],
    priority: Annotated[str, typer.Option("--priority", "-p", help="low, medium or high")] = "medium",
    due: Annotated[str | None, typer.Option("--due", help="Due date, e.g. 2025-07-02")] = None,
    tags: Annotated[str | None, typer.Option("--tag", help="Comma-separated tags, e.g. work, urgent")] = None,
):
    """Add a new task"""
    if due is not None:
        due = resolve_due_filter(due)

    task_id = insert_task(title, priority=priority, due=due, tags=tags)
    typer.echo(f"Created task #{task_id}: {title}")
