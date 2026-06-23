import typer

from taskr.db import fetch_tasks

def stats():
    """Show tasks stats"""
    total = len(fetch_tasks())
    completed = len(fetch_tasks(done=True))
    pending = len(fetch_tasks(done=False))
    overdue = len(fetch_tasks(overdue=True))
    
    typer.echo(f"Total tasks: {total}")
    typer.echo(f"Completed:   {completed}")
    typer.echo(f"Pending:     {pending}")
    typer.echo(f"Overdue:     {overdue}")
