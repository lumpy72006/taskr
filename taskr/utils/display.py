from rich.console import Console
from rich.table import Table

console = Console()

def render_tasks(tasks):
    table = Table(show_header=True, header_style="bold")
    table.add_column("ID", style="dim", width=4)
    table.add_column("Title")
    table.add_column("Priority")
    table.add_column("Due")
    table.add_column("Tags")
    table.add_column("Status")


    for task in tasks:
        title = task["title"]
        status = "done" if task["done"] else ""
        if task["done"]:
            title = f"[strike]{title}[/strike]"

        priority_color = {"high": "red", "medium": "yellow", "low": "green"}.get(task["priority"], "white")

        table.add_row(
            str(task["id"]),
            title,
            f"[{priority_color}]{task['priority']}[/{priority_color}]",
            task["due"] or "-",
            task["tags"] or "-",
            status,
        )

    console.print(table)
