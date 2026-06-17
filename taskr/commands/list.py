import typer
from taskr.db import fetch_all_tasks


def list_tasks():
    """List all tasks"""
    tasks = fetch_all_tasks()
    if not tasks:
        typer.echo("Your task list is empty!")
        return

    for task in tasks:
        typer.echo(f"#{task['id']}: {task['title']}. Due on {task['due']}")
