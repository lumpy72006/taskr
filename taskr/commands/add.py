import typer
from taskr.db import insert_task

def add(
    title: str = typer.Argument(..., help="task description"),
    priority: str = typer.Option("medium", "--priority", "-p", help="low, medium or high"),
    due: str = typer.Option(None, "--due", help="Due date, e.g. 2025-07-02"),
    tags: str = typer.Option(None, "--tag", help="Comma-separated tags, e.g. work,urgent")
):
    """Add a new task"""
    task_id = insert_task(title, priority=priority, due=due, tags=tags)
    typer.echo(f"Created task #{task_id}: {title}")
