import typer
from typing import Annotated
from taskr.db import mark_done

def done(task_id: Annotated[int, typer.Argument(help="mark task with id as done")]):
    """Mark task as done"""
    try:
        mark_done(task_id)
        typer.echo(f"Task #{task_id} marked as done.")
    except ValueError as e:
        typer.echo(f"{e}")
