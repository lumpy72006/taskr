import typer
from typing import Annotated
from taskr.db import delete_task

def delete(task_id: Annotated[int, typer.Argument(help="id of task to delete")]):
    """Delete task"""
    try:
        delete_task(task_id)
        typer.echo(f"Deleted task #{task_id}.")
    except ValueError as e:
        typer.echo(f"{e}")
