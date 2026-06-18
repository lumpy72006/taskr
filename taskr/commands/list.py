import typer
from taskr.db import fetch_tasks
from taskr.utils.display import render_tasks


def list_tasks(
    tag: str = typer.Option(None, "--tag"),
    due: str = typer.Option(None, "--due"),
    priority: str = typer.Option(None, "--priority"),
    done: bool = typer.Option(None, "--done/--not-done"),
    overdue: bool = typer.Option(None, "--overdue")
):
    """List tasks, optionally filtered"""
    tasks = fetch_tasks(tag=tag, due=due, priority=priority, done=done, overdue=overdue)
    if not tasks:
        if any([tag, due, priority, done is not None, overdue is not None]):
            typer.echo("No tasks match that filter")
        else:
            typer.echo("Your task list is empty!")
        return

    render_tasks(tasks)
