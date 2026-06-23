import typer
from typing import Annotated
from taskr.db import fetch_tasks
from taskr.utils.display import render_tasks


def list_tasks(
    tag: Annotated[str | None, typer.Option("--tag")] = None,
    due: Annotated[str | None, typer.Option("--due")] = None,
    priority: Annotated[str | None, typer.Option("--priority")] = None,
    done: Annotated[bool | None, typer.Option("--done/--not-done")] = None,
    overdue: Annotated[bool | None, typer.Option("--overdue")] = None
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
