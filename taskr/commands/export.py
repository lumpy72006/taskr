import typer
import json
import csv
from typing import Annotated
from taskr.db import fetch_tasks
from pathlib import Path


def export(
    format: Annotated[str, typer.Option("--format", "-f", help="json or csv")] = "json",
    output: Annotated[str | None, typer.Option("--output", "-o", help="Output file path")] = None,
):
    """Export tasks to a file"""
    tasks = fetch_tasks()
    if not tasks:
        typer.echo("No tasks to import")
        raise typer.Exit()

    if format == "json":
        path = output or "tasks.json"
        data = [dict(task) for task in tasks]
        Path(path).write_text(json.dumps(data, indent=2))

    elif format == "csv":
        path = output or "tasks.csv"
        with open(path, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=tasks[0].keys())
            writer.writeheader()
            for task in tasks:
                writer.writerow(dict(task))
    else:
        typer.echo(f"Unknown format: {format}. Use 'json' or 'csv'.")
        raise typer.Exit(code=1)

    typer.echo(f"Exported {len(tasks)} tasks to {path}")

